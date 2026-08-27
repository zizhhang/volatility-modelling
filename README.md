# Volatility Modelling across Equity Indices

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Research integrity](https://github.com/zizhhang/volatility-modelling/actions/workflows/research-integrity.yml/badge.svg)](https://github.com/zizhhang/volatility-modelling/actions/workflows/research-integrity.yml)

This project studies daily volatility in the **S&P 500, Euro Stoxx 50, FTSE 100 and Nikkei 225** using Normal and Student-t GARCH(1,1) models. It compares shock sensitivity and volatility persistence across markets, diagnoses what the fitted models leave unexplained and tests whether superior historical fit translates into better one-day-ahead variance forecasts from 2021–2025.

The central distinction is between **explaining the historical return distribution** and **forecasting variance on unseen observations**. Student-t innovations fit the full historical sample substantially better by AIC and BIC, while Normal GARCH produces slightly lower aggregate out-of-sample QLIKE and variance MSE under the current design. HAC loss-difference tests show that the Normal-versus-Student-t QLIKE gap is not distinguishable from zero at the nominal 5% level for three of four indices; the Euro Stoxx 50 is the exception. This is not evidence of universal model superiority.

## Research questions

1. Do the four return series exhibit heavy tails and volatility clustering?
2. How do fitted shock sensitivity and volatility persistence differ across the indices?
3. Does a Student-t innovation distribution improve GARCH model adequacy relative to Normal innovations?
4. Does better in-sample fit translate into better one-day-ahead variance forecasts?
5. How stable are the conclusions across volatility regimes, estimation windows and a common cross-market calendar?

## Headline findings

- Daily returns have little persistent linear autocorrelation, but squared returns are positively autocorrelated. Large movements therefore tend to cluster even when their direction is difficult to predict.
- All four return distributions are negatively skewed and substantially more heavy-tailed than a Normal distribution.
- Student-t GARCH has materially lower in-sample AIC and BIC for every index. Estimated degrees of freedom lie between approximately 5.5 and 6.9, consistent with heavy conditional tails.
- Estimated Student-t persistence, $\alpha+\beta$, ranges from 0.975 for the Nikkei 225 to 0.995 for the S&P 500. The ordering survives a common 4,287-date sample, but robust 95% intervals cross one for the S&P 500 and Euro Stoxx 50, so near-unit persistence cannot be rejected for those fits.
- Standardisation removes most squared-return dependence, although diagnostics at lags 5, 10 and 20 identify market-specific limitations. The S&P 500 retains raw-residual autocorrelation, while the Nikkei Student-t model retains squared-residual dependence.
- Normal GARCH has the lowest full-period 2021–2025 QLIKE and MSE among the four evaluated forecasters for every index. Against Student-t GARCH, only the Euro Stoxx 50 QLIKE difference is significant at the nominal 5% level, before correcting for multiple comparisons.
- The correct conclusion is conditional: simple GARCH captures substantial volatility clustering, but distributional fit, residual adequacy and forecast accuracy are separate criteria.

## Project workflow

| Notebook | Purpose | Main outputs |
|---|---|---|
| [`01 Data.ipynb`](notebooks/01%20Data.ipynb) | Download and clean daily index levels; calculate percentage log returns | Processed prices, returns and a download manifest |
| [`02 EDA.ipynb`](notebooks/02%20EDA.ipynb) | Examine return dynamics, rolling volatility, tail behaviour and autocorrelation | Summary statistics and exploratory figures |
| [`03 GARCH Models.ipynb`](notebooks/03%20GARCH%20Models.ipynb) | Fit Normal and Student-t GARCH(1,1) models | Parameters, robust persistence intervals, AIC/BIC, common-calendar fits and conditional volatility |
| [`04 Model Diagnostics.ipynb`](notebooks/04%20Model%20Diagnostics.ipynb) | Test standardised residuals for remaining dependence and distributional misspecification | Multi-lag Ljung-Box and ARCH-LM tests, residual ACF and Q-Q plots |
| [`05 Forecasting and Robustness.ipynb`](notebooks/05%20Forecasting%20and%20Robustness.ipynb) | Generate leakage-safe one-day-ahead forecasts and compare robustness | QLIKE/MSE, HAC loss-difference tests, lagged-regime analysis and estimation-window sensitivity |

The notebooks form a sequential pipeline:

```text
prices → log returns → empirical motivation → model estimation
       → residual diagnostics → out-of-sample forecast evaluation
```

## Data

Daily adjusted-close observations are requested from Yahoo Finance using `yfinance` for 2005-01-01 through 2025-12-31. Returns are calculated separately for each exchange before the series are joined:

$$
r_t=100\log\left(\frac{P_t}{P_{t-1}}\right).
$$

The Euro Stoxx 50 endpoint begins on 2007-03-30, whereas the other histories begin in 2005. Full-sample cross-market estimates therefore cover unequal calendar periods. A sensitivity analysis refits every model on the same 4,287 dates from 2007-04-02 through 2025-12-30. See [`data/README.md`](data/README.md) for tickers, provenance and data limitations.

## Exploratory evidence

The time-series plots show alternating calm and turbulent periods. The 2008 financial crisis and 2020 pandemic shock are visible across markets, while the precise magnitude and decay of volatility differ.

![Daily percentage log returns](outputs/figures/daily_log_returns.png)

The empirical distributions are more sharply peaked and have substantially heavier tails than matched Normal densities. Corresponding Normal Q-Q plots bend away from the reference line in both tails.

![Return distributions and Normal Q-Q plots](outputs/figures/return_distributions_qq.png)

## GARCH specifications

For each return series, the conditional mean and shock are represented by

$$
r_t=\mu+\varepsilon_t,
\qquad
\varepsilon_t=\sigma_t z_t,
$$

with GARCH(1,1) conditional variance

$$
\sigma_t^2
=\omega
+\alpha\varepsilon_{t-1}^2
+\beta\sigma_{t-1}^2.
$$

Here, $\alpha$ measures sensitivity to recent squared shocks, $\beta$ measures dependence on the previous conditional variance and $\alpha+\beta$ summarises volatility persistence. Normal and standardised Student-t innovations use the same conditional mean and variance equations; only the assumed distribution of $z_t$ changes.

### Full-sample Student-t estimates

| Index | $\alpha$ | $\beta$ | $\alpha+\beta$ | Robust 95% CI | $\nu$ | Normal ΔAIC |
|---|---:|---:|---:|---:|---:|---:|
| S&P 500 | 0.1374 | 0.8572 | 0.9945 | [0.9825, 1.0065] | 5.49 | 313.8 |
| Euro Stoxx 50 | 0.1193 | 0.8685 | 0.9878 | [0.9746, 1.0010] | 5.69 | 262.3 |
| FTSE 100 | 0.1306 | 0.8488 | 0.9794 | [0.9657, 0.9931] | 6.31 | 237.7 |
| Nikkei 225 | 0.1173 | 0.8578 | 0.9751 | [0.9587, 0.9915] | 6.92 | 180.6 |

The positive Normal ΔAIC values measure the penalty relative to the preferred Student-t specification within the same index. They should not be compared as absolute model quality across different datasets. The common-calendar refit preserves the persistence ordering—S&P 500, Euro Stoxx 50, FTSE 100, then Nikkei 225—but the confidence intervals show that the gaps are estimates, not known constants.

![Estimated GARCH conditional volatility](outputs/figures/garch_conditional_volatility.png)

## Residual diagnostics

Model adequacy is evaluated using:

- Ljung-Box tests on standardised residuals for remaining return autocorrelation.
- Ljung-Box tests on squared standardised residuals for remaining volatility dependence.
- ARCH-LM tests for remaining conditional heteroskedasticity.
- Q-Q plots against each model's assumed innovation distribution.

Student-t innovations improve tail thickness but do not eliminate negative residual skewness or every remaining dependence pattern. S&P residual autocorrelation is rejected at all three reported lags under both distributions. For the Nikkei Student-t fit, both squared-residual Ljung-Box and ARCH-LM tests reject at lags 5, 10 and 20. The tests are diagnostic rather than independent confirmatory hypotheses, and their p-values are approximate after model estimation. These failures motivate richer specifications such as asymmetric GARCH or a better conditional-mean model without making them part of the current experiment.

![GARCH standardised-residual Q-Q plots](outputs/figures/garch_residual_qq_plots.png)

## Out-of-sample forecasting

Parameters are estimated using observations strictly before 2021-01-01. The fitted parameters remain fixed, while the conditional variance recursion updates sequentially as each test-period return becomes available. Forecasts for date $t$ use information available no later than $t-1$.

The two GARCH models are compared with an EWMA(0.94) forecast and a trailing 21-day variance forecast. Because true daily variance is latent, squared daily returns are used as a noisy proxy. The primary loss is QLIKE,

$$
\text{QLIKE}_t
=\log(\widehat{\sigma}_t^2)
+\frac{r_t^2}{\widehat{\sigma}_t^2},
$$

with variance MSE retained as a robustness metric. Lower values are better within the same index.

### Overall 2021–2025 QLIKE

| Index | Normal GARCH | Student-t GARCH | EWMA(0.94) | Rolling 21d |
|---|---:|---:|---:|---:|
| S&P 500 | **0.9056** | 0.9095 | 0.9400 | 0.9956 |
| Euro Stoxx 50 | **1.0076** | 1.0128 | 1.0456 | 1.1568 |
| FTSE 100 | **0.4225** | 0.4249 | 0.4786 | 0.5546 |
| Nikkei 225 | **1.4239** | 1.4301 | 1.4796 | 1.5079 |

Normal GARCH ranks first overall. A HAC t-test of the mean QLIKE loss differential, using an automatic Newey-West lag rule, rejects equal average loss against Student-t GARCH only for the Euro Stoxx 50 at the nominal 5% level ($p=0.0298$). The corresponding p-values are 0.3729 for the S&P 500, 0.1012 for the FTSE 100 and 0.0680 for the Nikkei 225. These p-values are not adjusted for multiple comparisons, so the broad conclusion remains that the Normal-versus-Student-t forecast gap is weak and sample-dependent.

![Forecast loss by volatility regime](outputs/figures/regime_forecast_performance.png)

## Robustness and interpretation

Regime labels use the trailing 21-day mean squared return through $t-1$, with thresholds estimated before 2021, so the label is known at the forecast origin. Normal GARCH wins every regime for the Euro Stoxx 50, FTSE 100 and Nikkei 225; Student-t wins the S&P 500 middle- and high-volatility slices. Under the shorter estimation window, Student-t wins only for the S&P 500. This instability is evidence against presenting one specification as universally best.

The project deliberately separates four questions:

1. **Historical fit:** Which distribution yields lower AIC/BIC?
2. **Residual adequacy:** What systematic structure remains after fitting?
3. **Forecast performance:** Which specification has lower loss on unseen dates?
4. **Robustness:** Do conclusions survive changes in regimes and estimation samples?

## Limitations

- Squared daily returns are an extremely noisy proxy for latent daily variance.
- The Normal and Student-t models share the same symmetric GARCH(1,1) variance equation and cannot model a larger response to negative shocks.
- Parameters remain fixed throughout 2021–2025, although the variance state updates each day.
- Only one-day-ahead forecasts are considered.
- HAC loss-difference tests rely on asymptotic inference and an automatic lag rule; their nominal p-values are not adjusted for multiple comparisons.
- Symmetric delta-method persistence intervals are approximate, especially near the stationarity boundary at $\alpha+\beta=1$.
- Full-sample cross-market estimates use unequal starting dates. The common-calendar refit mitigates but does not remove cross-market microstructure differences.
- Results depend on the chosen test split, estimation window, regime thresholds and loss function.
- Different trading hours, holidays and time zones limit perfect cross-market date comparability.
- This is a statistical volatility study, not a tradable strategy or evidence of economic profitability.

## Repository structure

```text
volatility-modelling/
├── data/
│   ├── README.md                 # Data provenance and definitions
│   ├── processed/                # Inputs used by Notebooks 02–05
│   └── raw/download_manifest.csv # Download metadata
├── notebooks/
│   ├── 01 Data.ipynb
│   ├── 02 EDA.ipynb
│   ├── 03 GARCH Models.ipynb
│   ├── 04 Model Diagnostics.ipynb
│   └── 05 Forecasting and Robustness.ipynb
├── outputs/
│   ├── figures/                  # Publication-ready figures
│   └── tables/                   # Model estimates and evaluation results
├── tests/
│   └── test_pipeline_outputs.py  # Data, estimation, alignment and leakage checks
├── requirements.txt
├── LICENSE
└── README.md
```

## Reproducing the project

### 1. Clone and enter the repository

```bash
git clone https://github.com/zizhhang/volatility-modelling.git
cd volatility-modelling
```

### 2. Create an isolated environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The recorded environment uses Python 3.14. Earlier Python 3 versions may work but have not been verified against the pinned dependencies.

### 3. Verify committed outputs

```bash
pytest
```

### 4. Open Jupyter and run the notebooks

```bash
jupyter lab
```

Run the notebooks in numerical order. Notebooks 02–05 use the committed processed return data and do not require a fresh Yahoo request. Notebook 01 is required only when refreshing the dataset; Yahoo may temporarily rate-limit automated downloads.

## References

- Engle, R. F. (1982). “Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation.” *Econometrica*, 50(4), 987–1007.
- Bollerslev, T. (1986). “Generalized Autoregressive Conditional Heteroskedasticity.” *Journal of Econometrics*, 31(3), 307–327.
- Patton, A. J. (2011). “Volatility Forecast Comparison Using Imperfect Volatility Proxies.” *Journal of Econometrics*, 160(1), 246–256.
- Newey, W. K., & West, K. D. (1987). “A Simple, Positive Semi-definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix.” *Econometrica*, 55(3), 703–708.
- [`arch` documentation](https://arch.readthedocs.io/)
- [`yfinance` documentation](https://ranaroussi.github.io/yfinance/)

## License

This project is available under the [MIT License](LICENSE).
