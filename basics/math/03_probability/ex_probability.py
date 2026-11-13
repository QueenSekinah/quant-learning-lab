"""Math 03 – Probability theory: compute exactly AND simulate.

Run: ``pytest basics/math/03_probability``

The principle of this module: for almost every problem there is an exact
function and a simulation. Calculate on paper first, implement the exact
solution, and then convince yourself by Monte Carlo that it is right. This is
exactly how you check your answers in your head in an interview ("sanity check").
"""

from __future__ import annotations

import math

import numpy as np


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Combinatorics
# ---------------------------------------------------------------------------
def n_choose_k(n: int, k: int) -> int:
    """Binomial coefficient, exact as an int (without math.comb). k < 0 or k > n -> 0.

    Hint: compute multiplicatively and do an integer division after every step.
    """
    raise NotImplementedError("TODO: n_choose_k")


def binomial_pmf(k: int, n: int, p: float) -> float:
    """P(X = k) for X ~ Bin(n, p)."""
    raise NotImplementedError("TODO: binomial_pmf")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐ – Birthday problem
# ---------------------------------------------------------------------------
def birthday_exact(n: int, days: int = 365) -> float:
    """P(at least two of n people share a birthday)."""
    raise NotImplementedError("TODO: birthday_exact")


def birthday_simulation(n: int, trials: int, rng: np.random.Generator, days: int = 365) -> float:
    """Monte Carlo estimate of :func:`birthday_exact` (vectorized!)."""
    raise NotImplementedError("TODO: birthday_simulation")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐ – Monty Hall
# ---------------------------------------------------------------------------
def monty_hall(switch: bool, trials: int, rng: np.random.Generator) -> float:
    """Win rate with (switch=True) or without switching. Expected: 2/3 and 1/3.

    Simulate honestly: the car is behind a random door, the contestant picks at
    random, the host opens a goat door that was not picked.
    """
    raise NotImplementedError("TODO: monty_hall")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐⭐ – Waiting time for a coin pattern (exact)
# ---------------------------------------------------------------------------
def expected_tosses_until(pattern: str) -> float:
    """Expected number of fair coin tosses until ``pattern`` (of 'H'/'T') appears.

    "HH" -> 6, "HT" -> 4, "HTH" -> 10, "HHH" -> 14.
    Two ways: (a) a Markov chain over the "longest matching prefix" + a linear
    system of equations, or (b) Conway: Σ 2^k over all k for which the
    prefix of length k equals the suffix of length k. Prove (b) for yourself!
    """
    raise NotImplementedError("TODO: expected_tosses_until")


def simulate_tosses_until(pattern: str, trials: int, rng: np.random.Generator) -> float:
    """Mean waiting time by simulation (a loop over trials is allowed)."""
    raise NotImplementedError("TODO: simulate_tosses_until")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – Gambler's ruin
# ---------------------------------------------------------------------------
def gamblers_ruin(i: int, n: int, p: float) -> float:
    """P(capital reaches n before 0), starting at i, win probability p per round.

    p = 0.5: i / n.  Otherwise with q = 1 - p, r = q / p:  (1 - r^i) / (1 - r^n).
    """
    raise NotImplementedError("TODO: gamblers_ruin")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐ – Coupon collector
# ---------------------------------------------------------------------------
def coupon_collector_expected(n: int) -> float:
    """Expected number of draws until all n coupons have been collected: n * H_n."""
    raise NotImplementedError("TODO: coupon_collector_expected")


def coupon_collector_simulation(n: int, trials: int, rng: np.random.Generator) -> float:
    """Simulation of :func:`coupon_collector_expected`."""
    raise NotImplementedError("TODO: coupon_collector_simulation")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐ – Bayes' theorem
# ---------------------------------------------------------------------------
def bayes_posterior(prior: float, sensitivity: float, false_positive_rate: float) -> float:
    """P(sick | positive test).  sensitivity = P(+|sick), false_positive_rate = P(+|healthy)."""
    raise NotImplementedError("TODO: bayes_posterior")


def beta_posterior(alpha: float, beta: float, successes: int,
                   failures: int) -> tuple[float, float, float]:
    """Beta-binomial update: returns (alpha', beta', posterior_mean)."""
    raise NotImplementedError("TODO: beta_posterior")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – Expected maximum of dice
# ---------------------------------------------------------------------------
def expected_max_of_dice(n_dice: int, sides: int = 6) -> float:
    """E[max] of n fair dice. Hint: P(max <= k) = (k / sides)^n_dice.

    Two dice: 161/36 ≈ 4.4722
    """
    raise NotImplementedError("TODO: expected_max_of_dice")


# ---------------------------------------------------------------------------
# Exercise 9 ⭐⭐⭐ – Kelly criterion
# ---------------------------------------------------------------------------
def kelly_fraction(p: float, b: float) -> float:
    """Optimal fraction to bet with win probability p and odds b:1.

    f* = p - (1 - p) / b. Negative means: don't bet (or take the other side).
    """
    raise NotImplementedError("TODO: kelly_fraction")


def simulate_kelly(f: float, p: float, b: float, n_bets: int, n_paths: int,
                   rng: np.random.Generator) -> np.ndarray:
    """Final wealth (starting at 1.0) of n_paths players who bet the fraction f each round.

    Win: W *= 1 + f b;  loss: W *= 1 - f.  Returns: array (n_paths,).
    Vectorize via log wealth: Σ log(...) instead of a product (why is it more stable?).
    """
    raise NotImplementedError("TODO: simulate_kelly")


# ---------------------------------------------------------------------------
# Exercise 10 ⭐⭐ – Generating random numbers
# ---------------------------------------------------------------------------
def inverse_transform_exponential(u: np.ndarray, lam: float) -> np.ndarray:
    """Inverse transform method: U(0,1) becomes Exp(λ) via F⁻¹(u) = -ln(1 - u) / λ."""
    raise NotImplementedError("TODO: inverse_transform_exponential")


def box_muller(u1: np.ndarray, u2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Two independent N(0,1) from two U(0,1):
    R = sqrt(-2 ln u1), Θ = 2π u2  ->  (R cos Θ, R sin Θ)."""
    raise NotImplementedError("TODO: box_muller")
