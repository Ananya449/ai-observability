
from dotenv import load_dotenv
load_dotenv()

from typing import TypedDict

from langfuse import get_client
from langfuse.langchain import CallbackHandler

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver

# State
class AgentState(MessagesState):
    question: str
    answer: str


# Local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# First tool: Calculator
@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@tool
def count_words(text: str) -> int:
    """Count the number of words in a sentence."""
    return len(text.split())

# Register tools
tools = [add_numbers, count_words]

llm_with_tools = llm.bind_tools(tools)

tool_node = ToolNode(tools)


# Which version of the Langfuse prompt to use (change this for experiments)
PROMPT_VERSION = 4


# Node 1: Understand question
def understand_question(state: AgentState):
    question = state["question"]

    prompt = get_client().get_prompt("study-helper-prompt", version=PROMPT_VERSION)
    system_text = prompt.compile(question=question)

    return {
        "messages": [
            SystemMessage(content=system_text),
            HumanMessage(content=question)
        ]
    }

# Node 2: Generate response
def generate_response(state: AgentState):
    response = llm_with_tools.invoke(state["messages"])

    if '"name": "None"' in str(response.content):
        response = llm.invoke(state["messages"])

    return {
        "messages": [response]
    }


# Node 3: Finalize response
def finalize_response(state: AgentState):
    answer = state["messages"][-1].content

    return {
        "answer": answer
    }


# Build graph
graph_builder = StateGraph(AgentState)

graph_builder.add_node("understand_question", understand_question)
graph_builder.add_node("generate_response", generate_response)
graph_builder.add_node("tools", tool_node)
graph_builder.add_node("finalize_response", finalize_response)

graph_builder.add_edge(START, "understand_question")

graph_builder.add_edge("understand_question", "generate_response")

graph_builder.add_conditional_edges(
    "generate_response",
    tools_condition,
    {
        "tools": "tools",
        END: "finalize_response"
    }
)

graph_builder.add_edge("tools", "generate_response")

graph_builder.add_edge("finalize_response", END)

memory = InMemorySaver()
graph = graph_builder.compile(checkpointer=memory)


# Run agent
if __name__ == "__main__":

    langfuse = get_client()
    langfuse_handler = CallbackHandler()

    result = graph.invoke(
        {
            "question": input("Enter your question: ")
        },
        config={
            "configurable": {"thread_id": "study-session-1"},
            "run_name": "study-helper-agent",
            "callbacks": [langfuse_handler],
            "metadata": {
                "langfuse_user_id": "student-1",
                "langfuse_session_id": "session-3",
                "langfuse_tags": ["ai-observability", "local-test"]
            }
        }
    )

    print("Answer:", result["answer"])

    print("\nConversation history:")
    history = list(
        graph.get_state_history(
            {"configurable": {"thread_id": "study-session-1"}}
        )
    )

    for i, state in enumerate(history):
        print("Checkpoint:", i)
        print("Next node:", state.next)
        print(state.values)
    
    # Fork from an earlier checkpoint with a different question
    fork_point = next(
        state for state in history
        if state.next == ("understand_question",)
    )

    fork_config = graph.update_state(
        fork_point.config,
        {"question": "Explain machine learning in simple words."}
    )

    fork_result = graph.invoke(None, fork_config)

    print("\nForked answer:", fork_result["answer"])
    trace_id = langfuse_handler.last_trace_id
    feedback = input("Was this answer helpful? (y/n): ")

    if feedback.lower() == "y":
        langfuse.create_score(
            name="user_feedback",
            value=1,
            trace_id=trace_id,
            data_type="BOOLEAN",
            comment="User gave thumbs up"
        )

    elif feedback.lower() == "n":
        langfuse.create_score(
            name="user_feedback",
            value=0,
            trace_id=trace_id,
            data_type="BOOLEAN",
            comment="User gave thumbs down"
        )
        print("Trace ID:", trace_id)

    langfuse.flush()
