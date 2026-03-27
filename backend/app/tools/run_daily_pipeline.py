"""Tool adapter for triggering daily PA pipeline."""

from datetime import date

from backend.app.pipelines.run_daily_pipeline import run_daily_pipeline


def run_daily_pipeline_tool(trading_date: str | None = None) -> dict:
    """Run daily pipeline tool with optional YYYY-MM-DD trading date."""
    parsed_date = date.fromisoformat(trading_date) if trading_date else None
    return run_daily_pipeline(parsed_date)
