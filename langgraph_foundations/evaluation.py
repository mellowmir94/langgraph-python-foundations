from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

EVAL_DATASET_PATH = Path("data/evaluation_cases.json")
LANGSMITH_DATASET_NAME = "langgraph-campaign-review-eval-v1"


@dataclass(frozen=True)
class EvaluationCase:
    case_id: str
    input_text: str
    expected_route: str
    expected_human_review_required: bool
    expected_risk_level: str

    def to_inputs(self) -> dict[str, str]:
        return {"input_text": self.input_text}

    def to_outputs(self) -> dict[str, str | bool]:
        return {
            "expected_route": self.expected_route,
            "expected_human_review_required": self.expected_human_review_required,
            "expected_risk_level": self.expected_risk_level,
        }


def load_evaluation_cases(path: Path = EVAL_DATASET_PATH) -> list[EvaluationCase]:
    raw_cases = json.loads(path.read_text(encoding="utf-8"))
    return [_parse_case(raw_case) for raw_case in raw_cases]


def route_matches(outputs: dict[str, Any], reference_outputs: dict[str, Any]) -> bool:
    return outputs.get("route") == reference_outputs.get("expected_route")


def human_review_matches(outputs: dict[str, Any], reference_outputs: dict[str, Any]) -> bool:
    return outputs.get("human_review_required") == reference_outputs.get(
        "expected_human_review_required"
    )


def risk_level_matches(outputs: dict[str, Any], reference_outputs: dict[str, Any]) -> bool:
    return outputs.get("risk_level") == reference_outputs.get("expected_risk_level")


def _parse_case(raw_case: dict[str, Any]) -> EvaluationCase:
    return EvaluationCase(
        case_id=raw_case["case_id"],
        input_text=raw_case["input_text"],
        expected_route=raw_case["expected_route"],
        expected_human_review_required=raw_case["expected_human_review_required"],
        expected_risk_level=raw_case["expected_risk_level"],
    )
