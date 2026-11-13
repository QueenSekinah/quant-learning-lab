# P10 – Nasdaq ITCH Feed Handler (C++ + Python)

| | |
|---|---|
| **Difficulty** | ⭐⭐⭐ |
| **Duration** | ~4 weeks |
| **Languages / tools** | C++20, CMake, memory-mapped I/O, Python (pandas/Parquet) for the analysis |
| **Phase** | 4 (after [P03](../P03_order_book_engine/README.md), [P09](../P09_low_latency_toolkit/README.md), [cs/03](../../basics/cs/03_systems/README.md)) |
| **Roles** | QR ⭐ · QT ⭐ · QD ⭐⭐⭐ |

## 🎯 Goal

Process real exchange data at the message level: a parser for the binary **Nasdaq TotalView-ITCH 5.0** protocol reads a
historical trading day. From it, the complete order book of every stock is reconstructed, statistics are computed and handed to Python.

## 💼 Why It Matters

Feed handlers are the entry point of every trading system. The project combines binary parsing, endianness, performance, correctness
on real data and order book logic – exactly the mix HFT firms are looking for. And it is **real** data, not a toy.

## 🧰 Prerequisites

- [P03](../P03_order_book_engine/README.md) (order book), [P09](../P09_low_latency_toolkit/README.md) (measurement)
- [cs/03_systems](../../basics/cs/03_systems/README.md) exercise 2 (reading big-endian)
- Read the **ITCH 5.0 specification** (PDF on nasdaqtrader.com) thoroughly

## 📋 Milestones

### M1 – Data & specification
- [ ] Get a sample file of one trading day. Nasdaq publishes historical sample files (search for
      "Nasdaq ITCH sample data", server `emi.nasdaq.com`). **Careful:** several GB compressed – start with a part of it
- [ ] Summarize the message types in a table: system event (S), stock directory (R), add order (A/F), order executed (E/C),
      order cancel (X), order delete (D), order replace (U), trade (P) …
- [ ] Understand the framing: a 2-byte length prefix per message in the files

### M2 – Parser
- [ ] Read the file via `mmap` (Linux) or the memory-mapping API (Windows), without copying
- [ ] Zero-copy "views" per message type with big-endian decoding (no UB through pointer casts!) and dispatch via `switch`
- [ ] Counters per message type. A plausibility check against known orders of magnitude (hundreds of millions of messages per day)

### M3 – Order book reconstruction
- [ ] One book per `stock_locate` (your P03 engine or a lean variant). Apply add/execute/cancel/delete/replace correctly
- [ ] Consistency checks: no negative quantities, no crossed book outside of auctions, executed volumes = trades
- [ ] Selected symbols: top-of-book snapshots on a fixed time grid (e.g. every second)

### M4 – Analysis in Python
- [ ] Export (CSV/Parquet) of trades, snapshots and statistics per symbol
- [ ] A notebook: spread over the day, the volume profile (U-shape!), order lifetimes (how many orders are deleted < 1 s after being placed?),
      the message rate per second, making the opening and closing auctions visible

### M5 – Performance
- [ ] Throughput (messages/s) for the whole day, profile with `perf`, fix and document bottlenecks
- [ ] Optional: multithreading (one parser thread, book threads per symbol group via the SPSC queues from [P09](../P09_low_latency_toolkit/README.md))

## ✅ Definition of Done

- A complete trading day is processed without errors, the consistency checks pass
- Throughput ≥ 10M messages/s single-threaded (release build, file in the page cache)
- An analysis notebook with ≥ 5 insights into real market structure, README (in English)

## 🚀 Extensions

- **Live simulation:** "play back" the file via UDP multicast (MoldUDP64 framing, sequence numbers), with deliberate packet loss and gap detection
- Your own compact binary format for faster replays
- Comparison with a second day: what is stable, what isn't?

## ⚠️ Typical Pitfalls

- Forgetting big-endian – then every number is "garbage"
- `reinterpret_cast` on unaligned data (UB): use `std::memcpy` or byte shifts
- Handling order replace (U) correctly: delete the old order, insert the new one with a *new* ID, priority is lost
- Memory: too many orders in the book at the same time – use pools and compact structs

## 🗣️ Afterwards, in an Interview You Can …

- explain how exchanges disseminate market data (multicast, sequence numbers, recovery)
- explain binary parsing without undefined behavior
- present real microstructure insights from your own data

## 📚 Resources

- Nasdaq TotalView-ITCH 5.0 Specification (nasdaqtrader.com)
- MoldUDP64 Specification (Nasdaq)
- [cs/03_systems](../../basics/cs/03_systems/README.md) resources on networking
- *Trades, Quotes and Prices* (Bouchaud et al.) for interpretation

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- Which bug took the longest?
- Which 3 sentences do I say about this project in an interview?
