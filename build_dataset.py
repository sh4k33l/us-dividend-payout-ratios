#!/usr/bin/env python3
"""Rebuild the dataset from public US government sources. Standard library only.

    python3 build_dataset.py

Company figures come from the SEC's XBRL API. The tax CSV is written from
us-federal-dividend-tax-2026.json, which is checked by hand against the IRS.
Nothing is written unless every check passes.
"""
import csv
import datetime
import json
import pathlib
import time
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
UA = "generic-research-client/1.0"
FIRST_YEAR_END = "2018-01-01"
PAID = "CommonStockDividendsPerShareCashPaid"
DECLARED = "CommonStockDividendsPerShareDeclared"
COMPANIES = [
    ("AAPL", "Apple Inc.", 320193, DECLARED),
    ("JNJ", "Johnson & Johnson", 200406, PAID),
    ("KO", "The Coca-Cola Company", 21344, PAID),
    ("MSFT", "Microsoft Corporation", 789019, DECLARED),
    ("O", "Realty Income Corporation", 726728, PAID),
]


def annual(cik, concept):
    """Full-year values by period, using the most recent 10-K that reports each one."""
    url = f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{concept}.json"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    time.sleep(0.2)
    out = {}
    rows = [r for unit, items in data["units"].items() if unit == "USD/shares" for r in items]
    for r in sorted(rows, key=lambda r: r["filed"]):
        if "start" not in r or r["form"] != "10-K" or r["end"] < FIRST_YEAR_END:
            continue
        days = (datetime.date.fromisoformat(r["end"]) - datetime.date.fromisoformat(r["start"])).days
        if 350 < days < 380:
            out[(r["start"], r["end"])] = r
    return out


def company_rows():
    rows = []
    for ticker, name, cik, concept in COMPANIES:
        dividends, earnings = annual(cik, concept), annual(cik, "EarningsPerShareDiluted")
        previous = None
        for period in sorted(dividends):
            dps, eps = dividends[period], earnings[period]  # a missing year stops the build
            assert dps["val"] > 0 and eps["val"] > 0, (ticker, period)
            assert previous is None or 0 < dps["val"] / previous < 1.5, (ticker, period, "split?")
            rows.append({
                "ticker": ticker,
                "company": name,
                "fiscal_year_start": period[0],
                "fiscal_year_end": period[1],
                "dividends_per_share_usd": dps["val"],
                "dividend_basis": "paid" if concept == PAID else "declared",
                "diluted_eps_usd": eps["val"],
                "payout_ratio_pct": round(dps["val"] / eps["val"] * 100, 1),
                "dividend_growth_pct": "" if previous is None else round((dps["val"] / previous - 1) * 100, 1),
                "dividend_filing_url": f"https://www.sec.gov/Archives/edgar/data/{cik}/{dps['accn'].replace('-', '')}/{dps['accn']}-index.html",
                "eps_filing_url": f"https://www.sec.gov/Archives/edgar/data/{cik}/{eps['accn'].replace('-', '')}/{eps['accn']}-index.html",
            })
            previous = dps["val"]
    return rows


def tax_rows():
    tax = json.loads((HERE / "us-federal-dividend-tax-2026.json").read_text())
    rows = []

    def add(kind, status, brackets):
        lower = 0
        for upper, rate in brackets:
            assert upper is None or upper > lower
            rows.append({"tax_year": tax["tax_year"], "income_type": kind, "filing_status": status,
                         "rate_pct": round(rate * 100, 1), "taxable_income_over_usd": lower,
                         "taxable_income_up_to_usd": "" if upper is None else upper})
            lower = upper

    for key, status in (("us_single", "single"), ("us_mfj", "married_filing_jointly")):
        q = tax["qualified_dividend_thresholds_usd"][key]
        add("qualified_dividends", status, [(q["zero_pct_max"], 0), (q["fifteen_pct_max"], .15), (None, .2)])
        add("ordinary_income", status, [(b["upper_bound_usd"], b["rate"]) for b in tax["ordinary_income_brackets"][key]])
    return rows


def write(name, rows):
    with open(HERE / name, "w", newline="") as fh:
        out = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    print(name, len(rows), "rows")


if __name__ == "__main__":
    companies, taxes = company_rows(), tax_rows()
    write("us-company-dividends-payout-ratios.csv", companies)
    write("us-federal-dividend-tax-2026.csv", taxes)
