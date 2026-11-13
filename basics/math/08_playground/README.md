# 🎨 Math 08 – Playground: Making Math Visible

> **Goal:** Creative, visual math projects that are fun *and* train NumPy vectorization, numerics,
> probability and matplotlib along the way. Each challenge is a small, self-contained project – ideal for
> weekends or as a break from the "serious" modules. The best results are great for your GitHub profile.
> **Duration:** open-ended, any time · **Prerequisites:** [python/03_numpy](../../python/03_numpy/README.md), [python/05_matplotlib](../../python/05_matplotlib/README.md)
> **Files:** one script `NN_name.py` per challenge, output to `figures/` · no automated tests

Every challenge has a **minimum** (must) and a **stretch** goal (may).

---

## 🌀 Fractals & Chaos

| # | Challenge | Minimum | Stretch | Trains | ⭐ |
|---|---|---|---|---|---|
| 1 | **Mandelbrot zoom** | High-resolution image (2000×1500) with smooth coloring: n + 1 − log₂(log\|z\|) | Zoom animation (GIF) onto a point on the boundary; compare NumPy vs. Numba vs. C++ (pybind11) | Vectorization, performance | ⭐⭐ |
| 2 | **Julia set gallery** | A 3×3 grid for different c on the boundary of the Mandelbrot set | An animation while c travels once around the boundary | Complex numbers | ⭐⭐ |
| 3 | **Logistic map** | Bifurcation diagram of x_{n+1} = r x_n (1 − x_n) for r ∈ [2.5, 4] | The Lyapunov exponent λ(r) below it. Estimate the Feigenbaum constant δ ≈ 4.669 from the bifurcation points | Dynamical systems | ⭐⭐ |
| 4 | **Lorenz attractor** | 3D trajectory with your RK4 from [06_numerical](../06_numerical_methods/README.md) | Two starting points 10⁻⁹ apart: distance vs. time (log y) – the butterfly effect and the Lyapunov time | ODEs, chaos | ⭐⭐ |
| 5 | **Chaos game** | Sierpinski triangle from 10⁶ random jumps | Barnsley fern (an iterated function system with 4 affine maps) | Randomness, affine maps | ⭐ |

## 🎲 Probability & Randomness

| # | Challenge | Minimum | Stretch | Trains | ⭐ |
|---|---|---|---|---|---|
| 6 | **Buffon's needle** | π estimate with a visualization of the needles (hits colored) | Convergence plot and confidence band. Compare the efficiency with the Monte Carlo π from [python/03](../../python/03_numpy/README.md) | Geometric probability | ⭐ |
| 7 | **Animated Galton board** | Balls fall and pile up into a binomial distribution | A skewed board (p ≠ ½) and comparison with the normal approximation | CLT | ⭐⭐ |
| 8 | **Benford's law** | First digits of 2ⁿ, n!, Fibonacci numbers and simulated stock prices (GBM) | Real data (market caps, populations). When does Benford **not** hold? | Log-uniform distribution | ⭐ |
| 9 | **Self-avoiding walk** | Draw 2D SAW paths | Estimate the mean end-to-end distance ∝ n^ν with ν ≈ 3/4 (log-log fit) | Simulation, scaling laws | ⭐⭐⭐ |

## 🔬 Math with a Quant Connection

| # | Challenge | Minimum | Stretch | Trains | ⭐ |
|---|---|---|---|---|---|
| 10 | **Random matrix theory** ⭐ *especially important* | Eigenvalues of the correlation matrix of N = 200 independent noise series of length T = 1000 as a histogram, overlaid with the **Marchenko-Pastur density** (q = N/T) | With 3 built-in "factors": which eigenvalues stick out above the MP edge λ₊ = (1 + √q)²? "Clip" the noise eigenvalues and compare the out-of-sample portfolio variance | Linear algebra, statistics, covariance estimation | ⭐⭐⭐ |
| 11 | **Fourier series & Gibbs** | Square and sawtooth waves with 1, 3, 10 and 50 terms | Animated epicycles that draw a figure (e.g. your initials) | Fourier analysis | ⭐⭐ |
| 12 | **Brownian bridges as art** | 500 bridges with transparency, color-coded by their maximum | Conditioned paths: a BM that hits a given value at t = 1 (option "pinning") | Stochastic processes | ⭐ |
| 13 | **Volatility smile from jumps** | Option prices in the Merton jump-diffusion model via Monte Carlo, implied vol vs. strike | Smiles for different maturities: why does it flatten? | Derivatives, numerics | ⭐⭐⭐ |

## 🧮 Discrete Math & Number Theory

| # | Challenge | Minimum | Stretch | Trains | ⭐ |
|---|---|---|---|---|---|
| 14 | **Ulam spiral** | Primes on a number spiral (sieve from [python/01](../../python/01_core/README.md)) | Sacks spiral (polar coordinates). Mark Euler's polynomial n² + n + 41 | Number theory, grids | ⭐ |
| 15 | **Collatz tree** | Stopping times for n ≤ 10⁶ as a scatter (vectorized!) | Collatz "coral" (paths as angle changes) | Vectorization | ⭐⭐ |
| 16 | **Game of Life** | Conway's game via 2D convolution (`scipy.signal.convolve2d`) as an animation | Gosper glider gun. Torus boundary. With Numba on 4000×4000 | Cellular automata, performance | ⭐⭐ |
| 17 | **Domain coloring** | Complex functions f(z) = (z² − 1)(z − 2 − i)² / (z² + 2 + 2i) as a color image (phase = hue, modulus = brightness) | Mark zeros and poles automatically | Complex analysis | ⭐⭐ |

## 🏆 Meta Challenge

**"Math poster"** ⭐⭐⭐ – Pick your 6 best charts and combine them with `GridSpec` into an A2 poster (PDF, 300 dpi)
with short explanatory texts. Hang it up and pin it on GitHub. In interviews it makes a good conversation starter ("Tell me about a project you enjoyed").

## 📚 Inspiration

- [3Blue1Brown](https://www.3blue1brown.com/), videos on Fourier, complex numbers and fractals
- *Chaos and Fractals* (Peitgen, Jürgens, Saupe)
- Bouchaud & Potters: *Financial Applications of Random Matrix Theory* (review article), for challenge 10
- [Paul Bourke – Fractals](https://paulbourke.net/fractals/)

## ✅ Checklist

- [ ] At least 6 challenges (minimum) done, including no. 10 (random matrix theory)
- [ ] At least 2 stretch goals
- [ ] Math poster created
