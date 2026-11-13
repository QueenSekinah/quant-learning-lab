#pragma once
// ============================================================================
// Module 04 – OOP & templates
//
// To test:  cmake --build --preset debug && build/debug/test_oop_templates.exe
//
// Dynamic polymorphism (virtual) vs. static polymorphism (templates,
// CRTP, concepts) – you need to know both tools, and what they cost
// at runtime.
// ============================================================================

#include <algorithm>
#include <array>
#include <cmath>
#include <compare>
#include <concepts>
#include <cstddef>
#include <cstdint>
#include <iterator>
#include <memory>
#include <numbers>
#include <optional>
#include <ostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <vector>

#include "todo.hpp"

namespace ex {

// ===========================================================================
// Exercise 1 ⭐⭐ – Inheritance & virtual functions
//
// Instrument is given. Implement:
//  * Stock(name, quantity):              value(spot) = quantity * spot
//  * CallOption(name, strike, quantity): value(spot) = quantity * max(spot - K, 0)
//  * PutOption(name, strike, quantity):  value(spot) = quantity * max(K - spot, 0)
//  * Portfolio: add(unique_ptr<Instrument>), value(spot) = sum, size(), names()
//    add(nullptr) -> std::invalid_argument
//  (Payoff at expiry – no Black-Scholes; that comes in finance/02.)
// ===========================================================================
class Instrument {
public:
    virtual ~Instrument() = default;
    virtual std::string name() const = 0;
    virtual double value(double spot) const = 0;
};

class Stock : public Instrument {
public:
    Stock(std::string name, double quantity) {
        todo();
    }
    std::string name() const override {
        todo();
    }
    double value(double spot) const override {
        todo();
    }

private:
    // TODO: members
};

class CallOption : public Instrument {
public:
    CallOption(std::string name, double strike, double quantity) {
        todo();
    }
    std::string name() const override {
        todo();
    }
    double value(double spot) const override {
        todo();
    }

private:
    // TODO: members
};

class PutOption : public Instrument {
public:
    PutOption(std::string name, double strike, double quantity) {
        todo();
    }
    std::string name() const override {
        todo();
    }
    double value(double spot) const override {
        todo();
    }

private:
    // TODO: members
};

class Portfolio {
public:
    void add(std::unique_ptr<Instrument> instrument) {
        todo();
    }
    double value(double spot) const {
        todo();
    }
    std::size_t size() const {
        todo();
    }
    std::vector<std::string> names() const {
        todo();
    }

private:
    // TODO: members (hint: std::vector<std::unique_ptr<Instrument>>)
};

// ===========================================================================
// Exercise 2 ⭐⭐ – Class template: a fixed-size ring buffer
//
//  * push(x): appends; if the buffer is full, the OLDEST element is overwritten
//  * pop(): removes and returns the oldest element (std::nullopt if empty)
//  * operator[](i): i = 0 is the oldest; i >= size() -> std::out_of_range
//  * size(), empty(), full(), capacity() (== N)
//  No heap allocation: the storage is a std::array<T, N>.
// ===========================================================================
template <class T, std::size_t N>
class RingBuffer {
    static_assert(N > 0, "N must be > 0");

public:
    void push(const T& value) {
        todo();
    }
    std::optional<T> pop() {
        todo();
    }
    const T& operator[](std::size_t i) const {
        todo();
    }
    std::size_t size() const {
        todo();
    }
    bool empty() const {
        todo();
    }
    bool full() const {
        todo();
    }
    static constexpr std::size_t capacity() { return N; }

private:
    // TODO: members (std::array<T, N> + indices)
};

// ===========================================================================
// Exercise 3 ⭐⭐ – Concepts + numerically stable online statistics (Welford)
//
// For every value x: count += 1; delta = x - mean; mean += delta / count;
//                    m2 += delta * (x - mean)
// variance() = m2 / (count - 1)  (sample; count < 2 -> std::logic_error)
// mean(), min(), max() with count == 0 -> std::logic_error
// ===========================================================================
template <std::floating_point T>
class OnlineStats {
public:
    void add(T x) {
        todo();
    }
    std::size_t count() const {
        todo();
    }
    T mean() const {
        todo();
    }
    T variance() const {
        todo();
    }
    T min() const {
        todo();
    }
    T max() const {
        todo();
    }

private:
    // TODO: members
};

// ===========================================================================
// Exercise 4 ⭐⭐ – Static polymorphism with CRTP
//
// Shape<Derived> is given and calls Derived::area_impl() WITHOUT virtual.
// Implement Circle(radius) and Rectangle(w, h) as well as total_area() for
// a vector of shapes of the same kind.
// ===========================================================================
template <class Derived>
class Shape {
public:
    double area() const { return static_cast<const Derived&>(*this).area_impl(); }
};

class Circle : public Shape<Circle> {
public:
    explicit Circle(double radius) {
        todo();
    }
    double area_impl() const {
        todo();
    }

private:
    // TODO: members
};

class Rectangle : public Shape<Rectangle> {
public:
    Rectangle(double width, double height) {
        todo();
    }
    double area_impl() const {
        todo();
    }

private:
    // TODO: members
};

template <class S>
double total_area(const std::vector<S>& shapes) {
    todo();
}

// ===========================================================================
// Exercise 5 ⭐⭐ – Using a custom concept
//
// The concept Priced is given. total_notional sums price() * quantity().
// ===========================================================================
template <class T>
concept Priced = requires(const T& t) {
    { t.price() } -> std::convertible_to<double>;
    { t.quantity() } -> std::convertible_to<long long>;
};

template <Priced T>
double total_notional(const std::vector<T>& items) {
    todo();
}

// ===========================================================================
// Exercise 6 ⭐⭐ – Variadic templates & fold expressions
//
//  * sum_all(1, 2.5, 3)  == 6.5   (sum_all() == 0); the return type is the
//    common type of int and all arguments (std::common_type_t)
//  * concat("a", 1, 'b', 2.5) == "a1b2.5"   (via std::ostringstream)
//  * all_equal(3, 3, 3) == true; all_equal(1) == true
// ===========================================================================
template <class... Ts>
std::common_type_t<int, Ts...> sum_all(Ts... xs) {
    todo();
}

template <class... Ts>
std::string concat(const Ts&... xs) {
    todo();
}

template <class T, class... Ts>
bool all_equal(const T& first, const Ts&... rest) {
    todo();
}

// ===========================================================================
// Exercise 7 ⭐⭐⭐ – Operator overloading: a fixed-point price (4 decimal places)
//
// Exchanges compute with integer "ticks", never with double. 1.2345 -> 12345 ticks.
//  * from_double(x): round to the nearest tick count (half away from 0: std::llround)
//  * from_ticks(t), ticks(), to_double()
//  * +, - (two prices), * (price * integer quantity), comparisons via <=>
//  * to_string(): exactly 4 decimal places, e.g. "123.4500", "-0.5000"
//  * operator<< prints to_string()
// ===========================================================================
class FixedPrice {
public:
    static constexpr std::int64_t kScale = 10'000;

