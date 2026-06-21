from __future__ import annotations

from typing import Literal, TypedDict


class CampaignState(TypedDict, total=False):
    input_text: str
    spend: float
    leads: int
    clicks: int
    impressions: int
    ctr_percent: float
    cpc: float | None
    cpm: float | None
    cpl: float | None
    conversion_rate_percent: float | None
    risk_score: float
    risk_level: Literal["low", "medium", "high"]
    route: Literal["recommendation", "human_review"]
    human_review_required: bool
    recommendation: str
    final_response: str
    memory_notes: list[str]
