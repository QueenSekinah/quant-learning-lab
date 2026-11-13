#pragma once
// ============================================================================
// Module 01 – C++ Basics: exercises
//
// Replace every todo() call with your solution. To test:
//   cmake --build --preset debug && build/debug/test_basics.exe
//   build/debug/test_basics.exe gcd      (only tests with "gcd" in their name)
//
// Rules: no ready-made algorithms from <numeric>/<bit>/<algorithm> for the
// core idea (so no std::gcd, std::popcount, std::sqrt in newton_sqrt ...).
// The goal is to really understand the language and its traps (overflow,
// undefined behavior, integer division, references).
// ============================================================================

#include <array>
#include <cmath>
#include <cstdint>
#include <limits>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

#include "todo.hpp"

namespace ex {

// ---------------------------------------------------------------------------
// Exercise 1 ⭐⭐ – Digit sum
// Sum of the decimal digits of |n|.  sum_digits(-123) == 6.
// TRAP: -n is undefined behavior (overflow) for n == LLONG_MIN! Compute
// with an unsigned type instead.
// ---------------------------------------------------------------------------
inline int sum_digits(long long n) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 2 ⭐ – Primality test by trial division up to sqrt(n)
// ---------------------------------------------------------------------------
inline bool is_prime(long long n) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 3 ⭐ – GCD (Euclidean algorithm) and LCM
// Result always >= 0; gcd(0, 0) == 0; lcm(0, x) == 0.
// Hint for lcm: a / gcd(a, b) * b   (why not a * b / gcd?)
// ---------------------------------------------------------------------------
inline long long gcd(long long a, long long b) {
    todo();
}

inline long long lcm(long long a, long long b) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 4 ⭐ – Mean and sample standard deviation (n - 1)
// Empty vector (mean) or < 2 values (stddev) -> std::invalid_argument
// ---------------------------------------------------------------------------
inline double mean(const std::vector<double>& values) {
    todo();
}

inline double sample_stddev(const std::vector<double>& values) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 5 ⭐ – Simple returns r_t = p_t / p_{t-1} - 1
// Fewer than two prices -> empty vector.
// ---------------------------------------------------------------------------
inline std::vector<double> simple_returns(const std::vector<double>& prices) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 6 ⭐⭐ – Counting bits (without std::popcount / __builtin_popcount)
// Hint: x & (x - 1) clears the lowest set bit (Kernighan).
// ---------------------------------------------------------------------------
inline int popcount(std::uint64_t x) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 7 ⭐ – Power-of-two test in O(1) (0 is not a power of two)
// ---------------------------------------------------------------------------
inline bool is_power_of_two(std::uint64_t x) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 8 ⭐⭐ – Reversing words
// "  hello   big world " -> "world big hello"  (exactly one space between
// words, no spaces at the edges)
// ---------------------------------------------------------------------------
inline std::string reverse_words(std::string_view s) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 9 ⭐ – References: swapping values (without std::swap)
// ---------------------------------------------------------------------------
inline void swap_values(int& a, int& b) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 10 ⭐ – Doubling time: the smallest n with (1 + rate)^n >= 2
// rate <= 0 -> std::invalid_argument.  Compare with the "rule of 72".
// ---------------------------------------------------------------------------
inline int years_to_double(double rate) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 11 ⭐ – Digit histogram: the count of every digit 0-9 in the string
// Ignore all other characters. Hint: c - '0'.
// ---------------------------------------------------------------------------
inline std::array<int, 10> digit_histogram(std::string_view s) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 12 ⭐⭐ – Newton's method for the square root
// x_{k+1} = (x_k + a / x_k) / 2, stop when |x_{k+1} - x_k| <= tol * x_{k+1}
// a < 0 -> std::invalid_argument; sqrt(0) == 0. No std::sqrt!
// ---------------------------------------------------------------------------
inline double newton_sqrt(double a, double tol = 1e-14) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 13 ⭐⭐ – Iterative Fibonacci with overflow protection
// fib(0)=0, fib(1)=1. n < 0 -> std::invalid_argument.
// fib(93) just fits into uint64_t; from n = 94 on -> std::overflow_error.
// ---------------------------------------------------------------------------
inline std::uint64_t fibonacci(int n) {
    todo();
}

// ---------------------------------------------------------------------------
// Exercise 14 ⭐ – Binary representation without leading zeros ("0" for 0)
// to_binary(10) == "1010"
// ---------------------------------------------------------------------------
inline std::string to_binary(std::uint32_t x) {
    todo();
}

}  // namespace ex
