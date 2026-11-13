# Research Memo: <Title>

**Author:** <name> · **Date:** <YYYY-MM-DD> · **Status:** draft / final · **Code version:** <Git commit>

> At most 4 pages. Write it so that a busy portfolio manager can decide after the summary
> whether to keep reading.

## 1. Summary (3–5 sentences)

What was tested, what is the main result (with a number and its uncertainty), and what is the recommendation?

## 2. Hypothesis & Economic Rationale

- Hypothesis (formulated **before** the test):
- Why should the effect exist? Who is the counterparty, who loses money?
- Why has it not been arbitraged away (yet)?

## 3. Data

| | |
|---|---|
| Source | |
| Universe | (point-in-time? survivorship-free?) |
| Period | in-sample / out-of-sample / holdout |
| Frequency | |
| Known issues | |

## 4. Method

Signal construction, normalization, portfolio construction, rebalancing, cost model, validation scheme (walk-forward, purging, embargo).

## 5. Results

| Metric | In-sample | Out-of-sample | Holdout |
|---|---|---|---|
| IC (mean / IR) | | | |
| Sharpe gross / net | | | |
| Max drawdown | | | |
| Turnover | | | |

Charts: cumulative return (net), IC over time, quantile returns.

## 6. Robustness

- Sub-periods, crises (2008, 2020, 2022)
- Cost sensitivity
- Parameter sensitivity (a heatmap instead of a single "best" combination)
- Other universes or markets

## 7. Multiple Testing: Disclosure

- How many variants/parameters were tried **in total**?
- The expected maximum Sharpe for this number of trials (deflated Sharpe) compared with the result

## 8. Risks & Limitations

What could explain the result without a real effect existing? Capacity? Crowding? Regime dependence?

## 9. Conclusion & Next Steps

A clear recommendation (pursue / discard / more data needed) and concrete next experiments.
