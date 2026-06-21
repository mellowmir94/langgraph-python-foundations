from __future__ import annotations

from langgraph_foundations.graph import build_campaign_graph


def review_campaign(input_text: str, thread_id: str = "demo-thread") -> dict:
    graph = build_campaign_graph(use_memory=True)
    return graph.invoke(
        {"input_text": input_text},
        config={"configurable": {"thread_id": thread_id}},
    )
