// Tests for module 06 – Concurrency. Do not modify – implement ex_concurrency.hpp.
#include <chrono>
#include <exception>
#include <numeric>
#include <string>

#include "check.hpp"
#include "ex_concurrency.hpp"

using namespace ex;

namespace {
// Starts n threads and forwards exceptions (including TODOs) to the main thread.
template <class F>
void run_threads(unsigned n, F f) {
    std::vector<std::thread> threads;
    std::vector<std::exception_ptr> errors(n);
    for (unsigned i = 0; i < n; ++i) {
        threads.emplace_back([&, i] {
            try {
                f(i);
            } catch (...) {
                errors[i] = std::current_exception();
            }
        });
    }
    for (auto& t : threads) t.join();
    for (auto& e : errors) {
        if (e) std::rethrow_exception(e);
    }
}
}  // namespace

// --- Exercise 1 ----------------------------------------------------------------
TEST_CASE("queue_single_thread") {
    ThreadSafeQueue<int> q;
    CHECK(!q.try_pop().has_value());
    q.push(1);
    q.push(2);
    CHECK_EQ(q.size(), std::size_t{2});
    CHECK_EQ(q.pop(), std::optional<int>{1});
    CHECK_EQ(q.try_pop(), std::optional<int>{2});
    q.close();
    CHECK_EQ(q.pop(), std::optional<int>{});  // closed + empty: does not block
    CHECK_THROWS_AS(q.push(3), std::runtime_error);
}

TEST_CASE("queue_producers_consumers") {
    ThreadSafeQueue<int> q;
    constexpr int kPerProducer = 20'000;
    std::atomic<long long> consumed_sum{0};
    std::atomic<int> consumed_count{0};
    std::exception_ptr consumer_error;  // an exception must not escape a std::thread
    std::thread consumers([&] {
        try {
            run_threads(3, [&](unsigned) {
                while (auto item = q.pop()) {
                    consumed_sum += *item;
                    ++consumed_count;
                }
            });
        } catch (...) {
            consumer_error = std::current_exception();
        }
    });
    run_threads(4, [&](unsigned) {
        for (int i = 1; i <= kPerProducer; ++i) q.push(i);
    });
    q.close();
    consumers.join();
    if (consumer_error) std::rethrow_exception(consumer_error);
    CHECK_EQ(consumed_count.load(), 4 * kPerProducer);
    CHECK_EQ(consumed_sum.load(), 4LL * kPerProducer * (kPerProducer + 1) / 2);
}

// --- Exercise 2 ----------------------------------------------------------------
TEST_CASE("parallel_sum") {
    std::vector<int> v(1'000'003);
    std::iota(v.begin(), v.end(), -500'000);
    const long long expected = std::accumulate(v.begin(), v.end(), 0LL);
    for (unsigned n : {1u, 2u, 3u, 8u}) CHECK_EQ(parallel_sum(v, n), expected);
    CHECK_EQ(parallel_sum({1, 2}, 16), 3LL);  // more threads than elements
    CHECK_THROWS_AS(parallel_sum(v, 0), std::invalid_argument);
}

// --- Exercise 3 ----------------------------------------------------------------
TEST_CASE("counters_are_exact") {
    CHECK_EQ(count_with_mutex(4, 50'000), 200'000LL);
    CHECK_EQ(count_with_atomic(4, 50'000), 200'000LL);
    CHECK_EQ(count_with_atomic(1, 0), 0LL);
}

// --- Exercise 4 ----------------------------------------------------------------
TEST_CASE("spinlock") {
    Spinlock lock;
    CHECK(lock.try_lock());
    CHECK(!lock.try_lock());  // already locked
    lock.unlock();
    long long counter = 0;
    run_threads(4, [&](unsigned) {
        for (int i = 0; i < 50'000; ++i) {
            std::lock_guard guard(lock);
            ++counter;
        }
    });
    CHECK_EQ(counter, 200'000LL);
}

// --- Exercise 5 ----------------------------------------------------------------
TEST_CASE("spsc_queue_single_thread") {
    SpscQueue<int, 4> q;
    CHECK_EQ((SpscQueue<int, 4>::capacity()), std::size_t{3});
    CHECK(q.try_push(1));
    CHECK(q.try_push(2));
    CHECK(q.try_push(3));
    CHECK(!q.try_push(4));  // full
    CHECK_EQ(q.try_pop(), std::optional<int>{1});
    CHECK(q.try_push(4));
    CHECK_EQ(q.try_pop(), std::optional<int>{2});
    CHECK_EQ(q.try_pop(), std::optional<int>{3});
    CHECK_EQ(q.try_pop(), std::optional<int>{4});
    CHECK_EQ(q.try_pop(), std::optional<int>{});
}

TEST_CASE("spsc_queue_two_threads_keeps_order") {
    auto q = std::make_unique<SpscQueue<std::uint64_t, 1024>>();
    constexpr std::uint64_t kCount = 500'000;
    bool order_ok = true;
    std::uint64_t sum = 0;
    run_threads(2, [&](unsigned role) {
        if (role == 0) {
            for (std::uint64_t i = 1; i <= kCount; ++i) {
                while (!q->try_push(i)) std::this_thread::yield();
            }
        } else {
            std::uint64_t expected = 1;
            while (expected <= kCount) {
                if (auto v = q->try_pop()) {
                    if (*v != expected) order_ok = false;
                    sum += *v;
                    ++expected;
                } else {
                    std::this_thread::yield();
                }
            }
        }
    });
    CHECK(order_ok);
    CHECK_EQ(sum, kCount * (kCount + 1) / 2);
}

// --- Exercise 6 ----------------------------------------------------------------
TEST_CASE("thread_pool_results") {
    ThreadPool pool(4);
    CHECK_EQ(pool.size(), std::size_t{4});
    std::vector<std::future<long long>> futures;
    for (int i = 0; i < 100; ++i) {
        futures.push_back(pool.submit([i] { return static_cast<long long>(i) * i; }));
    }
    long long total = 0;
    for (auto& f : futures) total += f.get();
    CHECK_EQ(total, 328'350LL);  // sum of the squares 0..99
    auto text = pool.submit([] { return std::string("done"); });
    CHECK_EQ(text.get(), std::string("done"));
}

TEST_CASE("thread_pool_exceptions_and_shutdown") {
    std::atomic<int> done{0};
    {
        ThreadPool pool(2);
        auto failing = pool.submit([]() -> int { throw std::runtime_error("error in task"); });
        CHECK_THROWS_AS(failing.get(), std::runtime_error);
        for (int i = 0; i < 50; ++i) {
            pool.submit([&done] {
                std::this_thread::sleep_for(std::chrono::microseconds(100));
                ++done;
            });
        }
    }  // the destructor finishes everything and joins
    CHECK_EQ(done.load(), 50);
    CHECK_THROWS_AS(ThreadPool(0), std::invalid_argument);
}

// --- Exercise 7 ----------------------------------------------------------------
TEST_CASE("parallel_pi") {
    const double a = parallel_pi(4'000'000, 4, 42);
    const double b = parallel_pi(4'000'000, 4, 42);
    CHECK_EQ(a, b);  // reproducible
    CHECK_NEAR(a, 3.14159265358979, 0.005);
    CHECK(parallel_pi(4'000'000, 4, 43) != a);
    CHECK_NEAR(parallel_pi(1'000'001, 3, 7), 3.14159265358979, 0.01);
    CHECK_THROWS_AS(parallel_pi(10, 0, 1), std::invalid_argument);
}

CHECK_MAIN("06_concurrency")
