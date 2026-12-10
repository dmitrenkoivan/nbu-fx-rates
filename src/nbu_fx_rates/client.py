# Copyright (c) 2026 Ivan Dmytrenko (https://github.com/dmitrenkoivan/nbu-fx-rates)
# SPDX-License-Identifier: Apache-2.0
"""Live NBU official exchange rate client (bank.gov.ua).

EN: Queries the NBU StatService JSON API for latest or historical UAH rates.
UA: Отримує актуальні або історичні офіційні курси валют з API НБУ (bank.gov.ua).
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
import re
from typing import Any, Sequence
from urllib.parse import urlencode
from urllib.request import Request, urlopen

NBU_EXCHANGE_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
DEFAULT_CURRENCIES = ("USD", "EUR", "PLN", "GBP", "CHF")
_DATE_RE = re.compile(r"^\d{8}$")


def build_nbu_url(
    valcode: str | None = None,
    date_yyyymmdd: str | None = None,
) -> str:
    """Build the NBU StatService exchange URL for latest or specific-date rates."""
    params: dict[str, str] = {}
    if valcode:
        params["valcode"] = valcode.strip().upper()
    if date_yyyymmdd:
        clean_date = date_yyyymmdd.strip()
        if not _DATE_RE.match(clean_date):
            raise ValueError("date_yyyymmdd must be formatted as YYYYMMDD")
        params["date"] = clean_date
    query = urlencode(params)
    return f"{NBU_EXCHANGE_URL}?{query}&json" if query else f"{NBU_EXCHANGE_URL}?json"


def fetch_nbu_rates(
    valcode: str | None = None,
    date_yyyymmdd: str | None = None,
    timeout: float = 15.0,
) -> list[dict[str, Any]]:
    """Fetch official UAH exchange rates live from bank.gov.ua (no local DB)."""
    url = build_nbu_url(valcode=valcode, date_yyyymmdd=date_yyyymmdd)
    req = Request(
        url,
        headers={"Accept": "application/json", "User-Agent": "nbu-fx-rates/0.1"},
        method="GET",
    )
    with urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if not isinstance(data, list):
        raise ValueError("Unexpected NBU StatService response format")
    return data


def filter_rates(
    rates: Sequence[dict[str, Any]],
    currencies: Sequence[str] | None = None,
) -> list[dict[str, Any]]:
    """Filter NBU rate records by ISO 4217 currency codes (e.g. USD, EUR)."""
    if not currencies:
        return list(rates)
    wanted = {c.strip().upper() for c in currencies if c.strip()}
    return [r for r in rates if str(r.get("cc", "")).upper() in wanted]


def export_rates_csv(rates: Sequence[dict[str, Any]], out_path: str | Path) -> Path:
    """Write NBU exchange rate records to a UTF-8 CSV file."""
    path = Path(out_path)
    fieldnames = ["exchangedate", "cc", "r030", "rate", "txt"]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for r in rates:
            writer.writerow({k: r.get(k) for k in fieldnames})
    return path
