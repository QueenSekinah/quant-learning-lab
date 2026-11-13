# 📊 Python 05 – matplotlib & Visualization

> **Goal:** Show data so that the message lands within three seconds and the picture does not lie.
> In research you have to convince others (and yourself) with charts.
> **Duration:** ~1–2 weeks · **Prerequisites:** [03_numpy](../03_numpy/README.md), [04_pandas](../04_pandas/README.md) · **Phase:** 1
> **Files:** [`sample_data.py`](sample_data.py) (given data) · your scripts `task01_*.py` … · output to `figures/`

This module has **no automated tests**, because whether a plot is good is decided by a human.
Instead, check every chart against the [checklist](#-checklist-good-charts) below.

---

## 🎯 Learning Objectives

- [ ] The **object-oriented API** (`fig, ax = plt.subplots()`) instead of the pyplot state machine
- [ ] Anatomy: Figure, Axes, Axis, Artist, ticks, legend, colorbar
- [ ] Layouts: `subplots`, `sharex`, `GridSpec`, `constrained_layout`
- [ ] Choose the right chart type for what the data needs to show
- [ ] Choose color by its job: categorical, sequential, diverging
- [ ] Log scales, annotations, colorbars, 3D, animations, widgets
- [ ] Your own reusable style module (`plot_style.py`)

## 📖 Theory: Form and Color

**Form first, then color.** First ask yourself what the chart is supposed to show:

| What the data needs to show | Good form |
|---|---|
| Development over time | Line (for prices often on a log scale or normalized to 100) |
| Distribution | Histogram / KDE, QQ plot for the tails |
| Relationship between two quantities | Scatter, optionally with a regression line |
| Comparison of categories | Bars (horizontal for long names) |
| Matrix (e.g. correlation) | Heatmap |
| A single number | **No chart** – just write the number in large type |

**Color by its job:**

- **Categorical** (identity: asset A, B, C): a fixed order and always the same color per entity.
- **Sequential** (magnitude: volume, density): *one* hue from light to dark, e.g. `Blues` or `viridis`.
  Never `jet` or a rainbow.
- **Diverging** (sign: returns, correlation): two opposing hues with a neutral midpoint,
  e.g. `RdBu_r`. The midpoint belongs **at 0** – use `TwoSlopeNorm(vcenter=0)` for that.

A colorblind-safe categorical palette for your style (keep the order):

```python
PALETTE = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100",
           "#e87ba4", "#008300", "#6250d6", "#e34948"]
```

## 🧪 Exercises

Create one script `taskNN_name.py` per exercise. Each script saves its chart with
`fig.savefig(FIG_DIR / "taskNN.png", dpi=150, bbox_inches="tight")`, where
`FIG_DIR = Path(__file__).parent / "figures"`.

| # | Exercise | What you learn | ⭐ |
|---|---|---|---|
| 1 | **Style module** `plot_style.py` with a function `apply_style()`. It sets `rcParams`: the palette as `axes.prop_cycle`, thin lines (1.5–2 pt), a subtle grid, no top and right spines, readable font sizes. All further exercises import it | rcParams, reuse | ⭐ |
| 2 | **Price history:** `prices()` normalized to 100, one plot. Each line is labeled directly at its right end, plus a legend. Then the same chart with a log y-axis. When is which one better? | Lines, direct labels, log scale | ⭐ |
| 3 | **Three panels** stacked with `sharex=True`: price, daily return (thin bars), 21-day volatility. **No** second y-axis – each quantity gets its own panel | `subplots`, shared axes | ⭐⭐ |
| 4 | **Distribution:** histogram of `fat_tailed_returns()` with a normal distribution overlaid (same mean and std). To the right, a **QQ plot** that you build yourself (sorted data vs. normal quantiles). Where are the fat tails easier to see? | Histogram, density, QQ | ⭐⭐ |
| 5 | **Correlation heatmap** of `returns()`: diverging color scale centered at 0, values in the cells, a colorbar, axis labels with the asset names | `imshow`, `TwoSlopeNorm`, annotation | ⭐⭐ |
| 6 | **Build candlesticks yourself:** resample `ticks()` into 15-minute bars and draw them with `ax.vlines` (wick) and `ax.bar` (body). Rising and falling candles get different colors, with a volume panel below | Low-level artists | ⭐⭐⭐ |
| 7 | **Beta scatter:** return of asset D vs. an equally weighted "market" portfolio, OLS line and 95 % confidence band. Annotation "β = …" at the line | Scatter, `fill_between`, `annotate` | ⭐⭐ |
| 8 | **3D surface:** `bs_call` over S ∈ [50, 150] and T ∈ [0.01, 2] with `plot_surface`, contour lines underneath (`contour` with `offset`). Additionally the 2D version as `contourf`. Which one is more honest to read? | 3D, contours | ⭐⭐ |
| 9 | **Animation "central limit theorem":** the histogram of the means of n exponential random numbers for n = 1…50, with a normal distribution as overlay. Save as a GIF with `PillowWriter` | `FuncAnimation` | ⭐⭐⭐ |
| 10 | **Interactive:** GBM fan chart (5/25/50/75/95 % quantiles of 1000 paths) with a `Slider` for μ and σ that updates live | `matplotlib.widgets` | ⭐⭐⭐ |
| 11 | **Strategy tearsheet** (2×2 with `GridSpec`, as PNG **and** PDF): equity curve, underwater plot (drawdown as an area below 0), monthly returns heatmap (year × month, diverging), return distribution with the 5 % VaR marked | Composition, report design | ⭐⭐⭐ |
| 12 | **Lying with charts:** produce two versions of the same data. One is misleading (truncated y-axis, two y-axes, rainbow color scale), the other is honest. Write down in 3 sentences why the first one deceives | Critical reading | ⭐ |

> 💡 Math visualizations (linear maps, fractals, convergence plots …) follow in
> [basics/math](../../math/README.md). There you reuse your style module.

## ✅ Checklist: Good Charts

Check **every** chart:

- [ ] The chart type matches what the data needs to show (table above)
- [ ] Axes are labeled, with units (%, $, days, bp)
- [ ] The title states the **message** ("B has twice the volatility of A"), not just "Volatility"
- [ ] **Only one y-axis.** Two quantities on different scales get two panels or are normalized to 100
- [ ] Categorical colors have a fixed order. Every entity keeps its color across all charts
- [ ] Sequential uses one hue; diverging has a neutral midpoint at 0. No rainbow
- [ ] From 2 series on there is a legend; with ≤ 4 series, direct labels as well. Identity never depends on color alone
- [ ] Thin lines, a subtle grid (light, solid), no superfluous frames
- [ ] Don't label every point, only what matters (end value, extremum)
- [ ] More than 8 categories? Then group them into "Other" or use small multiples
- [ ] The y-axis of bar charts starts at 0
- [ ] Still readable when printed in grayscale? (line styles or markers as a second encoding)

## ✍️ Comprehension Questions

1. What is the difference between `plt.plot(...)` and `ax.plot(...)`? Why is the OO API better in scripts?
2. When is a log scale the more honest representation for prices?
3. Why are two y-axes in one plot almost always misleading?
4. Why is `jet` a bad colormap? (Keywords: perceived lightness, color blindness)
5. Histogram vs. KDE: which parameters (bin width, bandwidth) can distort the picture?

## 📚 Resources

- [matplotlib: Quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html) and [Anatomy of a figure](https://matplotlib.org/stable/gallery/showcase/anatomy.html)
- [Scientific Visualization: Python + Matplotlib](https://github.com/rougier/scientific-visualization-book) (Rougier, free)
- [Choosing Colormaps](https://matplotlib.org/stable/users/explain/colors/colormaps.html)
- *The Visual Display of Quantitative Information* (Tufte), the classic on "data-ink"
- *Fundamentals of Data Visualization* (Claus Wilke, [free online](https://clauswilke.com/dataviz/))

## ✅ Completion Checklist

- [ ] `plot_style.py` exists and is used everywhere
- [ ] Exercises 1–8 and 11 done, 9/10/12 as a bonus
- [ ] Every chart checked against the checklist
- [ ] The tearsheet (exercise 11) is good enough that you reuse it in [P04](../../../projects/P04_backtester/README.md)
