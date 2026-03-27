"""Daily PA pipeline orchestration (stub implementation)."""

from datetime import date

from backend.app.core.config import get_settings


def fetch_a_share_market_data(trading_date: date) -> dict:
    """Fetch A-share market data for a given date (stub)."""
    return {
        "trading_date": trading_date.isoformat(),
        "source": "stub",
        "records": 120,
        "todo": "Replace with real A-share data source integration.",
    }


def calculate_pa_features(market_snapshot: dict) -> dict:
    """Calculate PA features from market snapshot (stub)."""
    return {
        "input_records": market_snapshot.get("records", 0),
        "feature_rows": 120,
        "todo": "Implement PA feature engineering logic.",
    }


def build_pa_candidate_pool(feature_snapshot: dict) -> list[dict]:
    """Build PA candidate pool from calculated features (stub)."""
    return [
        {
            "ticker": "600519.SH",
            "name": "MOCK_STOCK_A",
            "score": 88.5,
            "reason": "Stub candidate generated from mock features.",
        },
        {
            "ticker": "000001.SZ",
            "name": "MOCK_STOCK_B",
            "score": 76.2,
            "reason": "Stub candidate generated from mock features.",
        },
        {
            "todo": "Replace candidate generation with ranking + filtering strategy.",
        },
    ]


def run_daily_pipeline(trading_date: date | None = None) -> dict:
    """Run the end-to-end daily PA pipeline and return a stub summary."""
    settings = get_settings()
    effective_date = trading_date or date.today()

    market_snapshot = fetch_a_share_market_data(effective_date)
    feature_snapshot = calculate_pa_features(market_snapshot)
    candidates = build_pa_candidate_pool(feature_snapshot)

    return {
        "status": "success",
        "mock_mode": settings.pipeline_mock_mode,
        "market": settings.pipeline_market,
        "trading_date": effective_date.isoformat(),
        "market_snapshot": market_snapshot,
        "feature_snapshot": feature_snapshot,
        "candidate_count": len(candidates),
        "candidates": candidates,
    }
