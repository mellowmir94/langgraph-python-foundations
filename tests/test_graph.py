from langgraph_foundations.assistant import review_campaign


def test_review_campaign_generates_recommendation_path() -> None:
    result = review_campaign(
        "Review this campaign: spend RM100, leads 5, clicks 80, impressions 4000.",
        thread_id="test-recommendation",
    )

    assert result["ctr_percent"] == 2.0
    assert result["cpc"] == 1.25
    assert result["cpl"] == 20.0
    assert result["route"] == "recommendation"
    assert result["human_review_required"] is False
    assert "Campaign Review" in result["final_response"]


def test_review_campaign_routes_high_risk_to_human_review() -> None:
    result = review_campaign(
        "Review this campaign: spend RM250, leads 0, clicks 120, impressions 10000.",
        thread_id="test-human-review",
    )

    assert result["risk_level"] == "high"
    assert result["route"] == "human_review"
    assert result["human_review_required"] is True
    assert "Human review required" in result["final_response"]
