"""Tests for finance 04 – Quant research.  Run: pytest basics/finance/04_quant_research"""

import numpy as np
import pandas as pd
import pytest
from numpy.testing import assert_allclose

from ex_research import (
    backtest_returns,
    cross_sectional_zscore,
    expected_max_sharpe,
    forward_returns,
    ic_summary,
    information_coefficient,
    long_short_weights,
    neutralize,
    purged_kfold_splits,
    quantile_returns,
    turnover,
    winsorize_cross_section,
)


@pytest.fixture
def panel():
    """Synthetic universe: 60 days × 30 stocks, a signal with real predictive power."""
    rng = np.random.default_rng(21)
    dates = pd.bdate_range("2024-01-01", periods=60)
    cols = [f"S{i:02d}" for i in range(30)]
    signal = pd.DataFrame(rng.normal(size=(60, 30)), index=dates, columns=cols)
    noise = rng.normal(size=(60, 30))
    fwd = pd.DataFrame(0.01 * (0.3 * signal.values + noise), index=dates, columns=cols)
    return signal, fwd


# Exercise 1
def test_forward_returns_alignment():
    p = pd.DataFrame({"A": [100.0, 110.0, 121.0, 133.1]})
    f1 = forward_returns(p, 1)
    assert f1["A"].iloc[:3].tolist() == pytest.approx([0.1, 0.1, 0.1])
    assert np.isnan(f1["A"].iloc[3])
    f2 = forward_returns(p, 2)
    assert f2["A"].iloc[0] == pytest.approx(0.21)
    assert f2["A"].iloc[2:].isna().all()


# Exercise 2
def test_cross_sectional_normalization():
    df = pd.DataFrame([[1.0, 2.0, 3.0, np.nan], [10.0, 10.0, 40.0, 20.0]])
    z = cross_sectional_zscore(df)
    assert z.iloc[0].tolist()[:3] == pytest.approx([-1.0, 0.0, 1.0])
    assert np.isnan(z.iloc[0, 3])
    assert z.iloc[1].mean() == pytest.approx(0.0)
    assert z.iloc[1].std(ddof=1) == pytest.approx(1.0)
    wide = pd.DataFrame([list(range(100)) + [10_000]], dtype=float)
    w = winsorize_cross_section(wide, 0.01, 0.99)
    assert w.iloc[0].max() < 10_000
    assert w.iloc[0].max() == pytest.approx(wide.iloc[0].quantile(0.99))


# Exercise 3
def test_information_coefficient(panel):
    signal, fwd = panel
    ic = information_coefficient(signal, fwd)
    assert len(ic) == 60
    row = signal.index[5]
    expected = signal.loc[row].rank().corr(fwd.loc[row].rank())
    assert ic.iloc[5] == pytest.approx(expected)
    stats = ic_summary(ic)
    assert 0.15 < stats["mean"] < 0.45
    assert stats["t_stat"] == pytest.approx(stats["mean"] / stats["std"] * np.sqrt(60))
    assert stats["hit_rate"] > 0.8
    sparse = signal.copy()
    sparse.iloc[0, 2:] = np.nan  # only 2 valid values
    assert np.isnan(information_coefficient(sparse, fwd).iloc[0])


# Exercise 4
def test_quantile_returns_monotone(panel):
    signal, fwd = panel
    q = quantile_returns(signal, fwd, 5)
    assert list(q.columns) == [1, 2, 3, 4, 5]
    avg = q.mean()
    assert avg[5] > avg[3] > avg[1]  # good signal: staircase upwards
    small = pd.DataFrame([[1.0, 2.0, 3.0, 4.0]], columns=list("ABCD"))
    fwd_small = pd.DataFrame([[0.1, 0.2, 0.3, 0.4]], columns=list("ABCD"))
    assert quantile_returns(small, fwd_small, 2).iloc[0].tolist() == pytest.approx([0.15, 0.35])


# Exercise 5
def test_weights_turnover_backtest():
    sig = pd.DataFrame([[1.0, 2.0, 3.0, 4.0], [4.0, 3.0, 2.0, 1.0]], columns=list("ABCD"))
    w = long_short_weights(sig)
    assert w.iloc[0].sum() == pytest.approx(0.0)
    assert w.iloc[0].abs().sum() == pytest.approx(1.0)
    assert w.iloc[0].tolist() == pytest.approx([-0.375, -0.125, 0.125, 0.375])
    to = turnover(w)
    assert len(to) == 1 and to.iloc[0] == pytest.approx(1.0)  # complete reversal
    nan_sig = pd.DataFrame([[1.0, np.nan, 3.0]], columns=list("ABC"))
    assert long_short_weights(nan_sig).iloc[0].tolist() == pytest.approx([-0.5, 0.0, 0.5])


def test_backtest_has_no_lookahead_and_costs():
    dates = pd.bdate_range("2024-01-01", periods=3)
    w = pd.DataFrame({"A": [1.0, 1.0, 0.0], "B": [0.0, 0.0, 0.0]}, index=dates)
    r = pd.DataFrame({"A": [0.50, 0.10, -0.20], "B": [0.0, 0.0, 0.0]}, index=dates)
    gross = backtest_returns(w, r, 0.0)
    assert list(gross.index) == list(dates[1:])
    # The +50 % on day 1 must NOT be collected (the position only exists from the end of day 1)
    assert gross.tolist() == pytest.approx([0.10, -0.20])
    net = backtest_returns(w, r, cost_bps=10)
    # Day 2: building the position (|1|) costs 10 bp; day 3: no trade on the previous day
    assert net.tolist() == pytest.approx([0.10 - 0.001, -0.20])


# Exercise 6
def test_neutralize(panel):
    signal, _ = panel
    rng = np.random.default_rng(4)
    beta = pd.DataFrame(rng.normal(1, 0.3, signal.shape), index=signal.index, columns=signal.columns)
    tainted = signal + 2.0 * beta  # the signal "hides" a beta bet
    neutral = neutralize(tainted, beta)
    for date in signal.index[:10]:
        assert neutral.loc[date].mean() == pytest.approx(0.0, abs=1e-10)
        assert np.corrcoef(neutral.loc[date], beta.loc[date])[0, 1] == pytest.approx(0.0, abs=1e-10)


# Exercise 7
def test_purged_kfold():
    splits = purged_kfold_splits(100, 5, embargo=3)
    assert len(splits) == 5
    tests = np.concatenate([t for _, t in splits])
    assert_allclose(np.sort(tests), np.arange(100))  # every index exactly once in a test set
    for train, test in splits:
        assert np.all(np.diff(test) == 1)
        dist = np.min(np.abs(train[:, None] - test[None, :]), axis=1)
        assert dist.min() > 3  # embargo respected
    middle_train = splits[2][0]
    assert middle_train.min() == 0 and middle_train.max() == 99  # training on both sides


# Exercise 8
def test_expected_max_sharpe():
    rng = np.random.default_rng(0)
    simulated = rng.standard_normal((20_000, 100)).max(axis=1).mean()
    assert expected_max_sharpe(100) == pytest.approx(simulated, abs=0.05)
    assert expected_max_sharpe(1000) > expected_max_sharpe(100) > expected_max_sharpe(10)
    assert expected_max_sharpe(100, 0.5) == pytest.approx(0.5 * expected_max_sharpe(100))
    with pytest.raises(ValueError):
        expected_max_sharpe(1)
