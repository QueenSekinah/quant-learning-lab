#pragma once
// ============================================================================
// Module 05 – Modern C++ (17/20): optional, variant, constexpr, ranges,
// span, string_view, lambdas, chrono, format
//
// To test:  cmake --build --preset debug && build/debug/test_modern.exe
// ============================================================================

#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <format>
#include <functional>
#include <map>
#include <optional>
#include <ranges>
#include <span>
#include <stdexcept>
#include <string>
#include <string_view>
#include <tuple>
#include <utility>
#include <variant>
#include <vector>

#include "todo.hpp"

namespace ex {

// ===========================================================================
// Exercise 1 ⭐ – std::optional instead of special values
// b == 0 -> std::nullopt, otherwise a / b
// ===========================================================================
inline std::optional<double> safe_divide(double a, double b) {
    todo();
}

// ===========================================================================
// Exercise 2 ⭐⭐⭐ – std::variant & std::visit: order messages
//
// Given: three message types (as in an exchange protocol), the variant
// type OrderMsg and the "overloaded" helper for std::visit.
//
// describe(msg):
//   NewOrder    -> "NEW id=1 side=B qty=100 px=1015000"
//   CancelOrder -> "CANCEL id=1"
//   ModifyOrder -> "MODIFY id=1 qty=50"
// apply_messages(msgs): the open quantity per order ID after all messages
//   NewOrder:    add the new ID; ID already exists -> std::invalid_argument
//   CancelOrder: remove the ID (ignore unknown IDs)
//   ModifyOrder: set the quantity if the ID exists; new_qty <= 0 -> remove
// ===========================================================================
struct NewOrder {
    std::uint64_t id;
    char side;  // 'B' or 'S'
    std::int64_t price;  // in ticks
    std::int32_t qty;
};
struct CancelOrder {
    std::uint64_t id;
};
struct ModifyOrder {
    std::uint64_t id;
    std::int32_t new_qty;
};
using OrderMsg = std::variant<NewOrder, CancelOrder, ModifyOrder>;

template <class... Fs>
struct overloaded : Fs... {
    using Fs::operator()...;
};

inline std::string describe(const OrderMsg& msg) {
    todo();
}

inline std::map<std::uint64_t, std::int32_t> apply_messages(const std::vector<OrderMsg>& msgs) {
    todo();
}

// ===========================================================================
// Exercise 3 ⭐ – Structured bindings
//  * best_performer: the entry with the highest return (on ties, the first
//    in map order); empty map -> std::invalid_argument
//  * min_max_mean: (min, max, mean) as a tuple; empty -> std::invalid_argument
// ===========================================================================
inline std::pair<std::string, double> best_performer(const std::map<std::string, double>& returns) {
    todo();
}

inline std::tuple<double, double, double> min_max_mean(const std::vector<double>& v) {
    todo();
}

// ===========================================================================
// Exercise 4 ⭐⭐ – constexpr: computations at compile time
//
// The stubs are NOT constexpr (yet) – a todo() could not be evaluated at
// compile time. Part of the exercise: make both functions constexpr and
// prove it to yourself in playground/main.cpp with static_assert(factorial(5) == 120).
//  * factorial(n): 0 <= n <= 20, otherwise std::out_of_range
//  * pow10_table(): {1, 10, 100, ..., 10^19}
// ===========================================================================
inline std::uint64_t factorial(int n) {  // TODO: make constexpr
    todo();
}

inline std::array<std::uint64_t, 20> pow10_table() {  // TODO: make constexpr
    todo();
}

// ===========================================================================
// Exercise 5 ⭐⭐ – Ranges & views
//  * even_squares({1,2,3,4}) == {4, 16}   (views::filter | views::transform)
//  * top_symbols(v, n): the names of the n entries with the highest value, descending
//    (std::ranges::sort with a projection, views::take, views::transform)
// ===========================================================================
inline std::vector<int> even_squares(const std::vector<int>& v) {
    todo();
}

inline std::vector<std::string> top_symbols(std::vector<std::pair<std::string, double>> v,
                                            std::size_t n) {
    todo();
}

// ===========================================================================
// Exercise 6 ⭐ – std::span: one function for arrays, vectors, subranges
// Different lengths -> std::invalid_argument
// ===========================================================================
inline double dot(std::span<const double> a, std::span<const double> b) {
    todo();
}

// ===========================================================================
// Exercise 7 ⭐⭐ – A string_view tokenizer (without copies!)
// split("a,,b", ',') == {"a", "", "b"};  split("", ',') == {""}
// The views point into the original string – so it must outlive them.
// ===========================================================================
inline std::vector<std::string_view> split(std::string_view s, char delim) {
    todo();
}

// ===========================================================================
// Exercise 8 ⭐⭐ – Stateful lambdas & function composition
//  * make_counter(5): every call returns 5, 6, 7, ... (a mutable lambda)
//  * compose(f, g): x -> f(g(x))
// ===========================================================================
inline std::function<int()> make_counter(int start) {
    todo();
}

inline std::function<double(double)> compose(std::function<double(double)> f,
                                             std::function<double(double)> g) {
    todo();
}

// ===========================================================================
// Exercise 9 ⭐⭐ – std::chrono calendars
//  * weekdays_between(from, to): the number of Mon–Fri in the half-open interval [from, to)
//    to < from -> std::invalid_argument
//  * third_friday(y, m): the expiry date of monthly options (3rd Friday)
//    Hint: std::chrono::year_month_weekday{y / m / std::chrono::Friday[3]}
// ===========================================================================
inline int weekdays_between(std::chrono::sys_days from, std::chrono::sys_days to) {
    todo();
}

inline std::chrono::year_month_day third_friday(std::chrono::year y, std::chrono::month m) {
    todo();
}

// ===========================================================================
// Exercise 10 ⭐ – std::format
// format_trade("AAPL", 100, 185.257) == "AAPL     100 @ 185.26"
// Symbol left-aligned width 6, quantity right-aligned width 6, price with 2 decimals
// ===========================================================================
inline std::string format_trade(std::string_view symbol, int qty, double price) {
    todo();
}

}  // namespace ex
