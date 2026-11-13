#pragma once
// ============================================================================
// Module 02 – STL: containers, algorithms, lambdas
//
// To test:  cmake --build --preset debug && build/debug/test_stl.exe
//
// Rule: use the STL! Raw for loops are only allowed here if there is no
// suitable algorithm. Every exercise has a hint about which header/algorithm
// makes it elegant.
// ============================================================================

#include <algorithm>
#include <cctype>
#include <cstddef>
#include <deque>
#include <functional>
#include <map>
#include <numeric>
#include <optional>
#include <queue>
#include <stdexcept>
#include <string>
#include <string_view>
#include <unordered_map>
#include <utility>
#include <vector>

#include "todo.hpp"

namespace ex {

// Given: a simple trade (qty > 0 = buy, qty < 0 = sell)
struct Trade {
    std::string symbol;
    double price;
    int qty;
};

// ---------------------------------------------------------------------------
// Exercise 1 ⭐ – Sorting & removing duplicates   <algorithm>: sort, unique
// The "erase-remove/unique" idiom: v.erase(std::unique(...), v.end())
// ---------------------------------------------------------------------------
inline std::vector<int> unique_sorted(std::vector<int> v) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 2 ⭐⭐ – Counting words   std::map
// A word = a maximal run of ASCII letters/digits (std::isalnum),
// in lower case (std::tolower). Careful: <cctype> functions need an
// unsigned char as their argument!
// ---------------------------------------------------------------------------
inline std::map<std::string, int> word_count(std::string_view text) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 3 ⭐⭐ – Top-k words   std::partial_sort with a custom comparison
// Order: count descending, ties broken alphabetically.
// ---------------------------------------------------------------------------
inline std::vector<std::pair<std::string, int>> top_k_words(std::string_view text, std::size_t k) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 4 ⭐ – Moving average in O(n)
// window == 0 -> std::invalid_argument; window > size -> empty vector.
// ---------------------------------------------------------------------------
inline std::vector<double> moving_average(const std::vector<double>& v, std::size_t window) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 5 ⭐⭐ – k-th largest element in O(n) on average   std::nth_element
// k is 1-based (k = 1 -> maximum). k == 0 or k > size -> std::out_of_range
// ---------------------------------------------------------------------------
inline int kth_largest(std::vector<int> v, std::size_t k) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 6 ⭐ – Merging two sorted vectors   std::merge
// (This is exactly what happens when merging market data feeds by time.)
// ---------------------------------------------------------------------------
inline std::vector<int> merge_sorted(const std::vector<int>& a, const std::vector<int>& b) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 7 ⭐ – VWAP over |qty|   std::accumulate / std::transform_reduce
// Total quantity 0 -> std::invalid_argument
// ---------------------------------------------------------------------------
inline double vwap(const std::vector<Trade>& trades) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 8 ⭐ – Filtering   std::copy_if + lambda
// ---------------------------------------------------------------------------
inline std::vector<Trade> filter_by_symbol(const std::vector<Trade>& trades,
                                           std::string_view symbol) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 9 ⭐ – First index with value > threshold   std::find_if, std::optional
// ---------------------------------------------------------------------------
inline std::optional<std::size_t> first_above(const std::vector<double>& v, double threshold) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 10 ⭐⭐ – Two sum in O(n)   std::unordered_map
// Indices (i, j) with i < j and v[i] + v[j] == target; the pair with the
// smallest j (if there are several: the smallest i for it). None -> std::nullopt.
// ---------------------------------------------------------------------------
inline std::optional<std::pair<std::size_t, std::size_t>> two_sum(const std::vector<int>& v,
                                                                  int target) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 11 ⭐ – Net positions per symbol (sum of qty), remove zeros
// ---------------------------------------------------------------------------
inline std::map<std::string, int> net_positions(const std::vector<Trade>& trades) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 12 ⭐⭐⭐ – Running median with two heaps   std::priority_queue
// add() in O(log n), median() in O(1). Empty -> std::runtime_error.
// For an even count: the mean of the two middle values.
// ---------------------------------------------------------------------------
class RunningMedian {
public:
    void add(double x) {
        todo();
    }

    double median() const {
        todo();
    }

    std::size_t size() const {
        todo();
    }

private:
    // TODO: two heaps as members (a max-heap for the lower half, a min-heap for the upper half)
};

// ---------------------------------------------------------------------------
// Exercise 13 ⭐⭐⭐ – Sliding window maximum in O(n)   std::deque
// "Monotonic queue": store indices whose values are in descending order.
// k == 0 -> std::invalid_argument; k > size -> empty.
// ---------------------------------------------------------------------------
inline std::vector<int> sliding_window_max(const std::vector<int>& v, std::size_t k) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 14 ⭐ – Joining strings: join({"a","b","c"}, ", ") == "a, b, c"
// ---------------------------------------------------------------------------
inline std::string join(const std::vector<std::string>& parts, std::string_view sep) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 15 ⭐⭐ – Grouping anagrams
// Every group sorted ascending; the groups sorted by their first word.
// ---------------------------------------------------------------------------
inline std::vector<std::vector<std::string>> group_anagrams(const std::vector<std::string>& words) {
    todo();
}

}  // namespace ex
