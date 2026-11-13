"""Tests for math 03 – Probability.  Run: pytest basics/math/03_probability"""

import math

import numpy as np
import pytest

from ex_probability import (
    bayes_posterior,
    beta_posterior,
    binomial_pmf,
    birthday_exact,
    birthday_simulation,
    box_muller,
    coupon_collector_expected,
    coupon_collector_simulation,
    expected_max_of_dice,
    expected_tosses_until,
    gamblers_ruin,
    inverse_transform_exponential,
    kelly_fraction,
    monty_hall,
    n_choose_k,
    simulate_kelly,
    simulate_tosses_until,
)


@pytest.fixture
def rng():
    return np.random.default_rng(2024)


# Exercise 1
def test_combinatorics():
    assert n_choose_k(5, 2) == 10
    assert n_choose_k(52, 5) == 2_598_960  # poker hands
    assert n_choose_k(100, 50) == math.comb(100, 50)
    assert n_choose_k(3, 5) == 0 and n_choose_k(3, -1) == 0
    assert sum(binomial_pmf(k, 10, 0.3) for k in range(11)) == pytest.approx(1.0)
    assert binomial_pmf(3, 4, 0.5) == pytest.approx(0.25)


# Exercise 2
def test_birthday(rng):
    assert birthday_exact(23) == pytest.approx(0.507297, abs=1e-6)
    assert birthday_exact(1) == 0.0
    assert birthday_exact(366) == 1.0
    assert birthday_simulation(23, 100_000, rng) == pytest.approx(0.5073, abs=0.01)


# Exercise 3
def test_monty_hall(rng):
    assert monty_hall(True, 200_000, rng) == pytest.approx(2 / 3, abs=0.01)
    assert monty_hall(False, 200_000, rng) == pytest.approx(1 / 3, abs=0.01)


# Exercise 4
@pytest.mark.parametrize(("pattern", "expected"),
                         [("H", 2), ("HH", 6), ("HT", 4), ("HTH", 10), ("HHH", 14), ("HTHT", 20),
                          ("THH", 8)])
def test_expected_tosses_exact(pattern, expected):
    assert expected_tosses_until(pattern) == pytest.approx(expected)


def test_expected_tosses_simulation(rng):
    assert simulate_tosses_until("HTH", 20_000, rng) == pytest.approx(10, rel=0.05)
    assert simulate_tosses_until("HH", 20_000, rng) == pytest.approx(6, rel=0.05)


# Exercise 5
def test_gamblers_ruin():
    assert gamblers_ruin(3, 10, 0.5) == pytest.approx(0.3)
    assert gamblers_ruin(50, 100, 0.49) == pytest.approx(0.1191, abs=1e-4)  # small edge, big effect
    assert gamblers_ruin(0, 10, 0.6) == 0.0
    assert gamblers_ruin(10, 10, 0.4) == pytest.approx(1.0)


# Exercise 6
def test_coupon_collector(rng):
    assert coupon_collector_expected(6) == pytest.approx(14.7)
    assert coupon_collector_simulation(6, 20_000, rng) == pytest.approx(14.7, rel=0.03)


# Exercise 7
def test_bayes():
    assert bayes_posterior(0.01, 0.99, 0.05) == pytest.approx(1 / 6, abs=1e-3)
    assert bayes_posterior(0.5, 1.0, 0.0) == 1.0
    a, b, mean = beta_posterior(1, 1, 7, 3)
    assert (a, b) == (8, 4)
    assert mean == pytest.approx(2 / 3)


# Exercise 8
def test_expected_max_of_dice():
    assert expected_max_of_dice(1) == pytest.approx(3.5)
    assert expected_max_of_dice(2) == pytest.approx(161 / 36)
    assert expected_max_of_dice(3) == pytest.approx(119 / 24)


# Exercise 9
def test_kelly(rng):
    assert kelly_fraction(0.6, 1.0) == pytest.approx(0.2)
    assert kelly_fraction(0.5, 2.0) == pytest.approx(0.25)
    assert kelly_fraction(0.4, 1.0) < 0
    wealth = {f: simulate_kelly(f, 0.6, 1.0, 1000, 2000, rng) for f in (0.1, 0.2, 0.4)}
    medians = {f: np.median(np.log(w)) for f, w in wealth.items()}
    # Kelly maximizes the MEDIAN (typical) growth; double Kelly typically shrinks
    assert medians[0.2] > medians[0.1] > 0 > medians[0.4]
    assert medians[0.2] == pytest.approx(1000 * (0.6 * math.log(1.2) + 0.4 * math.log(0.8)), rel=0.1)


# Exercise 10
def test_sampling_methods(rng):
    u = rng.random(500_000)
    x = inverse_transform_exponential(u, 2.0)
    assert x.mean() == pytest.approx(0.5, rel=0.01)
    assert x.var() == pytest.approx(0.25, rel=0.02)
    z1, z2 = box_muller(rng.random(500_000), rng.random(500_000))
    for z in (z1, z2):
        assert z.mean() == pytest.approx(0.0, abs=0.01)
        assert z.std() == pytest.approx(1.0, abs=0.01)
    assert abs(np.corrcoef(z1, z2)[0, 1]) < 0.01
