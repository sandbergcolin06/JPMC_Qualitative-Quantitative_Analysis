# JPMorgan Chase | Single-Stock Buy-and-Hold Analysis

**FIN 417 — Investment Management · Stock Competition Project · Group 17**  
Colin Sandberg and Vicyahweh Philippe  
Competition period: **October 5–November 30, 2026**

This repository contains four reproducible, retrospective investment analyses for JPMorgan Chase (NYSE: JPM). It documents price behavior, return and risk, the economic environment, and industry/company news. It is a course project, not a predictive trading strategy or an attempt to optimize an already completed trade.

## Results at a glance

The committed notebooks contain executed cells, visible tables, and charts. The default data snapshots support offline reproduction; no API key or GPU is required.

| Finding | Result | Interpretation |
|---|---:|---|
| Entry execution (simulator) | $332.75 | 285 shares, $94,833.75 gross cost basis |
| Public close, Nov 30 | $322.31 | Market mark, not the simulator export mark |
| Competition JPM price return | −3.03% | Oct 5 close to Nov 30 close |
| S&P 500 price return | −5.52% | Same close-to-close window |
| JPM adjusted-price return | −2.55% | Distribution-adjusted market series, not simulator cash flows |
| Daily / annualized volatility | 1.30% / 20.58% | 86 aligned returns, Jul 30–Nov 30 |
| Market beta / R² | 0.71 / 0.393 | OLS on the same aligned history |
| Market-related / residual variance | 39.3% / 60.7% | Model decomposition, not causal proof |
| 10y–2y Treasury spread | 0.47 → 0.19 pp | Flattened 28 basis points over competition |
| FOMC, Oct 28 | 3.75–4.00% | Target range unchanged |

> **Account reconciliation:** The presentation reports an export mark of $334.49, producing +$495.90 gross P&L and +$485.90 after one $10 commission (net account return +0.486%; net position return +0.512%). The public series has $334.49 on November 6, not November 30. Using the actual November 30 market close yields a different hypothetical mark-to-market result. The original simulator export was not supplied, so both are retained and neither is silently substituted. Dividends were not confirmed in the deck. The risk estimates are recalculated from the documented window; they do not reproduce the deck's preliminary beta 0.82 and R² 0.30.

## Notebooks and presentation assets

| Slide | Notebook (click to view code and executed outputs) | Main chart | Additional evidence |
|---|---|---|---|
| 6 — Quantitative I | [Price trend and descriptives](01_price_trend_descriptives.ipynb) | [Price & moving averages](outputs/figures/01_price_trend.png) | [Price distribution](outputs/figures/01_price_distribution.png) · [Statistics](outputs/tables/01_price_descriptives.csv) |
| 7 — Quantitative II | [Return and risk](02_return_risk.ipynb) | [Market regression](outputs/figures/02_market_regression.png) · [Variance decomposition](outputs/figures/02_risk_decomposition.png) | [Cumulative returns](outputs/figures/02_cumulative_returns.png) · [Risk metrics](outputs/tables/02_risk_metrics.csv) · [Market performance](outputs/tables/02_market_performance.csv) · [Account reconciliation](outputs/tables/02_account_reconciliation.csv) |
| 8 — Qualitative I | [Economy and policy](03_economy_policy.ipynb) | [Interest rates](outputs/figures/03_interest_rates.png) | [Yield spread](outputs/figures/03_yield_spread.png) · [Rate comparison](outputs/tables/03_rate_comparison.csv) · [Macro releases](outputs/tables/03_macro_releases.csv) |
| 9 — Qualitative II | [Industry and company news](04_industry_company_sentiment.ipynb) | [Weekly sentiment](outputs/figures/04_sentiment_composition.png) | [Net sentiment](outputs/figures/04_net_sentiment.png) · [News topics](outputs/figures/04_news_topics.png) · [Coded news](outputs/tables/04_coded_news.csv) · [Key events](outputs/tables/04_key_events.csv) |

### Price behavior

![JPM price trend](outputs/figures/01_price_trend.png)

The market price ranged between $310.53 and $352.11 during the full competition, with a mean of $333.34. Moving averages help describe the trajectory; they are not evidence that a trading signal would have worked.

### Market exposure

![Market regression](outputs/figures/02_market_regression.png)

