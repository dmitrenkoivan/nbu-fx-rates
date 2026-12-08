# NBU Official Exchange Rates Importer (`bank.gov.ua`)

## English

A zero-dependency Python tool to fetch the **latest (or historical) official UAH exchange rates** live from the **National Bank of Ukraine (NBU) Open Data API** (`https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json`).

### Features & Notes
- **Live API, zero local database:** Queries `bank.gov.ua` on demand—no hardcoded rates or stale local files.
- **Fields returned:** `cc` (ISO 4217 code), `r030` (numeric code), `txt` (Ukrainian name), `rate` (UAH per 1 unit), `exchangedate` (`DD.MM.YYYY`).
- **Flexible output:** Print major currencies (`USD`, `EUR`, `PLN`, `GBP`, `CHF`), all currencies (`--all`), filter specific codes (`--currency USD EUR`), export to **CSV** (`--csv-out rates.csv`), or output **JSON** (`--json`).
- **Note on NBU publication schedule:** NBU normally publishes next-day official rates on business days; calling without `--date` returns the latest active rates.

### Quickstart
```bash
# Latest major currencies (USD, EUR, PLN, GBP, CHF)
PYTHONPATH=src python3 -m nbu_fx_rates

# Specific currencies or all currencies
PYTHONPATH=src python3 -m nbu_fx_rates --currency USD EUR PLN
PYTHONPATH=src python3 -m nbu_fx_rates --all --csv-out nbu_rates.csv

# Specific date (YYYYMMDD) in JSON
PYTHONPATH=src python3 -m nbu_fx_rates --date 20261208 --currency EUR --json
```

---

## Українською

Інструмент на Python без зовнішніх залежностей для імпорту **поточного (останнього) або історичного офіційного курсу гривні** напряму з **API відкритих даних Національного банку України (НБУ)** (`https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json`).

### Можливості та примітки
- **Живий запит до API без локальної бази:** Дані завантажуються безпосередньо з `bank.gov.ua` у момент запуску.
- **Поля відповіді НБУ:** `cc` (літерний код ISO 4217), `r030` (цифровий код), `txt` (назва валюти українською), `rate` (офіційний курс у грн), `exchangedate` (`ДД.ММ.РРРР`).
- **Зручний експорт:** Вивід основних валют (`USD`, `EUR`, `PLN`, `GBP`, `CHF`), усіх валют (`--all`), вибіркових кодів (`--currency USD EUR`), збереження у **CSV** (`--csv-out rates.csv`) або **JSON** (`--json`).
- **Примітка щодо оновлення:** НБУ оприлюднює офіційний курс у робочі дні; запуск без `--date` повертає останній чинний курс.

### Швидкий старт
```bash
# Останній курс основних валют
PYTHONPATH=src python3 -m nbu_fx_rates

# Конкретні валюти або експорт усіх валют у CSV
PYTHONPATH=src python3 -m nbu_fx_rates --currency USD EUR PLN
PYTHONPATH=src python3 -m nbu_fx_rates --all --csv-out nbu_rates.csv
```

---

### Run Tests / Запуск тестів

```bash
python3 -m unittest discover -s tests -v
```

## License & Legal Notice / Ліцензія та правова інформація

- **Code License:** [MIT License](./LICENSE).
- **Data Source:** Official exchange rates are retrieved live from the [National Bank of Ukraine Open Data API](https://bank.gov.ua/en/about/open-data) (`bank.gov.ua`).
- **Disclaimer:** Provided for engineering, analytics, and reporting automation; verify critical accounting/regulatory figures against official NBU publications.

## Related Projects

- [ua-bank-lookup](https://github.com/dmitrenkoivan/ua-bank-lookup) — Live Ukrainian bank lookup via NBU (`bank.gov.ua`) by IBAN, MFO, EDRPOU, or name
- [iban-bank-lookup](https://github.com/dmitrenkoivan/iban-bank-lookup) — Multi-country live IBAN bank lookup (OpenIBAN + NBU)
- [iban-validator](https://github.com/dmitrenkoivan/iban-validator) — Offline Python library & CLI for ISO 13616 IBAN validation (91 countries)
- [isin-enricher](https://github.com/dmitrenkoivan/isin-enricher) — Live ISIN enrichment via OpenFIGI & GLEIF APIs
