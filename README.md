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

### Use as a Python library

```python
from nbu_fx_rates import export_rates_csv, fetch_nbu_rates

rates = fetch_nbu_rates(valcode="EUR")
print(rates[0]["cc"], rates[0]["rate"], rates[0]["exchangedate"])

all_rates = fetch_nbu_rates()
export_rates_csv(all_rates, "nbu_rates.csv")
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

## All NBU Currency Codes / Усі коди валют НБУ (45 currencies, ISO 4217)

| Code (`cc`) | Numeric (`r030`) | Currency / Валюта (NBU `txt`) |
|---|---|---|
| `AED` | `784` | Дирхам ОАЕ |
| `AUD` | `036` | Австралійський долар |
| `AZN` | `944` | Азербайджанський манат |
| `BDT` | `050` | Така |
| `CAD` | `124` | Канадський долар |
| `CHF` | `756` | Швейцарський франк |
| `CNY` | `156` | Юань Женьміньбі |
| `CZK` | `203` | Чеська крона |
| `DKK` | `208` | Данська крона |
| `DZD` | `012` | Алжирський динар |
| `EGP` | `818` | Єгипетський фунт |
| `EUR` | `978` | Євро |
| `GBP` | `826` | Фунт стерлінгів |
| `GEL` | `981` | Ларі |
| `HKD` | `344` | Гонконгівський долар |
| `HUF` | `348` | Форинт |
| `IDR` | `360` | Рупія |
| `ILS` | `376` | Новий ізраїльський шекель |
| `INR` | `356` | Індійська рупія |
| `JPY` | `392` | Єна |
| `KRW` | `410` | Вона |
| `KZT` | `398` | Теньге |
| `LBP` | `422` | Ліванський фунт |
| `MDL` | `498` | Молдовський лей |
| `MXN` | `484` | Мексиканське песо |
| `MYR` | `458` | Малайзійський ринггіт |
| `NOK` | `578` | Норвезька крона |
| `NZD` | `554` | Новозеландський долар |
| `PLN` | `985` | Злотий |
| `RON` | `946` | Румунський лей |
| `RSD` | `941` | Сербський динар |
| `SAR` | `682` | Саудівський ріял |
| `SEK` | `752` | Шведська крона |
| `SGD` | `702` | Сінгапурський долар |
| `THB` | `764` | Бат |
| `TND` | `788` | Туніський динар |
| `TRY` | `949` | Турецька ліра |
| `USD` | `840` | Долар США |
| `VND` | `704` | Донг |
| `XAG` | `961` | Срібло |
| `XAU` | `959` | Золото |
| `XDR` | `960` | СПЗ (спеціальні права запозичення) |
| `XPD` | `964` | Паладій |
| `XPT` | `962` | Платина |
| `ZAR` | `710` | Ренд |

### Run Tests / Запуск тестів

```bash
python3 -m unittest discover -s tests -v
```

## License & Legal Notice / Ліцензія та правова інформація

- **Code License:** [Apache-2.0 License](./LICENSE) (see [NOTICE](./NOTICE) for required attribution to Ivan Dmytrenko and this repository).
- **Data Source:** Official exchange rates are retrieved live from the [National Bank of Ukraine Open Data API](https://bank.gov.ua/en/about/open-data) (`bank.gov.ua`).
- **Disclaimer:** Provided for engineering, analytics, and reporting automation; verify critical accounting/regulatory figures against official NBU publications.

## Related Projects

- [nbu-fx-rates-web](https://github.com/dmitrenkoivan/nbu-fx-rates-web) — Light HTML + JavaScript live viewer & Node.js script for NBU official exchange rates ([live demo](https://dmitrenkoivan.github.io/nbu-fx-rates-web/))
- [nbu-fx-rates-php](https://github.com/dmitrenkoivan/nbu-fx-rates-php) — PHP (5.0 – 8.4) CLI & Web importer for NBU official exchange rates
- [ua-bank-lookup](https://github.com/dmitrenkoivan/ua-bank-lookup) — Live Ukrainian bank lookup via NBU (`bank.gov.ua`) by IBAN, MFO, EDRPOU, or name
- [iban-bank-lookup](https://github.com/dmitrenkoivan/iban-bank-lookup) — Multi-country live IBAN bank lookup (OpenIBAN + NBU)
- [iban-validator](https://github.com/dmitrenkoivan/iban-validator) — Offline Python library & CLI for ISO 13616 IBAN validation (91 countries)
- [isin-enricher](https://github.com/dmitrenkoivan/isin-enricher) — Live ISIN enrichment via OpenFIGI & GLEIF APIs
