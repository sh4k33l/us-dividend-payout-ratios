# US Dividend Payout Ratios (2018 to 2026) and 2026 Dividend Tax Brackets

Yearly dividends, earnings and payout ratios for five well-known US dividend payers, plus the 2026 federal tax brackets for dividends. Every company figure links to the SEC filing it came from, so you can check it before you quote it.

Maintained by [DividendMath](https://dividendmath.com/). Last checked 28 December 2026.

## What the data shows

- **Microsoft** raised its dividend 9% to 11% every year, yet its payout ratio fell from 36.4% to 20.3% between fiscal 2019 and 2026, because earnings grew faster.
- **Coca-Cola** paid out 104.0% of its earnings in 2018 and 67.1% in 2025. The dividend went up every year in between.
- **Realty Income** paid out more than its earnings in all eight years. That is normal for a REIT, because depreciation lowers earnings without using cash.

## Files

| File | Rows | What's inside |
|---|---|---|
| `us-company-dividends-payout-ratios.csv` | 42 | Dividends per share, diluted EPS, payout ratio and dividend growth by fiscal year for AAPL, JNJ, KO, MSFT and O |
| `us-federal-dividend-tax-2026.csv` | 20 | 2026 tax brackets for qualified dividends and ordinary income, for single filers and married couples filing jointly |
| `us-federal-dividend-tax-2026.json` | | The same brackets, plus standard deductions, the 3.8% net investment income tax thresholds and the 20% REIT dividend deduction rate |
| `build_dataset.py` | | Rebuilds both CSV files. Needs only Python 3 |

## Before you use the numbers

- **Fiscal years differ.** Apple's year ends in September and Microsoft's in June. The other three follow the calendar year, or close to it.
- **Paid or declared.** Apple and Microsoft report dividends declared for the year. The others report dividends paid. The `dividend_basis` column says which.
- **One-off items move the ratio.** Johnson & Johnson earned $13.72 a share in 2023, but only $5.20 came from continuing operations. That is why its payout ratio looks unusually low that year.
- **REITs need another measure.** Judge Realty Income on AFFO (adjusted funds from operations), not EPS. AFFO is not in this dataset.
- **Stock splits.** Apple's figures are adjusted for its 4-for-1 split in 2020.
- **Tax brackets apply to taxable income**, after deductions. State tax is not included.

## Sources

- Company figures: annual reports (Form 10-K) through the [SEC's XBRL data service](https://www.sec.gov/search-filings/edgar-application-programming-interfaces). Where a later report repeats a year, the latest figure is used. Payout ratio and dividend growth are calculated from those figures.
- Tax brackets and standard deductions: [IRS Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf).
- Net investment income tax: [IRS Topic 559](https://www.irs.gov/taxtopics/tc559).

This project is not affiliated with or approved by the SEC, the IRS or any company listed.

## Try the numbers

- [Dividend payout ratio calculator](https://dividendmath.com/dividend-payout-ratio-calculator)
- [Dividend tax calculator](https://dividendmath.com/dividend-tax-calculator)

## License and credit

The dataset is shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You can use, change and republish it, including commercially, if you credit the source. The underlying SEC and IRS facts are public information.

Suggested credit: "Source: DividendMath (https://dividendmath.com/), based on SEC filings."

This is general information, not investment or tax advice.
