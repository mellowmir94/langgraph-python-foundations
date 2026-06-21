# LangGraph Python Foundations

Python LangGraph foundations project demonstrating state, nodes, edges, routing, persistence, human-in-the-loop, long-term memory, and deployment readiness.

This repo follows the course **Foundation: Introduction to LangGraph - Python** and turns each concept into a small production-style project.

## What It Builds

A deterministic campaign-review assistant graph:

```text
Input Campaign Data
  -> Parse Campaign
  -> Calculate Metrics
  -> Assess Risk
  -> Conditional Route
     -> Human Review Required
     -> Generate Recommendation
  -> Final Response
```

No paid LLM API is required. The goal is to learn LangGraph orchestration first.

## Course Module Coverage

- [Welcome / Getting Started](docs/welcome.md)
- [Module 1 - Introduction](docs/module-1-introduction.md)
- [Module 2 - State and Memory](docs/module-2-state-and-memory.md)
- [Module 3 - UX and Human-in-the-Loop](docs/module-3-human-in-the-loop.md)
- [Module 4 - Building Your Assistant](docs/module-4-building-your-assistant.md)
- [Module 5 - Long-Term Memory](docs/module-5-long-term-memory.md)
- [Module 6 - Deployment](docs/module-6-deployment.md)

## Setup

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```bash
python -m langgraph_foundations.cli
```

Example input:

```text
Review this campaign: spend RM100, leads 5, clicks 80, impressions 4000.
```

## Run Checks

```bash
python -m ruff check .
python -m pytest
```

## Optional LangSmith

```bash
python -m langgraph_foundations.sync_langsmith_dataset
python -m langgraph_foundations.run_langsmith_experiment
```

See [LangSmith Integration](docs/langsmith-integration.md).

## Why This Matters

LangGraph is useful when an AI system needs explicit workflow control:

- persistent state
- conditional routing
- human approval
- resumable execution
- long-term memory
- deployment-ready graph boundaries
- LangSmith tracing and evaluation

This project keeps the implementation simple while showing the engineering concepts clearly.
