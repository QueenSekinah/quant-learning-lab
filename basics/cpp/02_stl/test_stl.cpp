// Tests for module 02 – STL. Do not modify – implement ex_stl.hpp.
#include <chrono>
#include <random>

#include "check.hpp"
#include "ex_stl.hpp"

using namespace ex;
using Strings = std::vector<std::string>;

TEST_CASE("unique_sorted") {
    CHECK_EQ(unique_sorted({5, 1, 3, 1, 5, 2}), (std::vector<int>{1, 2, 3, 5}));
    CHECK(unique_sorted({}).empty());
    CHECK_EQ(unique_sorted({7, 7, 7}), (std::vector<int>{7}));
}

TEST_CASE("word_count") {
    const auto counts = word_count("Buy AAPL, buy MSFT! BUY... aapl? 42");
    CHECK_EQ(counts.size(), std::size_t{4});
    CHECK_EQ(counts.at("buy"), 3);
    CHECK_EQ(counts.at("aapl"), 2);
    CHECK_EQ(counts.at("msft"), 1);
    CHECK_EQ(counts.at("42"), 1);
    CHECK(word_count("  ,,, ").empty());
}

TEST_CASE("top_k_words") {
    const auto top = top_k_words("b a c b a b d", 3);
    const std::vector<std::pair<std::string, int>> expected{{"b", 3}, {"a", 2}, {"c", 1}};
    CHECK_EQ(top, expected);
    CHECK_EQ(top_k_words("x", 10).size(), std::size_t{1});
}

TEST_CASE("moving_average") {
    const auto ma = moving_average({1, 2, 3, 4, 5}, 2);
    CHECK_EQ(ma.size(), std::size_t{4});
    CHECK_NEAR(ma[0], 1.5, 1e-12);
    CHECK_NEAR(ma[3], 4.5, 1e-12);
    CHECK(moving_average({1, 2}, 3).empty());
    CHECK_THROWS_AS(moving_average({1, 2}, 0), std::invalid_argument);
}

TEST_CASE("kth_largest") {
    CHECK_EQ(kth_largest({3, 2, 1, 5, 6, 4}, 2), 5);
    CHECK_EQ(kth_largest({3, 2, 3, 1, 2, 4, 5, 5, 6}, 4), 4);
    CHECK_EQ(kth_largest({7}, 1), 7);
    CHECK_THROWS_AS(kth_largest({1, 2}, 0), std::out_of_range);
    CHECK_THROWS_AS(kth_largest({1, 2}, 3), std::out_of_range);
}

TEST_CASE("merge_sorted") {
    CHECK_EQ(merge_sorted({1, 4, 9}, {2, 3, 10, 11}), (std::vector<int>{1, 2, 3, 4, 9, 10, 11}));
    CHECK_EQ(merge_sorted({}, {1}), (std::vector<int>{1}));
}

TEST_CASE("vwap") {
    const std::vector<Trade> trades{{"A", 10.0, 100}, {"A", 11.0, -300}, {"B", 50.0, 0}};
    CHECK_NEAR(vwap(trades), (10.0 * 100 + 11.0 * 300) / 400.0, 1e-12);
    CHECK_THROWS_AS(vwap({}), std::invalid_argument);
}

TEST_CASE("filter_by_symbol") {
    const std::vector<Trade> trades{{"A", 1, 1}, {"B", 2, 2}, {"A", 3, 3}};
    const auto a = filter_by_symbol(trades, "A");
    CHECK_EQ(a.size(), std::size_t{2});
    CHECK_EQ(a[1].qty, 3);
    CHECK(filter_by_symbol(trades, "C").empty());
}

TEST_CASE("first_above") {
    CHECK_EQ(first_above({1.0, 5.0, 2.0, 7.0}, 4.0), std::optional<std::size_t>{1});
    CHECK_EQ(first_above({1.0, 2.0}, 4.0), std::optional<std::size_t>{});
}

TEST_CASE("two_sum") {
    using P = std::pair<std::size_t, std::size_t>;
    CHECK_EQ(two_sum({2, 7, 11, 15}, 9), std::optional<P>(P{0, 1}));
    CHECK_EQ(two_sum({3, 2, 4}, 6), std::optional<P>(P{1, 2}));
    CHECK_EQ(two_sum({3, 3}, 6), std::optional<P>(P{0, 1}));
    CHECK_EQ(two_sum({1, 2, 3}, 100), std::optional<P>{});
}

TEST_CASE("two_sum_large_is_fast") {
    std::vector<int> v(60'000);
    std::iota(v.begin(), v.end(), 0);
    const auto start = std::chrono::steady_clock::now();
    const auto res = two_sum(v, 119'997);  // 59'998 + 59'999
    const auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(
                        std::chrono::steady_clock::now() - start).count();
    CHECK(res.has_value());
    CHECK_EQ(res->second, std::size_t{59'999});
    CHECK(ms < 1000);  // O(n^2) would be ~1.8*10^9 steps here
}

TEST_CASE("net_positions") {
    const std::vector<Trade> trades{{"A", 1, 10}, {"B", 1, 5}, {"A", 1, -4}, {"B", 1, -5}};
    const std::map<std::string, int> expected{{"A", 6}};
    CHECK_EQ(net_positions(trades), expected);
}

TEST_CASE("running_median") {
    RunningMedian rm;
    CHECK_THROWS_AS(rm.median(), std::runtime_error);
    rm.add(5);
    CHECK_NEAR(rm.median(), 5.0, 1e-12);
    rm.add(1);
    CHECK_NEAR(rm.median(), 3.0, 1e-12);
    rm.add(10);
    CHECK_NEAR(rm.median(), 5.0, 1e-12);
    rm.add(2);
    CHECK_NEAR(rm.median(), 3.5, 1e-12);
    CHECK_EQ(rm.size(), std::size_t{4});
}

TEST_CASE("running_median_random") {
    std::mt19937 gen(42);
    std::uniform_real_distribution<double> dist(-100, 100);
    RunningMedian rm;
    std::vector<double> seen;
    for (int i = 0; i < 501; ++i) {
        const double x = dist(gen);
        rm.add(x);
        seen.push_back(x);
    }
    std::sort(seen.begin(), seen.end());
    CHECK_NEAR(rm.median(), seen[250], 1e-12);
}

TEST_CASE("sliding_window_max") {
    CHECK_EQ(sliding_window_max({1, 3, -1, -3, 5, 3, 6, 7}, 3), (std::vector<int>{3, 3, 5, 5, 6, 7}));
    CHECK_EQ(sliding_window_max({4, 2}, 1), (std::vector<int>{4, 2}));
    CHECK(sliding_window_max({1, 2}, 3).empty());
    CHECK_THROWS_AS(sliding_window_max({1}, 0), std::invalid_argument);
}

TEST_CASE("join") {
    CHECK_EQ(join({"a", "b", "c"}, ", "), std::string("a, b, c"));
    CHECK_EQ(join({}, ", "), std::string(""));
    CHECK_EQ(join({"x"}, "|"), std::string("x"));
}

TEST_CASE("group_anagrams") {
    const auto groups = group_anagrams({"eat", "tea", "tan", "ate", "nat", "bat"});
    const std::vector<Strings> expected{{"ate", "eat", "tea"}, {"bat"}, {"nat", "tan"}};
    CHECK_EQ(groups, expected);
    CHECK(group_anagrams({}).empty());
}

CHECK_MAIN("02_stl")
