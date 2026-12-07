# LangGraph Reflection Agent

A Reflection Agent built with **LangGraph, LangChain, Ollama, and Pydantic**. This project demonstrates an iterative generation, reflection, and revision workflow using a locally running LLM.

## Overview

The agent generates an initial response, evaluates it against the original user request, and improves it based on the feedback received.

The workflow continues until the response is considered satisfactory or the maximum revision limit is reached.

## Architecture

```mermaid
flowchart TD
    A([START]) --> B[Generate]
    B --> C[Reflect]
    C --> D{Satisfactory?}
    D -->|Yes| E([END])
    D -->|No| F{Revision limit reached?}
    F -->|Yes| E
    F -->|No| G[Revise]
    G --> C
```

## Workflow Components

- **Generate:** Creates the initial response using the LLM.
- **Reflect:** Evaluates the generated response and provides structured feedback.
- **Revise:** Improves the response based on the reflection feedback.
- **Conditional Routing:** Determines whether the workflow should finish or continue revising.

## Tech Stack

- Python 3.12+
- LangGraph
- LangChain
- Ollama
- Qwen 3 (1.7B)
- Pydantic
- LangSmith

## Project Structure

```text
langgraph-reflection-agent/
├── src/
│   └── langgraph_reflection_agent/
│       ├── __init__.py
│       ├── chains.py
│       ├── graph.py
│       └── state.py
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/rabiaozmen/langgraph-reflection-agent.git
cd langgraph-reflection-agent
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_api_key
LANGSMITH_PROJECT=langgraph-reflection-agent
```

### 4. Run the agent

```bash
uv run main.py
``
