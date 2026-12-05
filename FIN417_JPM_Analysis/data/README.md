# Data dictionary and provenance

The default notebooks run on small, fixed, publicly sourced snapshots collected on December 5, 2026. These are observations transcribed from the cited tables, not simulated prices or a full data vendor feed. The project uses November 30, 2026 as the cutoff. Check provider redistribution terms before making a public repository; citations are not a license. Do not add instructor-supplied data to a public repo without permission.

| File | Fields | Coverage / source |
|---|---|---|
| `jpm_prices.csv` | Date, Close, Adj Close, Volume | 96 sessions, July 16–November 30, 2026. [Stock Analysis](https://stockanalysis.com/stocks/jpm/history/) for Sep 25–Nov 30; [StockQuote page 3](https://www.stockquote.io/stocks/JPM/history?page=3) and [page 4](https://www.stockquote.io/stocks/JPM/history?page=4) for Jul 16–Sep 24. Closing prices are in USD. Adjusted closes include distribution adjustments; volume vendor counts can differ slightly. |
| `sp500_prices.csv` | Date, Close | 87 sessions, July 29–November 30, 2026; [S&P 500 historical data](https://sp500.net/sp500_historical_data), S&P 500 price index (not total return or SPY). |
| `economic_indicators.csv` | Date, DGS10, DGS2, T10Y2Y | Sep 8–Nov 30, 2026: [10-year FRED](https://fred.stlouisfed.org/data/DGS10), [2-year FRED](https://fred.stlouisfed.org/data/DGS2). No holiday interpolation; spread is computed from two yields in percentage points. |
| `policy_events.csv` | Date, lower, upper, decision, url | Sep 16 and Oct 28 FOMC statements. The target midpoint is derived; it is **not** DFF. |
| `macro_releases.csv` | release_date, reference_period, indicator, value, units, url | Dated October employment and CPI releases, published Nov 6 and Nov 10. Values are as reported, not December revisions. |
| `curated_news.csv` | date, ticker, scope, source, headline, sentiment, topic, interpretation, url | 12 selected industry/company events; headline column contains paraphrased descriptions. Sentiment is analyst-coded from the cited event, not FinBERT output. Industry entries are tagged JPM for relevance, not because they mention the ticker directly. Dates are calendar publication dates. |

## Optional expanded data

Run `python refresh_data.py prices` or `python refresh_data.py macro` from the `FIN417_JPM_Analysis/` analysis directory (one level below the repository root) with internet access. Yahoo Finance through `yfinance` supplies JPM and ^GSPC from December 1, 2025 to November 30, 2026 (inclusive). FRED supplies DFF, DGS2, DGS10, T10Y2Y, CPIAUCSL, and UNRATE. FRED values are latest available vintages; the notebook uses dated BLS releases for as-of interpretation. `CPI_MoM_pct` and `CPI_YoY_pct` are derived from monthly levels, with unavailable comparisons left missing. Refresh replaces relevant cached files only; review differences before committing. No API key is required but provider availability is not guaranteed.

## Instructor files (not supplied with this task)

- `news_ana.csv`: ticker-level attention and volume screening results.
- `news_profile.csv`: precomputed ticker-level sentiment and profile metrics.
- `news_articles.csv`: raw news; place in this directory for optional FinBERT mode. Requires actual publication date and headline, optionally ticker/scope, e.g. `date,ticker,headline,scope,url`. Recognized date aliases include `published_at` and `publication_date`. An undated `week` column alone cannot safely determine calendar dates. No fake placeholder rows are included. Date parsing uses UTC calendar dates. Headlines from the supplied file are filtered to JPM-related records or explicitly labeled industry records. The supplied screening script is not required to run the notebooks.

The optional model can take time and needs `requirements-finbert.txt`. **Do not commit private news, model files, or notebook outputs containing private source headlines.** The included ignore rules protect raw instructor files, but not derived notebook output; clear output or review before sharing.
