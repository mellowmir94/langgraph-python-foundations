# LangSmith Integration

## Goal

Connect the LangGraph assistant to LangSmith for tracing, datasets, and experiments.

## Local Env

```env
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_key_here
LANGSMITH_PROJECT=langgraph-python-foundations
LANGSMITH_DATASET=langgraph-campaign-review-eval-v1
```

Never commit `.env`.

## Sync Dataset

```bash
python -m langgraph_foundations.sync_langsmith_dataset
```

## Run Experiment

```bash
python -m langgraph_foundations.run_langsmith_experiment
```

Evaluators:

- route match
- human review match
- risk level match
