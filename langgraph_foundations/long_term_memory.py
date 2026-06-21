from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class InMemoryCampaignStore:
    notes_by_business: dict[str, list[str]] = field(default_factory=dict)

    def add_note(self, business_id: str, note: str) -> None:
        self.notes_by_business.setdefault(business_id, []).append(note)

    def get_notes(self, business_id: str) -> list[str]:
        return list(self.notes_by_business.get(business_id, []))
