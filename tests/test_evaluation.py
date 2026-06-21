from langgraph_foundations.assistant import review_campaign
from langgraph_foundations.evaluation import (
    human_review_matches,
    load_evaluation_cases,
    risk_level_matches,
    route_matches,
)


def test_load_evaluation_cases() -> None:
    cases = load_evaluation_cases()

    assert len(cases) == 3
    assert cases[0].case_id == "baseline_recommendation"


def test_evaluators_match_graph_output() -> None:
    case = load_evaluation_cases()[0]
    output = review_campaign(case.input_text, thread_id="test-eval")
    reference = case.to_outputs()

    assert route_matches(output, reference)
    assert human_review_matches(output, reference)
    assert risk_level_matches(output, reference)
