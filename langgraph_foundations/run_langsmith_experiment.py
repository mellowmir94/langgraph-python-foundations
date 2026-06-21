from __future__ import annotations

import os

from dotenv import load_dotenv
from langsmith import evaluate

from langgraph_foundations.assistant import review_campaign
from langgraph_foundations.evaluation import (
    LANGSMITH_DATASET_NAME,
    human_review_matches,
    risk_level_matches,
    route_matches,
)


def target(inputs: dict) -> dict:
    result = review_campaign(str(inputs["input_text"]), thread_id="langsmith-experiment")
    return {
        "route": result["route"],
        "human_review_required": result["human_review_required"],
        "risk_level": result["risk_level"],
        "final_response": result["final_response"],
    }


def main() -> None:
    load_dotenv(".env")
    dataset_name = os.getenv("LANGSMITH_DATASET", LANGSMITH_DATASET_NAME)
    evaluate(
        target,
        data=dataset_name,
        evaluators=[route_matches, human_review_matches, risk_level_matches],
        experiment_prefix="langgraph-foundations",
        description="LangGraph assistant routing, risk, and human-review evaluation.",
        max_concurrency=1,
    )


if __name__ == "__main__":
    main()