JPM's beta below one indicates a less-than-proportional fitted response to market returns in this sample. The residual share is substantial, consistent with the concentration risk of holding one company. Despite outperforming the index by about 2.49 percentage points in price returns during the competition, JPM still declined in absolute terms.

### Economic environment

![Interest rates](outputs/figures/03_interest_rates.png)

The October Fed decision held the policy range steady; long Treasury yields declined more than short yields. A flatter yield curve can constrain some lending margins, although actual JPM net interest income depends on its asset/liability mix and funding costs. October monthly CPI rose 0.4%, and unemployment was 4.1%, according to November releases.

### News sentiment

![Weekly sentiment](outputs/figures/04_sentiment_composition.png)

The event sample contains 12 selected source-linked records, manually coded positive, negative, or neutral. It highlights the October 13 earnings miss, November 16 processing disruption, planned CFO transition, strategic investments, and sector funding pressures. **These are not population-level news sentiment estimates or FinBERT outputs.** Use [the coded event table](outputs/tables/04_coded_news.csv) for exact sources and coding rationale.

## Quick start

From the extracted project root (where this README is located), using Python 3.11–3.13:

```bash
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# Windows Git Bash
source .venv/Scripts/activate
# macOS / Linux
source .venv/bin/activate
```

Use the activation command for your shell, then:

```bash
python -m pip install -r requirements.txt
python run_all.py
python -m pytest -q
```

`run_all.py` executes and saves each notebook in place, regenerating PNG figures at 300 DPI and CSV tables. Run individual notebooks using `jupyter lab` and **Run All Cells**. After installation, the default analysis is offline. Do not clear notebook output before committing if you want GitHub readers to see the results without running code.

### Optional: extend the historical window

The bundled prices cover July 16–November 30 (JPM, 96 sessions) and July 29–November 30 (index, 87 sessions). This is sufficient to estimate both moving averages and a market regression. The bundled Treasury series starts September 8. For the originally proposed full-year analysis, use the network-dependent refresh commands:

```bash
python refresh_data.py prices
python refresh_data.py macro
python run_all.py
```

The requested start is December 1, 2025, and end is November 30, 2026 inclusive. Yahoo and FRED may restrict network access or change responses. The offline outputs are the reference results; if you refresh, update this README's results and slide figures to the new values. See [data provenance](data/README.md) for schemas and links. The online refresh was not live-tested in the offline build environment.

### Optional: article-level FinBERT

The original screening script (`reference/edit_market_activity_screen.py`, included for local reference only) reads precomputed `news_ana.csv`, `news_profile.csv`, and `news_articles.csv`. Those three input files were not supplied. Screening ranks are not sentiment classifications, and the existing slide reports a news window ending September 29, before the competition.

If you obtain dated instructor headlines for the holding period:

```bash
python -m pip install -r requirements-finbert.txt
```

