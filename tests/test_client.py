# Copyright (c) 2026 Ivan Dmytrenko (https://github.com/dmitrenkoivan/nbu-fx-rates)
# SPDX-License-Identifier: Apache-2.0
"""Unit tests for NBU official exchange rate importer (mocked API)."""

from __future__ import annotations

import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from nbu_fx_rates import build_nbu_url, export_rates_csv, fetch_nbu_rates
from nbu_fx_rates.cli import main

MOCK_RATES = [
    {"r030": 840, "txt": "Долар США", "rate": 41.55, "cc": "USD", "exchangedate": "08.12.2026"},
    {"r030": 978, "txt": "Євро", "rate": 44.12, "cc": "EUR", "exchangedate": "08.12.2026"},
    {"r030": 985, "txt": "Злотий", "rate": 10.32, "cc": "PLN", "exchangedate": "08.12.2026"},
]


class TestNbuFxRates(unittest.TestCase):
    def test_build_nbu_url(self) -> None:
        self.assertEqual(
            build_nbu_url(),
            "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json",
        )
        self.assertEqual(
            build_nbu_url(valcode="usd", date_yyyymmdd="20261208"),
            "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode=USD&date=20261208&json",
        )
        with self.assertRaises(ValueError):
            build_nbu_url(date_yyyymmdd="2026-12-08")

    def test_cli_json_and_csv_export(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "rates.csv"
            stdout = io.StringIO()
            with patch("nbu_fx_rates.cli.fetch_nbu_rates", return_value=MOCK_RATES), patch(
                "sys.stdout", stdout
            ):
                code = main(["--currency", "USD", "EUR", "--csv-out", str(csv_path), "--json"])
            self.assertEqual(code, 0)
            payload = json.loads(stdout.getvalue())
            self.assertEqual([r["cc"] for r in payload], ["USD", "EUR"])
            csv_text = csv_path.read_text(encoding="utf-8")
            self.assertIn("exchangedate,cc,r030,rate,txt", csv_text)
            self.assertIn("USD,840,41.55", csv_text)

    def test_export_rates_csv(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out = export_rates_csv(MOCK_RATES, Path(tmpdir) / "out.csv")
            self.assertTrue(out.exists())
            self.assertIn("PLN", out.read_text(encoding="utf-8"))

    def test_fetch_nbu_rates_mocked_urlopen(self) -> None:
        class _FakeResp:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self) -> bytes:
                return json.dumps(MOCK_RATES).encode("utf-8")

        with patch("nbu_fx_rates.client.urlopen", return_value=_FakeResp()):
            data = fetch_nbu_rates()
        self.assertEqual(len(data), 3)


if __name__ == "__main__":
    unittest.main()
