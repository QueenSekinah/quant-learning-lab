#pragma once
// check.hpp – a deliberately tiny test framework (~150 lines).
//
// Read the code! It shows you how "big" frameworks like GoogleTest or
// Catch2 work at their core: static registration via macros, exceptions
// to abort a test, and a runner in main().
// (In module 08_tooling you migrate the tests to GoogleTest.)
//
//   TEST_CASE("name") { CHECK(x > 0); CHECK_EQ(a, b); CHECK_NEAR(x, y, 1e-9); }
//   CHECK_THROWS_AS(expr, std::invalid_argument);
//   CHECK_MAIN("01_basics")   // exactly once per test file, at the end
//
// Usage:  test_basics            -> all tests
//         test_basics gcd        -> only tests whose name contains "gcd"

#include <cmath>
#include <cstddef>
#include <exception>
#include <iomanip>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <string_view>
#include <type_traits>
#include <utility>
#include <vector>

#include "todo.hpp"

namespace check {

struct TestCase {
    const char* name;
    void (*fn)();
};

inline std::vector<TestCase>& registry() {
    static std::vector<TestCase> tests;
    return tests;
}

struct Registrar {
    Registrar(const char* name, void (*fn)()) { registry().push_back({name, fn}); }
};

// Thrown by a failed CHECK; aborts the test case.
struct Failure {
    std::string message;
};

// --- Convert values to text for error messages ----------------------------
template <class T>
std::string to_string_any(const T& value);

template <class T>
struct is_optional : std::false_type {};
template <class T>
struct is_optional<std::optional<T>> : std::true_type {};

template <class T>
std::string to_string_any(const T& value) {
    std::ostringstream os;
    if constexpr (is_optional<T>::value) {
        if (value) {
            os << "optional(" << to_string_any(*value) << ")";
        } else {
            os << "nullopt";
        }
    } else if constexpr (requires(std::ostream& o, const T& v) { o << v; }) {
        os << std::setprecision(12) << value;
    } else if constexpr (requires(const T& v) {
                             v.first;
                             v.second;
                         }) {
        os << "(" << to_string_any(value.first) << ", " << to_string_any(value.second) << ")";
    } else if constexpr (requires(const T& v) {
                             v.begin();
                             v.end();
                         }) {
        os << "{";
        bool first = true;
        for (const auto& element : value) {
            if (!first) os << ", ";
            first = false;
            os << to_string_any(element);
        }
        os << "}";
    } else {
        os << "<not printable>";
    }
    return os.str();
}

[[noreturn]] inline void fail(const char* file, int line, const std::string& message) {
    std::ostringstream os;
    os << file << ":" << line << ": " << message;
    throw Failure{os.str()};
}

// --- Runner --------------------------------------------------------------------
inline int run_all(const char* suite, int argc, char** argv) {
    const std::string_view filter = argc > 1 ? argv[1] : "";
    int passed = 0, failed = 0, todo_count = 0;
    std::cout << "== " << suite << " ==\n";
    for (const auto& test : registry()) {
        if (!filter.empty() && std::string_view(test.name).find(filter) == std::string_view::npos) {
            continue;
        }
        try {
            test.fn();
            ++passed;
            std::cout << "  [ PASS ] " << test.name << "\n";
        } catch (const todo_detail::NotImplemented& e) {
            ++todo_count;
            std::cout << "  [ TODO ] " << test.name << "   <- " << e.where << "\n";
        } catch (const Failure& f) {
            ++failed;
            std::cout << "  [ FAIL ] " << test.name << "\n           " << f.message << "\n";
        } catch (const std::exception& e) {
            ++failed;
            std::cout << "  [ FAIL ] " << test.name << "\n           unexpected exception: "
                      << e.what() << "\n";
        } catch (...) {
            ++failed;
            std::cout << "  [ FAIL ] " << test.name << "\n           unknown exception\n";
        }
    }
    std::cout << "\n" << suite << ": " << passed << " passed, " << failed << " failed, "
              << todo_count << " todo\n";
    return (failed == 0 && todo_count == 0) ? 0 : 1;
}

}  // namespace check

// --- Macros --------------------------------------------------------------------
#define CHECK_CAT_IMPL(a, b) a##b
#define CHECK_CAT(a, b) CHECK_CAT_IMPL(a, b)

#define TEST_CASE(name)                                                                     \
    static void CHECK_CAT(check_test_fn_, __LINE__)();                                      \
    static const ::check::Registrar CHECK_CAT(check_test_reg_, __LINE__){                   \
        name, &CHECK_CAT(check_test_fn_, __LINE__)};                                        \
    static void CHECK_CAT(check_test_fn_, __LINE__)()

#define CHECK(cond)                                                                         \
    do {                                                                                    \
        if (!(cond)) ::check::fail(__FILE__, __LINE__, "CHECK(" #cond ") is false");      \
    } while (0)

#define CHECK_EQ(a, b)                                                                      \
    do {                                                                                    \
        const auto& check_lhs_ = (a);                                                       \
        const auto& check_rhs_ = (b);                                                       \
        if (!(check_lhs_ == check_rhs_)) {                                                  \
            ::check::fail(__FILE__, __LINE__,                                               \
                          std::string("CHECK_EQ(" #a ", " #b "): ") +                       \
                              ::check::to_string_any(check_lhs_) +                          \
                              " != " + ::check::to_string_any(check_rhs_));                 \
        }                                                                                   \
    } while (0)

#define CHECK_NEAR(a, b, eps)                                                               \
    do {                                                                                    \
        const double check_lhs_ = static_cast<double>(a);                                   \
        const double check_rhs_ = static_cast<double>(b);                                   \
        if (!(std::abs(check_lhs_ - check_rhs_) <= (eps))) {                                \
            ::check::fail(__FILE__, __LINE__,                                               \
                          std::string("CHECK_NEAR(" #a ", " #b "): ") +                     \
                              ::check::to_string_any(check_lhs_) + " vs. " +                \
                              ::check::to_string_any(check_rhs_));                          \
        }                                                                                   \
    } while (0)

#define CHECK_THROWS_AS(expr, ExceptionType)                                                \
    do {                                                                                    \
        bool check_caught_ = false;                                                         \
        try {                                                                               \
            (void)(expr);                                                                   \
        } catch (const ::todo_detail::NotImplemented&) {                                    \
            throw;                                                                          \
        } catch (const ExceptionType&) {                                                    \
            check_caught_ = true;                                                           \
        } catch (...) {                                                                     \
            ::check::fail(__FILE__, __LINE__,                                               \
                          "CHECK_THROWS_AS(" #expr ", " #ExceptionType                      \
                          "): wrong exception type");                                     \
        }                                                                                   \
        if (!check_caught_) {                                                               \
            ::check::fail(__FILE__, __LINE__,                                               \
                          "CHECK_THROWS_AS(" #expr ", " #ExceptionType                      \
                          "): no exception thrown");                                   \
        }                                                                                   \
    } while (0)

#define CHECK_MAIN(suite)                                                                   \
    int main(int argc, char** argv) { return ::check::run_all(suite, argc, argv); }
