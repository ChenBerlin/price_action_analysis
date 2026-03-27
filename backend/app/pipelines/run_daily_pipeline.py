"""Daily PA pipeline orchestration with mock/real market data branches."""

from __future__ import annotations

import logging
from datetime import date

from sqlalchemy import text

from backend.app.core.config import get_settings
from backend.app.core.db import SessionLocal
from backend.app.datasources.eastmoney_client import DailyBar, EastmoneyClient

LOGGER = logging.getLogger(__name__)


def fetch_a_share_market_data(trading_date: date) -> dict:
    """Fetch A-share market data for a given date (mock implementation)."""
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


def _persist_daily_market_data(rows: list[DailyBar]) -> int:
    """Upsert daily bars into daily_market_data table."""
    if not rows:
        return 0

    upsert_sql = text(
        """
        INSERT INTO daily_market_data (
            trading_date, ticker, open_price, high_price, low_price, close_price, volume, amount
        ) VALUES (
            :trading_date, :ticker, :open_price, :high_price, :low_price, :close_price, :volume, :amount
        )
        ON DUPLICATE KEY UPDATE
            open_price = VALUES(open_price),
            high_price = VALUES(high_price),
            low_price = VALUES(low_price),
            close_price = VALUES(close_price),
            volume = VALUES(volume),
            amount = VALUES(amount)
        """
    )

    payload = [
        {
            "trading_date": row.trading_date,
            "ticker": row.ticker,
            "open_price": row.open_price,
            "high_price": row.high_price,
            "low_price": row.low_price,
            "close_price": row.close_price,
            "volume": row.volume,
            "amount": row.amount,
        }
        for row in rows
    ]

    with SessionLocal() as session:
        session.execute(upsert_sql, payload)
        session.commit()

    return len(payload)


def run_daily_pipeline(trading_date: date | None = None) -> dict:
    """Run the end-to-end daily PA pipeline and return summary."""
    settings = get_settings()
    effective_date = trading_date or date.today()

    if settings.pipeline_mock_mode:
        LOGGER.info("run_daily_pipeline in mock mode for %s", effective_date)
        market_snapshot = fetch_a_share_market_data(effective_date)
        feature_snapshot = calculate_pa_features(market_snapshot)
        candidates = build_pa_candidate_pool(feature_snapshot)
        return {
            "status": "success",
            "mock_mode": True,
            "market": settings.pipeline_market,
            "trading_date": effective_date.isoformat(),
            "market_snapshot": market_snapshot,
            "feature_snapshot": feature_snapshot,
            "candidate_count": len(candidates),
            "candidates": candidates,
        }

    LOGGER.info("run_daily_pipeline in real mode for %s", effective_date)
    client = EastmoneyClient(universe_limit=30)
    try:
        rows = client.fetch_daily_bars(effective_date)
        inserted = _persist_daily_market_data(rows)
    except Exception as exc:  # noqa: BLE001
        LOGGER.exception("run_daily_pipeline failed in real mode: %s", exc)
        return {
            "status": "error",
            "mock_mode": False,
            "market": settings.pipeline_market,
            "trading_date": effective_date.isoformat(),
            "error": str(exc),
        }

    return {
        "status": "success",
        "mock_mode": False,
        "market": settings.pipeline_market,
        "trading_date": effective_date.isoformat(),
        "source": "eastmoney",
        "fetched_rows": len(rows),
        "inserted_rows": inserted,
    }
