# Data

## Source and coverage

Daily index prices are downloaded from Yahoo Finance through [`yfinance`](https://github.com/ranaroussi/yfinance). Notebook 01 requests observations from 2005-01-01 up to the exclusive end date 2026-01-01.

| Index | Yahoo ticker | First available observation | Final observation |
|---|---:|---:|---:|
| S&P 500 | `^GSPC` | 2005-01-03 | 2025-12-31 |
| Euro Stoxx 50 | `^STOXX50E` | 2007-03-30 | 2025-12-30 |
| FTSE 100 | `^FTSE` | 2005-01-04 | 2025-12-31 |
| Nikkei 225 | `^N225` | 2005-01-04 | 2025-12-30 |

The exact download metadata, observation counts and retrieval timestamp are recorded in [`raw/download_manifest.csv`](raw/download_manifest.csv).

## Price and return definitions

The analysis uses Yahoo's `Adj Close` field. For each index, percentage log returns are calculated independently as

$$
r_t=100\log\left(\frac{P_t}{P_{t-1}}\right).
$$

Calculating each series before joining them avoids treating one exchange's holiday as a zero return for another market. The final tables therefore contain missing values on dates when an individual exchange was closed.

## Files committed to the repository

- `processed/adjusted_close_prices.csv`: aligned adjusted-close index levels.
- `processed/log_returns_pct.csv`: aligned percentage log returns used by Notebooks 02–05.
- `raw/download_manifest.csv`: provenance and sample metadata.

The replaceable raw OHLC downloads are excluded from version control. Run Notebook 01 to refresh them. Notebooks 02–05 can be reproduced from the committed processed files without making another network request.

## Important limitations

- Yahoo Finance is an unofficial research data source and may revise historical observations.
- Download requests can be rate-limited.
- The Euro Stoxx 50 history supplied by this endpoint begins later than the other series, so full-sample cross-market estimates do not use identical calendar periods.
- Exchange holidays, time zones and closing times differ. A shared calendar date is not necessarily a perfectly synchronous economic interval.
- Users are responsible for checking the data provider's applicable terms before redistributing or using the data commercially.
