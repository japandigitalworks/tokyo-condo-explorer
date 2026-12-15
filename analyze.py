#!/usr/bin/env python3
"""Analyze Tokyo condominium transaction records (free sample, 1,000 rows).

Source: MLIT Real Estate Information Library (Japan), PDL1.0.
Processed/edited by Japan Digital Works. Historical transactions,
not current listings. Selected subset, not a representative sample.

Standard library only. Examples:
  python3 analyze.py summary
  python3 analyze.py wards
  python3 analyze.py budget --max-price 50000000 --min-area 40
  python3 analyze.py search --ward Minato --max-station-minutes 10
  python3 analyze.py export --ward Setagaya --out setagaya.csv
"""
import argparse, csv, statistics, sys
from collections import defaultdict
from pathlib import Path

DEFAULT = Path(__file__).parent / "data" / "tokyo-condo-free-sample-1000.csv"

def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("price_jpy", "area_sqm", "age_years", "station_minutes_upper"):
            try: r[k] = float(r[k]) if r[k] not in ("", None) else None
            except ValueError: r[k] = None
        r["price_per_sqm"] = (r["price_jpy"] / r["area_sqm"]
                              if r["price_jpy"] and r["area_sqm"] else None)
    return rows

def median(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None

def fmt_yen(v):
    return f"¥{v:,.0f}" if v is not None else "-"

def cmd_summary(rows, _):
    print(f"Records: {len(rows)} (2025, Tokyo 23 wards, selected subset)")
    print(f"Median price: {fmt_yen(median([r['price_jpy'] for r in rows]))}")
    print(f"Median price/m²: {fmt_yen(median([r['price_per_sqm'] for r in rows]))}")
    print(f"Median area: {median([r['area_sqm'] for r in rows]):.0f} m²")
    print(f"Median building age: {median([r['age_years'] for r in rows]):.0f} years")
    print("Note: historical transactions, not current listings; "
          "selected subset, not representative of the full market.")

def cmd_wards(rows, _):
    by = defaultdict(list)
    for r in rows: by[r["ward"]].append(r)
    print(f"{'Ward':<12} {'n':>4} {'Median price':>14} {'Median ¥/m²':>14} {'Median m²':>10}")
    for ward, rs in sorted(by.items(),
                           key=lambda kv: -(median([r['price_per_sqm'] for r in kv[1]]) or 0)):
        print(f"{ward:<12} {len(rs):>4} {fmt_yen(median([r['price_jpy'] for r in rs])):>14} "
              f"{fmt_yen(median([r['price_per_sqm'] for r in rs])):>14} "
              f"{median([r['area_sqm'] for r in rs]):>10.0f}")

def filtered(rows, a):
    out = rows
    if getattr(a, "ward", None):
        out = [r for r in out if r["ward"].lower() == a.ward.lower()]
    if getattr(a, "max_price", None):
        out = [r for r in out if r["price_jpy"] and r["price_jpy"] <= a.max_price]
    if getattr(a, "min_area", None):
        out = [r for r in out if r["area_sqm"] and r["area_sqm"] >= a.min_area]
    if getattr(a, "max_station_minutes", None) is not None:
        out = [r for r in out if r["station_minutes_upper"] is not None
               and r["station_minutes_upper"] <= a.max_station_minutes]
    if getattr(a, "max_age", None) is not None:
        out = [r for r in out if r["age_years"] is not None and r["age_years"] <= a.max_age]
    if getattr(a, "floor_plan", None):
        out = [r for r in out if r["floor_plan"].upper() == a.floor_plan.upper()]
    return out

def show(rows, limit=20):
    print(f"Matches: {len(rows)}")
    for r in sorted(rows, key=lambda r: r["price_jpy"] or 0)[:limit]:
        print(f"{r['ward']:<10} {fmt_yen(r['price_jpy']):>13} {r['area_sqm'] or 0:>5.0f}m² "
              f"{r['floor_plan']:<5} age {r['age_years'] or 0:.0f}y "
              f"station ≤{r['station_minutes_upper'] or 0:.0f}min {r['district_ja']}")

def cmd_search(rows, a): show(filtered(rows, a), a.limit)
def cmd_budget(rows, a): show(filtered(rows, a), a.limit)

def cmd_export(rows, a):
    out = filtered(rows, a)
    fields = [k for k in out[0].keys()] if out else []
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(out)
    print(f"Wrote {len(out)} rows to {a.out}")

def add_filters(p):
    p.add_argument("--ward"); p.add_argument("--max-price", type=float)
    p.add_argument("--min-area", type=float)
    p.add_argument("--max-station-minutes", type=float)
    p.add_argument("--max-age", type=float); p.add_argument("--floor-plan")

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default=str(DEFAULT), help="CSV path")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("summary"); sub.add_parser("wards")
    for name in ("search", "budget"):
        p = sub.add_parser(name); add_filters(p); p.add_argument("--limit", type=int, default=20)
    p = sub.add_parser("export"); add_filters(p); p.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    rows = load(a.data)
    {"summary": cmd_summary, "wards": cmd_wards, "search": cmd_search,
     "budget": cmd_budget, "export": cmd_export}[a.cmd](rows, a)
    return 0

if __name__ == "__main__":
    sys.exit(main())
