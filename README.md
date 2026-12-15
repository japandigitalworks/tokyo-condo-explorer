# Tokyo Condo Transaction Analysis (Free Sample)

A small, dependency-free Python tool for exploring condominium transaction
records from Tokyo's 23 special wards. It ships with a free sample of
**1,000 selected 2025 transactions** so you can run real analyses
immediately: ward-level median prices, price per square metre, budget
searches, and CSV export.

> **Important:** These are **historical transactions, not current listings**.
> The 1,000 records are a **selected subset, not a representative sample**
> of the Tokyo market, so medians computed here describe this sample only.

## Quick start

Requires Python 3.9+. No third-party libraries.

```bash
git clone https://github.com/japandigitalworks/tokyo-condo-explorer.git
cd tokyo-condo-explorer
python3 analyze.py summary
python3 analyze.py wards
```

## Usage

```bash
# Overall summary of the sample
python3 analyze.py summary

# Median price and price/m² by ward
python3 analyze.py wards

# What sold for ¥50M or less with at least 40 m²?
python3 analyze.py budget --max-price 50000000 --min-area 40

# Search one ward near a station
python3 analyze.py search --ward Minato --max-station-minutes 10

# Filter by floor plan and building age
python3 analyze.py search --floor-plan 3LDK --max-age 15

# Export a filtered subset to CSV for your own analysis
python3 analyze.py export --ward Setagaya --out setagaya.csv

# Use your own CSV with the same columns
python3 analyze.py --data path/to/your.csv summary
```

## Data dictionary

File: `data/tokyo-condo-free-sample-1000.csv` (1,000 rows, UTF-8)

| Column | Meaning |
|---|---|
| `ward` | Tokyo special ward (English name) |
| `year`, `quarter` | Transaction year and quarter (2025 in this sample) |
| `price_jpy` | Transaction price in Japanese yen |
| `area_sqm` | Floor area in square metres |
| `age_years` | Building age at transaction |
| `station_minutes_upper` | Upper bound of walking minutes to nearest station |
| `station_time_kind` | How station time was reported in the source |
| `floor_plan` | Layout, e.g. `1K`, `2LDK`, `3LDK` |
| `district_ja`, `station_ja` | District and nearest station (Japanese) |
| `review_extreme_price` | Flag: price is an extreme value worth reviewing |
| `review_identical_attributes` | Flag: another record shares identical attributes |

## Source and licence

- **Source:** Ministry of Land, Infrastructure, Transport and Tourism
  (MLIT), Japan — Real Estate Information Library
  (不動産情報ライブラリ, https://www.reinfolib.mlit.go.jp/).
- **Data licence:** Public Data License 1.0 (PDL1.0),
  https://www.digital.go.jp/resources/open_data/public_data_license_v1.0
  Attribution to the source above is required when reusing the data.
- **Processing:** Independently selected (1,000 records, 2025, 23 wards),
  cleaned, ward names translated, and review flags derived by
  **Japan Digital Works**. This processing is disclosed per PDL1.0;
  the data is not endorsed or guaranteed by MLIT or any municipality.
- **Code licence:** MIT (see `LICENSE`). The data remains under PDL1.0
  (see `DATA_LICENSE.txt`).

## Try it in your browser

A free online demo of the explorer (no sign-up, same 1,000-record sample):
https://tokyo-condo-explorer.japandigitalworks.workers.dev/?utm_source=github&utm_medium=referral&utm_campaign=tokyo_condo

## Limitations

- Historical transactions only; prices are not asking prices and units
  shown are not for sale.
- Selected subset: ward counts and medians are not market statistics.
- Some district/station names remain in Japanese, as in the source.
- Always verify details against official sources before making decisions.

## Full version

The complete Tokyo Condo Explorer (78,601 transactions, 2021-2026 Q2,
search tool + CSV + Excel) is available for $9.99:
https://japandigitalworks.gumroad.com/l/tokyo-condo-explorer?utm_source=github&utm_medium=referral&utm_campaign=tokyo_condo
