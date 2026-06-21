from langgraph_foundations.long_term_memory import InMemoryCampaignStore


def test_in_memory_campaign_store_saves_notes() -> None:
    store = InMemoryCampaignStore()

    store.add_note("business-1", "Target CPL is RM25.")

    assert store.get_notes("business-1") == ["Target CPL is RM25."]
    assert store.get_notes("business-2") == []
