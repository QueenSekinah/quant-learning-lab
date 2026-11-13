#pragma once
// ============================================================================
// Module 06 – Concurrency: threads, mutexes, condition variables, atomics,
// lock-free, thread pools
//
// To test:  cmake --build --preset debug && build/debug/test_concurrency.exe
//
// Note: if a test hangs (deadlock), CTest aborts it after 60 s. When started
// directly: Ctrl+C. Data races can only be found reliably with
// ThreadSanitizer under Linux/WSL:  -fsanitize=thread  (see 08_tooling).
//
// As in module 03: the stub destructors are empty – implement them!
// A ThreadPool whose destructor does not join its threads terminates the
// program via std::terminate.
// ============================================================================

#include <array>
#include <atomic>
#include <condition_variable>
#include <cstddef>
#include <cstdint>
#include <functional>
#include <future>
#include <memory>
#include <mutex>
#include <optional>
#include <queue>
#include <random>
#include <stdexcept>
#include <thread>
#include <type_traits>
#include <vector>

#include "todo.hpp"

namespace ex {

// ===========================================================================
// Exercise 1 ⭐⭐ – A thread-safe queue (mutex + condition variable)
//
//  * push(x): enqueue and wake ONE waiting consumer;
//             after close() -> std::runtime_error
//  * pop():   blocks until an element is available OR the queue is closed;
//             closed and empty -> std::nullopt
//  * try_pop(): never blocks
//  * close(): wake all waiters
//  Careful: spurious wakeups – use cv.wait(lock, predicate).
// ===========================================================================
template <class T>
class ThreadSafeQueue {
public:
    ThreadSafeQueue() {
        todo();
    }

    void push(T value) {
        todo();
    }

    std::optional<T> pop() {
        todo();
    }

    std::optional<T> try_pop() {
        todo();
    }

    void close() {
        todo();
    }

    std::size_t size() const {
        todo();
    }

private:
    // TODO: members (mutable std::mutex, std::condition_variable, std::queue<T>, bool)
};

// ===========================================================================
// Exercise 2 ⭐ – Parallel summation with std::thread
// Split the vector into n_threads blocks of (almost) equal size; every thread
// sums its block into its OWN variable (no data race!).
// n_threads == 0 -> std::invalid_argument
// ===========================================================================
inline long long parallel_sum(const std::vector<int>& v, unsigned n_threads) {
    todo();
}

// ===========================================================================
// Exercise 3 ⭐ – Preventing data races: mutex vs. atomic
// n_threads threads each increment a shared counter `per_thread` times.
// The result must be exactly n_threads * per_thread. Afterwards, measure in a
// release build which variant is faster (README, bonus 2).
// ===========================================================================
inline long long count_with_mutex(unsigned n_threads, long long per_thread) {
    todo();
}

inline long long count_with_atomic(unsigned n_threads, long long per_thread) {
    todo();
}

// ===========================================================================
// Exercise 4 ⭐⭐ – A spinlock with std::atomic_flag
// lock(): keep trying as long as test_and_set(acquire) returns true
// unlock(): clear(release);  try_lock(): exactly one attempt
// Satisfies "Lockable" -> works with std::lock_guard<Spinlock>.
// ===========================================================================
class Spinlock {
public:
    Spinlock() {
        todo();
    }

    void lock() {
        todo();
    }

    bool try_lock() {
        todo();
    }

    void unlock() {
        todo();
    }

private:
    // TODO: members (std::atomic_flag)
};

// ===========================================================================
// Exercise 5 ⭐⭐⭐ – A lock-free single-producer/single-consumer queue
//
// The heart of many low-latency systems (e.g. feed handler -> strategy).
// A ring buffer with N slots (N a power of two), capacity N - 1.
//  * head_ (reading) belongs to the consumer, tail_ (writing) to the producer
//  * try_push: full -> false. First write the element, then publish tail_ with
//    memory_order_release
//  * try_pop: empty -> nullopt. Read tail_ with memory_order_acquire
//  * Bonus: put head_ and tail_ on different cache lines (alignas(64))
// ===========================================================================
template <class T, std::size_t N>
class SpscQueue {
    static_assert(N >= 2 && (N & (N - 1)) == 0, "N must be a power of two >= 2");

public:
    SpscQueue() {
        todo();
    }

    bool try_push(const T& value) {
        todo();
    }

    std::optional<T> try_pop() {
        todo();
    }

    static constexpr std::size_t capacity() { return N - 1; }

private:
    // TODO: members (std::array<T, N>, two std::atomic<std::size_t>)
};

// ===========================================================================
// Exercise 6 ⭐⭐⭐ – A thread pool with futures
//
//  * ThreadPool(n): n worker threads (n == 0 -> std::invalid_argument)
//  * submit(f): enqueue a task, return a std::future for the result.
//    Exceptions thrown in f end up in the future (packaged_task takes care of that).
//  * ~ThreadPool(): finish the remaining tasks, then join all threads
//  Hint: a std::packaged_task<R()> inside a std::shared_ptr, so that it fits into a
//  std::function<void()>.
// ===========================================================================
class ThreadPool {
public:
    explicit ThreadPool(unsigned n_threads) {
        todo();
    }

    ~ThreadPool() {
        // TODO: stop, wake everyone, join everyone
    }

    ThreadPool(const ThreadPool&) = delete;
    ThreadPool& operator=(const ThreadPool&) = delete;

    template <class F>
    std::future<std::invoke_result_t<F>> submit(F f) {
        todo();
    }

    std::size_t size() const {
        todo();
    }

private:
    // TODO: members + a private worker loop
};

// ===========================================================================
// Exercise 7 ⭐⭐ – std::async: parallel & reproducible Monte Carlo
//
// Estimate π with `samples` random points, split across n_threads tasks via
// std::async(std::launch::async, ...). Task i uses its OWN
// std::mt19937_64 with seed (seed + i) – so the result is always identical
// for identical arguments. n_threads == 0 -> std::invalid_argument
// ===========================================================================
inline double parallel_pi(std::uint64_t samples, unsigned n_threads, std::uint64_t seed) {
    todo();
}

}  // namespace ex
