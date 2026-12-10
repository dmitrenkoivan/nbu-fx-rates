# Copyright (c) 2026 Ivan Dmytrenko (https://github.com/dmitrenkoivan/nbu-fx-rates)
# SPDX-License-Identifier: Apache-2.0
"""CLI for importing official NBU exchange rates."""

from __future__ import annotations

import argparse
import json
from typing import Sequence

from .client import DEFAULT_CURRENCIES, export_rates_csv, fetch_nbu_rates, filter_rates


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="nbu-fx-rates",
        description="Import current or historical official UAH exchange rates from NBU (bank.gov.ua).",
    )
    parser.add_argument(
        "--currency",
        nargs="+",
        help="ISO 4217 codes to display (default: USD EUR PLN GBP CHF)",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        dest="show_all",
        help="Include all currencies returned by NBU",
    )
    parser.add_argument(
        "--date",
        dest="date_yyyymmdd",
        help="Optional date in YYYYMMDD format (default: latest active rates)",
    )
    parser.add_argument("--csv-out", help="Optional path to export rates as CSV")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON")
    parser.add_argument("--timeout", type=float, default=15.0, help="HTTP timeout in seconds")
    args = parser.parse_args(argv)

    single_code = args.currency[0] if args.currency and len(args.currency) == 1 and not args.show_all else None
    raw_rates = fetch_nbu_rates(
        valcode=single_code,
        date_yyyymmdd=args.date_yyyymmdd,
        timeout=args.timeout,
    )

    if args.show_all:
        rates = raw_rates
    else:
        wanted = args.currency if args.currency else DEFAULT_CURRENCIES
        rates = filter_rates(raw_rates, wanted)

    if args.csv_out:
        out_path = export_rates_csv(rates, args.csv_out)
        if not args.as_json:
            print(f"Saved {len(rates)} rate(s) to {out_path}")

    if args.as_json:
        print(json.dumps(rates, indent=2, ensure_ascii=False))
    else:
        if not rates:
            print("No matching NBU exchange rates found.")
            return 1
        ex_date = rates[0].get("exchangedate", "-")
        print(f"NBU Official Exchange Rates (Date: {ex_date}):")
        for r in rates:
            print(f"  {r.get('cc', ''):<4} ({r.get('r030', '')}) | {float(r['rate']):>9.4f} UAH | {r.get('txt', '')}")

    return 0
