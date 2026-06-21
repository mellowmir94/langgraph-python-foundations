from langgraph_foundations.parser import parse_campaign_text


def test_parse_campaign_text() -> None:
    state = parse_campaign_text(
        "Review this campaign: spend RM100, leads 5, clicks 80, impressions 4000."
    )

    assert state["spend"] == 100
    assert state["leads"] == 5
    assert state["clicks"] == 80
    assert state["impressions"] == 4000
