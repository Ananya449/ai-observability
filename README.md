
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
- Python 3.11 or later
- Git
- Docker Desktop with Docker Compose
- Ollama

### 1. Clone this project

```powershell
git clone https://github.com/Ananya449/ai-observability.git
cd ai-observability
```

### 2. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```powershell
pip install langgraph langchain langchain-ollama langfuse "langgraph-cli[inmem]"
```

### 4. Install the Ollama model

```powershell
ollama pull llama3.2:3b
```

### 5. Configure environment variables

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and add your Langfuse project API keys:

```env
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_HOST=http://localhost:3000
```

### 6. Start self-hosted Langfuse

Follow the official [Langfuse Docker Compose deployment guide](https://langfuse.com/self-hosting/deployment/docker-compose) to clone and configure Langfuse.

After configuring it, open a terminal in the Langfuse repository folder and run:

```powershell
docker compose up -d
```

Check that Langfuse is healthy:

```powershell
Invoke-RestMethod http://localhost:3000/api/public/health
```

Open Langfuse at http://localhost:3000.

### 7. Run the study assistant

Return to the `ai-observability` project folder and run:

```powershell
python app/agent.py
```

### 8. Open LangGraph Studio

```powershell
langgraph dev
```

Open the Studio URL printed in the terminal.

For the graph input, use:

```json
{
  "question": "Count the words in this sentence: AI is changing the world."
}
```

