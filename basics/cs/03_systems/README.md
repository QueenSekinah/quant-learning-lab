# 🖥️ CS 03 – Computer Systems, Operating Systems & Networks

> **Goal:** Understand what happens *underneath* your code: CPU, caches, memory, processes, threads, system calls,
> the network stack. For quant developer, SWE and HFT roles this is **core knowledge**, because this is exactly where latency comes from.
> Interviews ask: "What happens when …?"
> **Duration:** ~4 weeks · **Prerequisites:** [cpp/01–03](../../cpp/README.md), [02_linux_git](../02_linux_git/README.md) · **Phase:** 2–3

---

## 🎯 Learning Objectives

### Computer Architecture
- [ ] From C++ to machine code: registers, the stack, calling conventions, reading assembly (Godbolt)
- [ ] Memory hierarchy & caches: cache lines, associativity, TLB, prefetching, NUMA
- [ ] Pipelining, branch prediction, out-of-order execution, SIMD
- [ ] Integer and floating-point representation, endianness (network protocols are big-endian!)

### Operating Systems
- [ ] Processes vs. threads, context switches, the scheduler, CPU affinity, core isolation (`isolcpus`)
- [ ] Virtual memory: pages, page faults, huge pages, `mmap`
- [ ] System calls and their cost, user space vs. kernel space
- [ ] Synchronization in the OS: futexes, spinlocks, interrupts
- [ ] I/O models: blocking, non-blocking, `select`/`poll`/`epoll`, `io_uring`

### Networks
- [ ] OSI/TCP-IP layers, Ethernet, IP, **TCP vs. UDP**
- [ ] TCP: handshake, flow control, Nagle's algorithm (`TCP_NODELAY`!), head-of-line blocking
- [ ] **UDP multicast**: this is how exchanges distribute market data (e.g. Nasdaq ITCH, CME MDP)
- [ ] Socket programming (Python and C++)
- [ ] Kernel bypass (concept): DPDK, Solarflare/OpenOnload, FPGA network cards. Why HFT uses them
- [ ] Exchange protocols at a glance: **FIX** (text, order entry), **ITCH/OUCH** (binary, Nasdaq), SBE

## 🧪 Exercises

| # | Exercise | ⭐ |
|---|---|---|
| 1 | **Reading assembly:** compile 5 small functions (a loop, a `switch`, a virtual call, `std::vector` access, a lambda) on [godbolt.org](https://godbolt.org) with `-O2`. Explain every line of the output of one function | ⭐⭐ |
| 2 | **Endianness:** write `read_be_u32(const uint8_t*)` and `read_be_u64(...)` (big-endian → host) in C++ without UB (no type punning via pointer casts – use shifts, or `std::memcpy` + `std::byteswap` from C++23) | ⭐⭐ |
| 3 | **Measuring page faults (WSL/Linux):** write to a large array once with and once without touching it first ("pre-faulting"). Measure with `perf stat -e page-faults` | ⭐⭐ |
| 4 | **Cost of a context switch:** two threads play ping-pong via a condition variable. How many round trips per second? Compare with busy-spinning on an atomic ([cpp/06](../../cpp/06_concurrency/README.md)) | ⭐⭐⭐ |
| 5 | **TCP echo server:** in Python (`socket`, then `asyncio`) and in C++ (POSIX sockets under WSL/Linux). A client measures the round-trip latency for 10⁴ messages, with and without `TCP_NODELAY` | ⭐⭐ |
| 6 | **UDP multicast feed:** an "exchange" process sends quotes as binary structs via multicast (e.g. 239.1.1.1:5000), two receivers listen in. Sequence numbers in every message. Detect lost packets (gaps)! | ⭐⭐⭐ |
| 7 | **Parsing FIX messages:** a parser for FIX 4.4 (`8=FIX.4.4\|9=...\|35=D\|...\|10=...`, where `\|` stands for the SOH byte `0x01`) with checksum (tag 10) and length check (tag 9). Generate a NewOrderSingle | ⭐⭐ |
| 8 | **epoll (WSL/Linux, C++):** a server that serves 100 concurrent connections with a single thread and `epoll` | ⭐⭐⭐ |
| 9 | **"What happens when …" essay:** describe on one page everything that happens when your program executes `printf("hi\n")` (libc buffer, the `write` syscall, the kernel, the TTY …) | ⭐⭐ |

## ✍️ Comprehension Questions (typical for QD/SWE interviews)

1. What happens between typing a URL and the page being displayed? (DNS, TCP, TLS, HTTP …)
2. Process vs. thread: what do they share, what not? What does a context switch cost, and why?
3. What is virtual memory, and what happens on a page fault?
4. Why do exchanges distribute market data via UDP multicast instead of TCP? How do receivers deal with packet loss?
5. What does Nagle's algorithm do, and why do trading systems turn it off?
6. What is kernel bypass, and which problem does it solve?
7. What is false sharing? What is a TLB miss?
8. What is the difference between `select`, `poll` and `epoll`?
9. How would you measure the latency between two machines with microsecond accuracy? (Clock synchronization, PTP, hardware timestamps)

## 📚 Resources

- *Computer Systems: A Programmer's Perspective* (Bryant & O'Hallaron, "CS:APP"), **the** book for this module
- *Operating Systems: Three Easy Pieces* ([free](https://pages.cs.wisc.edu/~remzi/OSTEP/))
- *Computer Networking: A Top-Down Approach* (Kurose & Ross)
- [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/) (free), sockets in C
- *The Linux Programming Interface* (Michael Kerrisk) as a reference
- Nasdaq TotalView-ITCH 5.0 specification (PDF on nasdaqtrader.com), preparation for [P10](../../../projects/P10_itch_feed_handler/README.md)

## ✅ Completion Checklist

- [ ] Exercises 1, 2, 5 and 6 done
- [ ] At least 7 comprehension questions answered fluently
- [ ] CS:APP chapters 1–3, 5, 6, 9 read
