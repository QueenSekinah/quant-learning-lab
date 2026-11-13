# 🧮 Mental Math

> At trading firms (Optiver, IMC, Flow Traders, Da Vinci, SIG, Jane Street …), fast, *error-free* mental math is often a
> separate hurdle, e.g. an online test with a large number of problems in a few minutes (according to interview reports, about 80 problems in 8 minutes
> at Optiver). It helps in research and dev interviews too: estimating orders of magnitude in your head makes you look confident.
> **Training:** 10 minutes daily. Track your progress in the [journal](../../journal/README.md).

---

## 📈 Training Plan

1. **Arithmetic speed:** [arithmetic.zetamac.com](https://arithmetic.zetamac.com/) with the default settings (120 s). Record every score.
   - Benchmarks from interview reports: 30 = starting point, **50+ = solid**, 70+ = strong for trading applications
   - Then harder settings: multiplication up to 2–99 × 2–99, division, decimals
2. **Your own trainer:** build the mental math trainer from [python/01_core bonus 1](../../basics/python/01_core/README.md) and extend it with
   fractions, percentages, decimals and number sequences. Log the time per problem type and find your weak spots.
3. **Number sequences** (typical for trader OAs): 2, 3, 5, 9, 17, ? (×2−1 → 33) · 1, 4, 9, 16, ? · 2, 6, 12, 20, 30, ? (n(n+1) → 42) · 1, 1, 2, 3, 5, 8, ?
   · Patterns: differences, ratios, interleaved sequences, squares, primes, Fibonacci.
4. **Estimating under time pressure:** 37 × 84 ≈ ? (within ±5 % in 3 s), √500 ≈ ?, 1.07¹⁰ ≈ ?

## 🧠 Techniques

| Technique | Example |
|---|---|
| Decompose | 47 × 23 = 47 × 20 + 47 × 3 = 940 + 141 = 1081 |
| Close to a round number | 98 × 37 = 100 × 37 − 2 × 37 = 3700 − 74 = 3626 |
| Difference of squares | 53 × 47 = 50² − 3² = 2491 |
| Squares ending in 5 | 65² = 6·7 \| 25 = 4225 |
| ×25, ×125 | ×25 = ×100 / 4 · ×125 = ×1000 / 8 |
| ×11 | 72 × 11 = 7 \| 7+2 \| 2 = 792 |
| Swap percentages | 8 % of 25 = 25 % of 8 = 2 |
| Division as a fraction | 1/7 = 0.142857, 3/7 = 0.428571 (the digits rotate!) |
| Percentage changes | +10 % then −10 % = −1 %. In general (1+a)(1−a) = 1 − a² |
| Rule of 72 | Doubling at 6 % interest: 72 / 6 = 12 years |
| Small x | eˣ ≈ 1 + x + x²/2, ln(1+x) ≈ x − x²/2, √(1+x) ≈ 1 + x/2 |

## 📋 Memorize

**Fractions → decimals:**

| 1/2 | 1/3 | 1/4 | 1/5 | 1/6 | 1/7 | 1/8 | 1/9 | 1/11 | 1/12 | 1/13 | 1/16 | 1/17 | 1/19 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| .5 | .333 | .25 | .2 | .1667 | .142857 | .125 | .111 | .0909 | .0833 | .0769 | .0625 | .0588 | .0526 |

**Squares 11–30:** 121, 144, 169, 196, 225, 256, 289, 324, 361, 400, 441, 484, 529, 576, 625, 676, 729, 784, 841, 900

**Powers of two:** 2¹⁰ = 1024, 2¹⁶ = 65,536, 2²⁰ ≈ 10⁶, 2³² ≈ 4.29 · 10⁹, 2⁶⁴ ≈ 1.8 · 10¹⁹

**Constants:** π ≈ 3.1416 · e ≈ 2.7183 · ln 2 ≈ 0.693 · ln 10 ≈ 2.303 · √2 ≈ 1.414 · √3 ≈ 1.732 · 1/√(2π) ≈ 0.399

**Finance rules of thumb:** √252 ≈ 15.9 (daily ↔ annual vol) · √12 ≈ 3.46 · ATM option ≈ 0.4 · S · σ · √T
· 1 bp = 0.01 % · Φ(1) ≈ 0.841, Φ(1.645) = 0.95, Φ(1.96) = 0.975, Φ(2.33) ≈ 0.99

## ✅ Milestones

- [ ] Zetamac consistently ≥ 40
- [ ] Zetamac consistently ≥ 50
- [ ] Zetamac consistently ≥ 60
- [ ] Fraction table and squares memorized
- [ ] Your own trainer with statistics finished
- [ ] 50 number sequences solved (each in < 30 s)
