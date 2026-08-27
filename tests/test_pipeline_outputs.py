"""Small integrity checks for the committed research outputs."""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXPECTED_INDICES = {
    "S&P 500",
    "Euro Stoxx 50",
    "FTSE 100",
    "Nikkei 225",
}


def test_processed_returns_have_expected_structure() -> None:
    """The modelling input should contain clean, ordered series for all markets."""
    returns = pd.read_csv(
        PROJECT_ROOT / "data" / "processed" / "log_returns_pct.csv",
        index_col="Date",
        parse_dates=True,
    )

    assert set(returns.columns) == EXPECTED_INDICES
    assert returns.index.is_monotonic_increasing
    assert returns.index.is_unique
    assert returns.notna().sum().min() > 4_000


def test_model_comparison_contains_valid_garch_estimates() -> None:
    """Every fitted specification should have positive, stationary parameters."""
    comparison = pd.read_csv(
        PROJECT_ROOT / "outputs" / "tables" / "garch_model_comparison.csv"
    )

    assert set(comparison["Index"]) == EXPECTED_INDICES
    assert set(comparison["Distribution"]) == {"Normal", "Student-t"}
    assert comparison["Omega"].gt(0).all()
    assert comparison["Alpha"].ge(0).all()
    assert comparison["Beta"].ge(0).all()
    assert comparison["Persistence"].between(0, 1, inclusive="neither").all()


def test_out_of_sample_forecasts_are_aligned_and_positive() -> None:
    """Forecasts should be positive and should cover only the stated test period."""
    forecasts = pd.read_csv(
        PROJECT_ROOT / "outputs" / "tables" / "out_of_sample_forecasts.csv",
        parse_dates=["Date"],
    )

    assert set(forecasts["Index"]) == EXPECTED_INDICES
    assert forecasts["Forecast Variance"].gt(0).all()
    assert forecasts["Date"].min() >= pd.Timestamp("2021-01-01")
    assert forecasts["Date"].max() <= pd.Timestamp("2025-12-31")
    assert forecasts[["Realized Variance", "Forecast Variance", "QLIKE"]].notna().all().all()
