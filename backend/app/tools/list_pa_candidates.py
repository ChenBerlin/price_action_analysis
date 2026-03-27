"""Tool adapter for listing PA candidate pool (stub)."""


def list_pa_candidates_tool(limit: int = 20) -> dict:
    """Return a stub candidate list for OpenClaw tool consumption."""
    mocked_candidates = [
        {"ticker": "600519.SH", "name": "MOCK_STOCK_A", "score": 88.5},
        {"ticker": "000001.SZ", "name": "MOCK_STOCK_B", "score": 76.2},
        {"ticker": "300750.SZ", "name": "MOCK_STOCK_C", "score": 72.9},
    ]
    return {
        "status": "success",
        "items": mocked_candidates[: max(limit, 0)],
        "todo": "Read real candidates from pa_candidates table after pipeline persistence is implemented.",
    }
