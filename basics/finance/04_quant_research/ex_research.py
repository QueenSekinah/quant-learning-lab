"""Finance 04 – Quant research tools: signals, IC, portfolios, backtest hygiene.

Run: ``pytest basics/finance/04_quant_research``

Data format: pandas DataFrames in wide format (index = date, columns = assets).
A *signal* on date t may only contain information up to t; it is compared with
the return from t to t+h.
"""

from __future__ import annotations

from statistics import NormalDist

import numpy as np
import pandas as pd

EULER_GAMMA = 0.5772156649015329


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Labels: forward returns
# ---------------------------------------------------------------------------
def forward_returns(prices: pd.DataFrame, horizon: int = 1) -> pd.DataFrame:
    """fwd_t = p_{t+h} / p_t - 1 – stored in row t (the last h rows are NaN).

    CAREFUL: this column is the FUTURE – it may only be used as a target
    (label), never as a feature.
    """
    raise NotImplementedError("TODO: forward_returns")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐ – Cross-sectional normalization
# ---------------------------------------------------------------------------
def cross_sectional_zscore(signal: pd.DataFrame) -> pd.DataFrame:
    """Per date (row): (x - mean) / std (ddof=1). NaNs are ignored."""
    raise NotImplementedError("TODO: cross_sectional_zscore")


def winsorize_cross_section(df: pd.DataFrame, lower: float = 0.01,
                            upper: float = 0.99) -> pd.DataFrame:
    """Clip each row to its [lower, upper] quantiles (taming outliers)."""
    raise NotImplementedError("TODO: winsorize_cross_section")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐⭐ – Information coefficient
# ---------------------------------------------------------------------------
def information_coefficient(signal: pd.DataFrame, fwd: pd.DataFrame) -> pd.Series:
    """Rank IC per date: the Spearman correlation between signal and forward return
    over all assets with valid values in BOTH. Fewer than 3 pairs -> NaN.
    Hint: ranks per row, then the Pearson correlation of the ranks.
    """
    raise NotImplementedError("TODO: information_coefficient")


def ic_summary(ic: pd.Series) -> dict[str, float]:
    """{"mean", "std", "ir" (mean/std), "t_stat" (mean/std·√n), "hit_rate" (fraction > 0)}.
    Ignore NaN entries."""
    raise NotImplementedError("TODO: ic_summary")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐ – Quantile portfolios
# ---------------------------------------------------------------------------
def quantile_returns(signal: pd.DataFrame, fwd: pd.DataFrame, n_quantiles: int = 5) -> pd.DataFrame:
    """Mean forward return per signal quantile and date.

    Per date: split the assets into n equally sized groups by signal (1 = lowest
    signal) using the RANKS: bucket = ceil(rank / count · n).
    Returns: DataFrame (index date, columns 1..n).
    A good signal shows a monotone staircase from 1 to n.
    """
    raise NotImplementedError("TODO: quantile_returns")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – From signal to portfolio
# ---------------------------------------------------------------------------
def long_short_weights(signal: pd.DataFrame) -> pd.DataFrame:
    """Dollar-neutral rank weights: w ∝ (rank - mean rank), scaled to
    Σ|w| = 1 per row (i.e. 50 % long, 50 % short). NaN signal -> weight 0.
    """
    raise NotImplementedError("TODO: long_short_weights")


def turnover(weights: pd.DataFrame) -> pd.Series:
    """½ Σ |w_t - w_{t-1}| per date (from the second row on)."""
    raise NotImplementedError("TODO: turnover")


def backtest_returns(weights: pd.DataFrame, asset_returns: pd.DataFrame,
                     cost_bps: float = 0.0) -> pd.Series:
    """Net strategy returns WITHOUT look-ahead.

    Weights in row t are traded at the end of t and held from t to t+1:
        net_{t+1} = Σ_i w_{t,i} · r_{t+1,i}  -  cost_bps/10⁴ · Σ_i |w_{t,i} - w_{t-1,i}|
    (w_{-1} = 0, so building the first position costs too.)
    Returns: a Series indexed by the dates t+1 (i.e. without the first date).
    """
    raise NotImplementedError("TODO: backtest_returns")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐⭐ – Neutralization (e.g. against market beta or size)
# ---------------------------------------------------------------------------
def neutralize(signal: pd.DataFrame, exposure: pd.DataFrame) -> pd.DataFrame:
    """Per date: the residual of the regression signal = a + b · exposure + e.

    The result is (per row) uncorrelated with the exposure and has mean 0 –
    the signal no longer "bets" on the factor.
    """
    raise NotImplementedError("TODO: neutralize")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐⭐ – Cross-validation with purging & embargo
# ---------------------------------------------------------------------------
def purged_kfold_splits(n_samples: int, n_splits: int,
                        embargo: int) -> list[tuple[np.ndarray, np.ndarray]]:
    """K-fold with CONTIGUOUS test blocks (np.array_split of the indices).

    Training = all indices except the test block AND except `embargo` indices
    directly before and after the block. Reason: otherwise overlapping labels
    (e.g. 5-day returns) "leak" information between training and test
    (López de Prado, Advances in Financial ML, ch. 7).
    """
    raise NotImplementedError("TODO: purged_kfold_splits")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – How good does the best of N random trials look?
# ---------------------------------------------------------------------------
def expected_max_sharpe(n_trials: int, sharpe_std: float = 1.0) -> float:
    """Expected maximum of N independent Sharpe estimates with a true SR of 0
    (Bailey & López de Prado, "The Deflated Sharpe Ratio"):

        E[max] ≈ σ · ((1 - γ) Φ⁻¹(1 - 1/N) + γ Φ⁻¹(1 - 1/(N e)))

    γ = the Euler-Mascheroni constant. N < 2 -> ValueError.
    Moral: test 1000 variants and you will ALWAYS find one with a high Sharpe.
    """
    raise NotImplementedError("TODO: expected_max_sharpe")
