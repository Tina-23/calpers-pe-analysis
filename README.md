# CalPERS Private Equity Fund Performance Analysis

## Question
How has CalPERS's private equity program performed by vintage year, how much of its value is realised versus still on paper, and how concentrated is it in a few funds and managers?

## Data
- Source: [CalPERS PEP Fund Performance Review](https://www.calpers.ca.gov/page/investments/about-investment-office/investment-organization/pep-fund-performance)
- As of: 31 March 2026 (downloaded 11 December 2026)
- Funds covered: 485 active PE partnership investments
- Program since inception (reported by CalPERS): net IRR 11.5%, net multiple 1.5x
- Context: [PE Annual Program Review 2025-26](https://www.calpers.ca.gov/documents/2025-26-pe-annual-program-review/download)
- Raw files: `data/raw/`

## Key findings
*(all figures calculated from the 485 funds in the CalPERS table as of 31 March 2026)*

1. **Most of the program's value is still on paper.** CalPERS has committed $163.0B, paid in $130.1B and received $78.6B back in cash, with a further $119.6B of remaining value. Pooled TVPI is **1.52x**, matching CalPERS's reported 1.5x, but pooled DPI is only **0.60x**: about 60% of total value (0.92x of 1.52x) is unrealised.
   ![TVPI and DPI by vintage](charts/final_1_tvpi_dpi_by_vintage.png)

2. **Mature funds have delivered.** For the 181 funds with vintages of 2020 or earlier, pooled TVPI is **1.65x** and DPI **1.16x**, so they have returned more cash than was paid in. The median fund has a 1.6x multiple and an 11.7% net IRR, and only 10 of 181 (5.5%) are below 1.0x.

3. **Cash comes back slowly (the J-curve).** The median fund's DPI first reaches 1.0x at about **9 years** after its vintage. Pooled DPI is 0.45x for 2019–2020 vintages, 0.24x for 2021–2022 and 0.04x for 2023 onwards.
   ![DPI vs fund age](charts/final_2_j_curve.png)

4. **The unrealised value sits in young funds.** **90%** of remaining value is in vintages 2019 and later, and **75%** in vintages 2021 and later, which CalPERS itself marks "not meaningful". Vintages 2021 onwards are 66% of all commitments.  
   ![Unrealised share by vintage](charts/final_5_unrealised_share.png)

5. **Manager choice matters.** Within a vintage, results vary widely: for 2011 the middle half of funds has TVPI between 1.82x and 3.20x, and for 2017 between 1.96x and 3.44x, compared with a narrow 1.37x–1.57x for 2020. Across all mature funds the 10th to 90th percentile multiple runs from 1.12x to 2.70x.
   ![Quartile band](charts/final_3_tvpi_quartiles.png)

6. **Remaining value is concentrated.** 44 of 485 funds (9%) hold half of the remaining value, and the largest 10 hold 22%. At manager level, the top 10 managers hold **21%** of commitments and **26%** of remaining value, and 5 of those 10 have no mature funds (vintage 2020 or earlier).
   ![Top 10 managers](charts/final_4_top10_managers.png)

7. **Validation.** My TVPI (total value ÷ cash in) matches CalPERS's reported investment multiple for all 401 funds that report one.

8. **Fund size has little effect on returns.** In a regression on the 181 mature funds, larger funds show slightly lower multiples, but the effect is not robustly significant (robust p = 0.079). Results are in `outputs/regression_results.csv`.
   ![Size vs multiple](charts/21_regression_size_vs_multiple.png)
   ![Residuals](charts/22_regression_residuals.png)

## Method
- Source table parsed from the saved CalPERS web page; the untouched table is kept in `data/raw/`.
- Dollar columns converted to numbers. "N/M" (not meaningful) is set to missing and flagged, as are footnote markers.
- **DPI** = cash returned ÷ paid-in capital. **TVPI** = (cash returned + remaining value) ÷ paid-in. **RVPI** = TVPI − DPI.
- Totals by vintage are **pooled** (sum ÷ sum), so large funds count more. Medians are shown alongside.
- IRRs are not averaged across funds, because they can't be pooled without dated cash flows.
- "Mature" means vintage 2020 or earlier, following CalPERS's note that 2021 onwards is not meaningful.

## Limitations
- **Valuations are estimates.** Remaining value is the managers' own valuation, and private equity values are smoothed, so they probably understate true volatility.
- **Active funds only.** CalPERS lists active investments, so older vintages contain only funds still running and may not represent the whole vintage.
- **No dated cash flows**, so I can't compute a program IRR or benchmark against public markets (PME).
- **Young funds are unreliable.** Seven funds from 2023–2024 show IRRs above 100% (up to 700.9%), a sign of why CalPERS calls them not meaningful.
- **Small samples.** Six vintages have fewer than four funds, so vintage-level figures there are noisy.
- **Net figures, one investor.** This is one pension fund's portfolio, not the whole private equity market.
- CalPERS marks funds from 2022 onwards as "N/M"; funds from 2021 show normal figures despite its own note. I kept 2020 as the cutoff.

## How to run
```
git clone https://github.com/Tina-23/calpers-pe-analysis.git
cd calpers-pe-analysis
pip install -r requirements.txt
```
Open `notebooks/01_cleaning.ipynb` and run all cells (creates `data/processed/pep_funds_clean.csv`), then `notebooks/02_eda.ipynb`. Charts are saved to `charts/`.

## Notes from CalPERS:
- Funds with vintage 2021 or later are marked "Not Meaningful", as they are early in their life cycle.
- Some funds use a cash-adjusted market value.
- Only active funds are listed; fully wound-down funds are excluded.