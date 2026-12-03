
# AI Observability Mini-Project

## Project Overview

A local AI study assistant built using LangGraph and Ollama, monitored with self-hosted Langfuse. This project demonstrates AI observability through tracing, debugging, evaluation, cost and latency tracking, and prompt experiments.

## Technologies Used

- Python
- LangGraph
- LangChain
- Ollama (llama3.2:3b)
- Langfuse
- Docker Compose
- PostgreSQL

## Agent Architecture

The study-helper agent contains four main workflow nodes:

1. `understand_question`
2. `generate_response`
3. `tools`
4. `finalize_response`

Available tools:
- `count_words`
- `add_numbers`

## Langfuse Observability

The Langfuse CallbackHandler records:
- Agent execution traces
- User and session IDs
- Trace names and tags
- Graph nodes and tool calls
- Token usage, latency and cost
- User feedback and evaluator scores

## Debugging

The broken agent variant was investigated using Langfuse traces and LangGraph debugging tools. The root cause and correction are documented in the Task 4 incident note, with before-and-after trace evidence.

## Quality Evaluation

The project includes:
- User feedback scores
- LLM-as-a-judge evaluator: `tool-output-support`
- Answer correctness evaluation
- Dashboard tracking cost, p95 latency and average score

Observed dashboard metrics:
- Total model cost: $0.000522
- Root observation p95 latency: 41.26 seconds
- Average tool-output-support score: 0.63

## Prompt Management and Experiments

Prompt: `study-helper-prompt`

Dataset: `study-helper-dataset` (10 questions)

Model: `llama3.2:3b`

Provider: `ollama-local`

The original baseline and improved prompt contents were adapted into runnable prompt versions with the `{{question}}` variable for dataset experiments.

| Metric | Baseline (v1 equivalent) | Improved (v2 equivalent) |
|---|---:|---:|
| Dataset items | 10 | 10 |
| Answer correctness | 30% | 10% |
| Tool-output support | 60% | 40% |
| Average latency | 11.54 seconds | 15.02 seconds |
| Total cost | $0.001723 | $0.005908 |

The baseline prompt was selected because it performed better on both quality metrics, had lower latency and cost, and was more efficient in this experiment.

## Local Setup

### Prerequisites
- Python
- Docker Desktop with Docker Compose
- Git
- Ollama

### Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install langgraph langchain langchain-ollama langfuse "langgraph-cli[inmem]"
```

4. Download the Ollama model:

```bash
ollama pull llama3.2:3b
```

5. Copy `.env.example` to `.env`.
6. Add your Langfuse credentials to `.env`.
7. Start the self-hosted Langfuse Docker services.
8. Run the agent:

```bash
python app/agent.py
```

To open LangGraph Studio:

```bash
langgraph dev
```

Langfuse UI: http://localhost:3000

## Security

- Never commit `.env` or real API credentials.
- `.env.example` contains placeholder values only.
- Local virtual environments and LangGraph runtime data are excluded from Git.

## Project Deliverables

- LangGraph agent source code
- README and `.env.example`
- Langfuse trace export
- Task 4 incident note
- Observability dashboard
- Prompt experiment comparison
- Project report and demonstration
