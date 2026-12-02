# AI Observability Mini-Project

## Project Overview

This project demonstrates an AI study assistant built using LangGraph and Ollama, with Langfuse for monitoring, tracing, evaluation, and prompt management.

The goal is to understand how AI agent workflows can be monitored, evaluated, and improved.

## Technologies Used

- Python
- LangGraph
- LangChain
- Ollama
- Llama 3.2 (3B)
- Langfuse
- Docker
- PostgreSQL

## Agent Workflow

The study assistant uses four main nodes:

1. `understand_question`
2. `generate_response`
3. `tools`
4. `finalize_response`

### Available Tools

- `add_numbers` – Adds two numbers.
- `count_words` – Counts words in a sentence.

## Langfuse Observability

Langfuse is used to monitor:

- Agent execution traces
- Graph nodes and tool calls
- Execution latency
- Token usage
- User feedback
- Evaluator scores
- Prompt versions and experiments

## Prompt Management

The prompt `study-helper-prompt` was created and tested using multiple versions.

An experiment was run using:

- Prompt: Version 4
- Dataset: `study-helper-dataset`
- Dataset size: 10 questions
- Model: `llama3.2:3b`
- Provider: `ollama-local`
- Evaluator: `answer-correctness`

## Experiment Comparison

| Metric | Version 3 | Version 4 |
|---|---:|---:|
| Dataset items | 10 | 10 |
| Average latency | 16.8495 seconds | 19.3345 seconds |
| Cost | Not recorded | Not recorded |
| Answer correctness | Not evaluated | Evaluated |

Version 4 took approximately 2.49 seconds longer on average than Version 3.

Version 4 was evaluated using the answer-correctness evaluator. A direct accuracy comparison is not possible because Version 3 did not use the same evaluator.

## Local Setup

1. Install Python.
2. Install and run Ollama.
3. Download the `llama3.2:3b` model.
4. Install the project dependencies.
5. Configure Langfuse credentials in the local `.env` file.
6. Start the Langfuse Docker services.
7. Run the AI agent.

## Security

- API keys and passwords must not be committed to GitHub.
- The `.env` file must remain private.
- Use `.env.example` to document required environment variables without including real secrets.

## Project Status

The project includes an AI agent, Langfuse tracing, user feedback, evaluators, prompt management, a dataset, and prompt experiments.

Further work includes completing the incident investigation, dashboard metrics, trace exports, and final documentation.