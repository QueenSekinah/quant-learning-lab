"""Sample data for the visualization exercises (given – no need to change it).

    from sample_data import prices, returns, fat_tailed_returns, ticks, bs_call

All functions are deterministic (fixed seed) so that your plots are
reproducible.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd


def prices(n_assets: int = 4, periods: int = 756, seed: int = 0) -> pd.DataFrame:
    """Correlated GBM prices on business days, starting at 100. Columns: Asset A, B, ..."""
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2021-01-04", periods=periods, name="date")
    sigma = np.linspace(0.15, 0.45, n_assets)
    mu = np.linspace(0.03, 0.12, n_assets)
    corr = 0.4 * np.ones((n_assets, n_assets)) + 0.6 * np.eye(n_assets)
    chol = np.linalg.cholesky(corr)
    z = rng.standard_normal((periods, n_assets)) @ chol.T
    dt = 1 / 252
    log_r = (mu - 0.5 * sigma**2) * dt + sigma * math.sqrt(dt) * z
    cols = [f"Asset {chr(65 + i)}" for i in range(n_assets)]
    return pd.DataFrame(100 * np.exp(np.cumsum(log_r, axis=0)), index=dates, columns=cols)


def returns(n_assets: int = 4, periods: int = 756, seed: int = 0) -> pd.DataFrame:
    """Daily simple returns for :func:`prices`."""
    p = prices(n_assets, periods, seed)
    return (p / p.shift(1) - 1).iloc[1:]


def fat_tailed_returns(n: int = 5000, dof: float = 3.0, seed: int = 1) -> np.ndarray:
    """Student-t distributed daily returns (fat tails), scaled to ~1 % volatility."""
    rng = np.random.default_rng(seed)
    x = rng.standard_t(dof, size=n)
    return 0.01 * x / x.std()


def ticks(n: int = 5000, seed: int = 2) -> pd.DataFrame:
    """Trades from one trading day: DatetimeIndex, columns ``price`` and ``size``."""
    rng = np.random.default_rng(seed)
    start = pd.Timestamp("2024-03-15 09:30")
    offsets = np.sort(rng.uniform(0, 6.5 * 3600, size=n))
    index = start + pd.to_timedelta(offsets, unit="s")
    price = 100 + np.cumsum(rng.normal(0, 0.02, size=n))
    size = rng.integers(1, 20, size=n) * 100
    return pd.DataFrame({"price": price.round(2), "size": size}, index=index.rename("timestamp"))


def bs_call(s: np.ndarray, k: float, t: np.ndarray, r: float, sigma: float) -> np.ndarray:
    """Black-Scholes price of a European call (vectorized, for 3D plots)."""
    s, t = np.asarray(s, dtype=float), np.asarray(t, dtype=float)
    t = np.maximum(t, 1e-12)
    d1 = (np.log(s / k) + (r + 0.5 * sigma**2) * t) / (sigma * np.sqrt(t))
    d2 = d1 - sigma * np.sqrt(t)
    cdf = np.vectorize(lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2))))
    return s * cdf(d1) - k * np.exp(-r * t) * cdf(d2)
