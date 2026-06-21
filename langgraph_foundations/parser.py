from __future__ import annotations

import re

from langgraph_foundations.state import CampaignState

NUMBER_PATTERN = r"([0-9]+(?:\.[0-9]+)?)"


def parse_campaign_text(text: str) -> CampaignState:
    return {
        "input_text": text,
        "spend": _extract_float(text, r"spend\s*RM?\s*" + NUMBER_PATTERN),
        "leads": _extract_int(text, r"leads?\s*" + NUMBER_PATTERN),
        "clicks": _extract_int(text, r"clicks?\s*" + NUMBER_PATTERN),
        "impressions": _extract_int(text, r"impressions?\s*" + NUMBER_PATTERN),
    }


def _extract_float(text: str, pattern: str) -> float:
    match = re.search(pattern, text, flags=re.IGNORECASE)
    if not match:
        raise ValueError(f"Could not parse required metric with pattern: {pattern}")
    return float(match.group(1))


def _extract_int(text: str, pattern: str) -> int:
    return int(_extract_float(text, pattern))