    FixedPrice() = default;

    static FixedPrice from_ticks(std::int64_t ticks) {
        todo();
    }
    static FixedPrice from_double(double value) {
        todo();
    }
    std::int64_t ticks() const {
        todo();
    }
    double to_double() const {
        todo();
    }
    std::string to_string() const {
        todo();
    }

    friend FixedPrice operator+(FixedPrice a, FixedPrice b) {
        todo();
    }
    friend FixedPrice operator-(FixedPrice a, FixedPrice b) {
        todo();
    }
    friend FixedPrice operator*(FixedPrice a, std::int64_t qty) {
        todo();
    }
    friend std::strong_ordering operator<=>(FixedPrice a, FixedPrice b) {
        todo();
    }
    friend bool operator==(FixedPrice a, FixedPrice b) {
        todo();
    }
    friend std::ostream& operator<<(std::ostream& os, FixedPrice p) {
        todo();
    }

private:
    std::int64_t ticks_ = 0;
};

// ===========================================================================
// Exercise 8 ⭐ – Type traits & if constexpr
//
// type_category<T>() returns "integral", "floating_point", "pointer" or "other".
// (bool counts as integral – std::is_integral sees it the same way.)
// ===========================================================================
template <class T>
std::string type_category() {
    todo();
}

// ===========================================================================
// Exercise 9 ⭐⭐ – Generic over iterators
//
// max_value(first, last): the largest value in the range; empty range ->
// std::invalid_argument. Must work with vector, array, list and raw pointers.
// Return type: typename std::iterator_traits<It>::value_type
// ===========================================================================
template <class It>
typename std::iterator_traits<It>::value_type max_value(It first, It last) {
    todo();
}

}  // namespace ex
