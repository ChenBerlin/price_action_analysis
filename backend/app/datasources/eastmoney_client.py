"""Eastmoney data source client for A-share daily bars."""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LOGGER = logging.getLogger(__name__)


@dataclass(slots=True)
class DailyBar:
    """Normalized daily bar data for persistence."""

    trading_date: date
    ticker: str
    open_price: Decimal
    high_price: Decimal
    low_price: Decimal
    close_price: Decimal
    volume: int
    amount: Decimal


class EastmoneyClient:
    """Simple Eastmoney HTTP client without third-party dependencies."""

    _headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }

    def __init__(self, universe_limit: int = 30, timeout_seconds: int = 12) -> None:
        self.universe_limit = universe_limit
        self.timeout_seconds = timeout_seconds

    def fetch_daily_bars(self, trading_date: date) -> list[DailyBar]:
        """Fetch daily bars for a subset of A-share symbols on the target date."""
        symbols = self._fetch_a_share_symbols(limit=self.universe_limit)
        bars: list[DailyBar] = []

        for symbol in symbols:
            try:
                bar = self._fetch_symbol_bar(symbol=symbol, trading_date=trading_date)
            except Exception as exc:  # noqa: BLE001
                LOGGER.warning("Failed to fetch bar for %s: %s", symbol, exc)
                continue

            if bar:
                bars.append(bar)

        LOGGER.info("Fetched %s daily bars from Eastmoney for %s", len(bars), trading_date)
        return bars

    def _fetch_a_share_symbols(self, limit: int) -> list[str]:
        query = {
            "pn": 1,
            "pz": limit,
            "po": 1,
            "np": 1,
            "fltt": 2,
            "invt": 2,
            "fid": "f3",
            "fs": "m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23",
            "fields": "f12,f14",
        }
        payload = self._get_json("https://push2.eastmoney.com/api/qt/clist/get", query)
        diff = (((payload or {}).get("data") or {}).get("diff")) or []
        symbols = [item.get("f12") for item in diff if item.get("f12")]
        if not symbols:
            raise RuntimeError("No symbols returned by Eastmoney symbol endpoint")
        return symbols

    def _fetch_symbol_bar(self, symbol: str, trading_date: date) -> DailyBar | None:
        query = {
            "secid": self._to_secid(symbol),
            "klt": 101,
            "fqt": 1,
            "lmt": 40,
            "end": "20500101",
            "fields1": "f1,f2,f3,f4,f5,f6",
            "fields2": "f51,f52,f53,f54,f55,f56,f57,f58",
        }
        payload = self._get_json("https://push2his.eastmoney.com/api/qt/stock/kline/get", query)
        klines = (((payload or {}).get("data") or {}).get("klines")) or []
        if not klines:
            return None

        date_key = trading_date.isoformat()
        for line in klines:
            parts = line.split(",")
            if len(parts) < 7 or parts[0] != date_key:
                continue

            suffix = ".SH" if symbol.startswith(("6", "9")) else ".SZ"
            return DailyBar(
                trading_date=trading_date,
                ticker=f"{symbol}{suffix}",
                open_price=Decimal(parts[1]),
                close_price=Decimal(parts[2]),
                high_price=Decimal(parts[3]),
                low_price=Decimal(parts[4]),
                volume=int(float(parts[5])),
                amount=Decimal(parts[6]),
            )
        return None

    def _get_json(self, base_url: str, query: dict[str, str | int]) -> dict:
        url = f"{base_url}?{urlencode(query)}"
        request = Request(url=url, headers=self._headers)
        with urlopen(request, timeout=self.timeout_seconds) as response:  # noqa: S310
            body = response.read().decode("utf-8")
        return json.loads(body)

    @staticmethod
    def _to_secid(symbol: str) -> str:
        exchange_prefix = "1" if symbol.startswith(("6", "9")) else "0"
        return f"{exchange_prefix}.{symbol}"
