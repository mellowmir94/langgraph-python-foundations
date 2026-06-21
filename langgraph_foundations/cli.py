from __future__ import annotations

from langgraph_foundations.assistant import review_campaign

DEFAULT_PROMPT = "Review this campaign: spend RM100, leads 5, clicks 80, impressions 4000."


def main() -> None:
    result = review_campaign(DEFAULT_PROMPT)
    print(result["final_response"])


if __name__ == "__main__":
    main()
