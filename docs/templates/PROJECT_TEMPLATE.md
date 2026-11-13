<!--
  English README template for portfolio projects.
  Copy this file to projects/PNN_<name>/README.md (or into a separate public repo) and fill it in.
  Recruiters and interviewers will skim it in 60 seconds: lead with the result and a figure.
-->

# <Project Name>

> One sentence: what it is and why it is interesting.
> e.g. "A C++20 limit order book and matching engine processing 12M messages/s with p99 latency of 180 ns."

![Main result figure](docs/figures/main.png)

## Highlights

- **Result 1** with a number (throughput, Sharpe net of costs, error vs. benchmark, …)
- **Result 2** – what makes this non-trivial
- **Result 3** – how correctness was verified (tests, differential testing, cross-checks)

## Overview

What problem does this solve? What is the scope (and what is deliberately out of scope)?

## Architecture

```mermaid
flowchart LR
    A[Input] --> B[Component] --> C[Output]
```

Short description of each component and the main data flow.

## Key Design Decisions

| Decision | Alternatives considered | Why |
|---|---|---|
| e.g. integer ticks for prices | double | exact comparisons, deterministic matching |

## Results

Tables and figures. Always state the **method** (hardware, data period, costs, number of trials).

## How to Run

```bash
# setup
# run
# test
```

## Testing

What is tested and how (unit, integration, property-based, sanitizers, differential tests). Coverage.

## Limitations & Future Work

Be honest. Interviewers love candid limitations.

## Lessons Learned

2–4 bullet points: what was harder than expected, what you would do differently.

## References

Papers, books, specs.
