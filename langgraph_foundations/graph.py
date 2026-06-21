from __future__ import annotations

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from langgraph_foundations.metrics import safe_divide, safe_percent
from langgraph_foundations.parser import parse_campaign_text
from langgraph_foundations.state import CampaignState


def parse_campaign_node(state: CampaignState) -> CampaignState:
    if all(key in state for key in ("spend", "leads", "clicks", "impressions")):
        return {}
    return parse_campaign_text(state["input_text"])


def calculate_metrics_node(state: CampaignState) -> CampaignState:
    spend = state["spend"]
    clicks = state["clicks"]
    leads = state["leads"]
    impressions = state["impressions"]

    return {
        "ctr_percent": safe_percent(clicks, impressions),
        "cpc": safe_divide(spend, clicks),
        "cpm": safe_divide(spend * 1000, impressions),
        "cpl": safe_divide(spend, leads),
        "conversion_rate_percent": safe_percent(leads, clicks),
    }


def assess_risk_node(state: CampaignState) -> CampaignState:
    risk_score = 0.0

    if state["leads"] == 0:
        risk_score += 0.5
    if (state.get("ctr_percent") or 0) < 1:
        risk_score += 0.25
    if state.get("cpl") is None or (state.get("cpl") or 0) >= 30:
        risk_score += 0.25

    risk_score = min(risk_score, 1.0)
    if risk_score >= 0.7:
        risk_level = "high"
        route = "human_review"
    elif risk_score >= 0.3:
        risk_level = "medium"
        route = "recommendation"
    else:
        risk_level = "low"
        route = "recommendation"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "route": route,
    }


def route_by_risk(state: CampaignState) -> str:
    return state["route"]


def human_review_node(state: CampaignState) -> CampaignState:
    return {
        "human_review_required": True,
        "recommendation": (
            "High-risk campaign detected. Human review required before taking action. "
            "Do not pause, edit budget, or modify ads automatically."
        ),
    }


def recommendation_node(state: CampaignState) -> CampaignState:
    return {
        "human_review_required": False,
        "recommendation": (
            f"Problem: campaign risk is {state['risk_level']}. "
            f"Evidence: CTR {state['ctr_percent']}%, CPC RM{state['cpc']}, "
            f"CPL RM{state['cpl']}. "
            "Impact: inefficient spend may reduce lead-generation profitability. "
            "Recommended action: monitor lead quality and refresh creative before scaling."
        ),
    }


def final_response_node(state: CampaignState) -> CampaignState:
    return {
        "final_response": (
            "Campaign Review\n"
            f"- CTR: {state['ctr_percent']}%\n"
            f"- CPC: RM{state['cpc']}\n"
            f"- CPM: RM{state['cpm']}\n"
            f"- CPL: RM{state['cpl']}\n"
            f"- Risk: {state['risk_level']}\n"
            f"- Human review required: {state['human_review_required']}\n\n"
            f"{state['recommendation']}"
        )
    }


def build_campaign_graph(use_memory: bool = True):
    builder = StateGraph(CampaignState)
    builder.add_node("parse_campaign", parse_campaign_node)
    builder.add_node("calculate_metrics", calculate_metrics_node)
    builder.add_node("assess_risk", assess_risk_node)
    builder.add_node("human_review", human_review_node)
    builder.add_node("recommendation", recommendation_node)
    builder.add_node("final_response", final_response_node)

    builder.add_edge(START, "parse_campaign")
    builder.add_edge("parse_campaign", "calculate_metrics")
    builder.add_edge("calculate_metrics", "assess_risk")
    builder.add_conditional_edges(
        "assess_risk",
        route_by_risk,
        {
            "human_review": "human_review",
            "recommendation": "recommendation",
        },
    )
    builder.add_edge("human_review", "final_response")
    builder.add_edge("recommendation", "final_response")
    builder.add_edge("final_response", END)

    if use_memory:
        return builder.compile(checkpointer=InMemorySaver())

    return builder.compile()