Place `news_articles.csv` in `data/`, with actual dates and headlines, then set `METHOD = 'finbert'` in notebook 04. It filters relevant records, deduplicates them, runs [ProsusAI/finbert](https://huggingface.co/ProsusAI/finbert) in batches on CPU, and regenerates weekly positive/neutral/negative proportions and net sentiment. First execution downloads pretrained weights; no training is performed. Optional inference was not executed for this archive. The default manually coded sample is fully executable now. Review source rights before publishing private data or derived outputs; notebook output can contain instructor headlines even when raw CSVs are ignored.

## Methodology and conventions

- **Descriptives:** Mean, median, minimum, maximum, sample standard deviation, average volume, and 20/50-session simple moving averages using closing prices. SMA uses full windows only.
- **Returns:** Simple close-to-close percentage changes, aligned on common trading dates. Holding returns exclude the overnight move prior to the October 5 close. Price-return comparison is like-for-like with the S&P 500 price index; distribution-adjusted JPM performance is calculated separately. Account returns use the actual execution price rather than market close on entry.
- **Risk:** OLS with intercept, `JPM_return = alpha + beta × SP500_return + residual`. Volatility is sample standard deviation; annualized volatility = daily volatility × sqrt(252), annualized arithmetic mean = daily mean × 252. The intercept is not CAPM alpha; fitted and residual variance use the same denominator. Maximum drawdown measures decline from the cumulative running peak. No Sharpe ratio without a matched risk-free series.
- **Economy:** Treasury yields and spread, FOMC dated statements, and BLS releases. Target midpoint differs from effective federal funds rate. The offline cache uses the former because daily DFF was not acquired. Macro data is context, not causal regression.
- **News:** Manual event coding for reproducibility offline; optional pretrained FinBERT for raw headlines. Net sentiment = (positive − negative) / coded records. Missing weeks are missing, not neutral. Topic counts use one primary topic per record. Events after the close are contextual, not same-day trading evidence.

## Repository layout

```text
FIN417_JPM_Analysis/
├── 01_price_trend_descriptives.ipynb
├── 02_return_risk.ipynb
├── 03_economy_policy.ipynb
├── 04_industry_company_sentiment.ipynb
├── config.py                 # dates and position parameters
├── utils.py                  # analysis and plotting functions
├── sentiment.py              # optional FinBERT and filtering
├── refresh_data.py           # optional network downloads
├── run_all.py                # execute notebooks and preserve outputs
├── requirements.txt
├── requirements-finbert.txt
├── data/                     # documented fixed snapshots
├── outputs/
│   ├── figures/              # ten presentation-ready PNGs
│   └── tables/               # CSV results
├── tests/test_analysis.py
├── reference/                # local supplied script (ignored by Git)
├── .gitignore
└── README.md
```

## Sources and citation

- [Stock Analysis — JPM history](https://stockanalysis.com/stocks/jpm/history/), [StockQuote — historical JPM prices](https://www.stockquote.io/stocks/JPM/history), [S&P 500 historical index data](https://sp500.net/sp500_historical_data). See the [data dictionary](data/README.md) for exact coverage and source splits.
- Federal Reserve Bank of St. Louis, FRED: [DGS10](https://fred.stlouisfed.org/series/DGS10), [DGS2](https://fred.stlouisfed.org/series/DGS2), [T10Y2Y](https://fred.stlouisfed.org/series/T10Y2Y), [DFF](https://fred.stlouisfed.org/series/DFF), [CPIAUCSL](https://fred.stlouisfed.org/series/CPIAUCSL), [UNRATE](https://fred.stlouisfed.org/series/UNRATE).
- Federal Reserve Board: [September 16, 2026 FOMC](https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm), [October 28, 2026 FOMC](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm).
- Bureau of Labor Statistics: [October CPI, Nov 10 release](https://www.bls.gov/news.release/archives/cpi_11102026.htm), [October employment, Nov 6 release](https://www.bls.gov/news.release/archives/empsit_11062026.htm).
- [JPMorgan quarterly earnings](https://www.jpmorganchase.com/ir/quarterly-earnings), [SEC filings](https://www.sec.gov/edgar/browse/?CIK=19617), and individual event sources in [curated_news.csv](data/curated_news.csv). The October 13 release date is supported by [JPMorgan's announcement](https://jpmorganchaseco.gcs-web.com/news-releases/news-release-details/jpmorganchase-reports-third-quarter-2026-financial-results/).
- [FinBERT model card](https://huggingface.co/ProsusAI/finbert) (optional). [yfinance documentation](https://ranaroussi.github.io/yfinance/) (optional refresh).
- Group 17 presentation, *Single-Stock Buy-and-Hold: JPMorgan Chase (JPM)* (FIN 417, November 2026), slides 2, 4–7 and 10; simulator inputs and preliminary statistics transcribed from the provided deck, not independently verified account export.

Suggested report citation (replace placeholder with your real public repository URL and optionally commit SHA):

> Sandberg, Colin, and Vicyahweh Philippe. *JPMorgan Chase Single-Stock Buy-and-Hold Analysis*. FIN 417 Investment Management, Group 17, 2026. GitHub repository, `<repository URL>`.

## Limitations and publication checklist

This is a descriptive retrospective with a short holding period, a limited historical snapshot, and a purposive news sample. Do not present annualized short-sample estimates as forecasts, infer causality from event returns, or interpret residual variance as exclusively firm-specific. No actual account export or instructor CSVs were available. Verify publication rights for third-party data and any supplied course code; the original script is ignored by default. No license is asserted for third-party materials. If redistribution is restricted, keep those CSVs private and publish the methods and permitted results instead. Review university policies regarding attribution and AI-assisted work.

For a new GitHub repo, create an empty repository, open this extracted directory in Git Bash, and run:

```bash
git init
git add .
git status
git commit -m "Add reproducible FIN417 JPM investment analysis"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

If you already initialized the repo or set its remote, skip the corresponding commands. Check `git status` before the commit, particularly for any private source files. The repository is not created or published by this archive.
