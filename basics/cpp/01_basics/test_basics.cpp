// Tests for module 01 – C++ Basics. Do not modify – implement ex_basics.hpp.
#include <climits>

#include "check.hpp"
#include "ex_basics.hpp"

using namespace ex;

TEST_CASE("sum_digits") {
    CHECK_EQ(sum_digits(0), 0);
    CHECK_EQ(sum_digits(123), 6);
    CHECK_EQ(sum_digits(-9081), 18);
    CHECK_EQ(sum_digits(LLONG_MAX), 88);
    CHECK_EQ(sum_digits(LLONG_MIN), 89);  // careful: overflow trap!
}

TEST_CASE("is_prime") {
    CHECK(!is_prime(-7));
    CHECK(!is_prime(0));
    CHECK(!is_prime(1));
    CHECK(is_prime(2));
    CHECK(is_prime(3));
    CHECK(!is_prime(4));
    CHECK(is_prime(97));
    CHECK(!is_prime(91));  // 7 * 13
    CHECK(is_prime(1'000'000'007));
    CHECK(!is_prime(1'000'000'007LL * 3));
}

TEST_CASE("gcd_lcm") {
    CHECK_EQ(gcd(12, 18), 6LL);
    CHECK_EQ(gcd(-12, 18), 6LL);
    CHECK_EQ(gcd(17, 5), 1LL);
    CHECK_EQ(gcd(0, 5), 5LL);
    CHECK_EQ(gcd(0, 0), 0LL);
    CHECK_EQ(lcm(4, 6), 12LL);
    CHECK_EQ(lcm(-4, 6), 12LL);
    CHECK_EQ(lcm(0, 6), 0LL);
    // a * b would overflow here, a / gcd * b does not:
    CHECK_EQ(lcm(3'000'000'000LL, 2'000'000'000LL), 6'000'000'000LL);
}

TEST_CASE("mean_stddev") {
    CHECK_NEAR(mean({1.0, 2.0, 3.0, 4.0}), 2.5, 1e-12);
    CHECK_NEAR(sample_stddev({2, 4, 4, 4, 5, 5, 7, 9}), 2.138089935299395, 1e-12);
    CHECK_THROWS_AS(mean({}), std::invalid_argument);
    CHECK_THROWS_AS(sample_stddev({1.0}), std::invalid_argument);
}

TEST_CASE("simple_returns") {
    const auto r = simple_returns({100.0, 110.0, 99.0});
    CHECK_EQ(r.size(), std::size_t{2});
    CHECK_NEAR(r[0], 0.1, 1e-12);
    CHECK_NEAR(r[1], -0.1, 1e-12);
    CHECK(simple_returns({}).empty());
    CHECK(simple_returns({5.0}).empty());
}

TEST_CASE("popcount") {
    CHECK_EQ(popcount(0), 0);
    CHECK_EQ(popcount(1), 1);
    CHECK_EQ(popcount(0b1011'0110), 5);
    CHECK_EQ(popcount(~std::uint64_t{0}), 64);
}

TEST_CASE("is_power_of_two") {
    CHECK(!is_power_of_two(0));
    CHECK(is_power_of_two(1));
    CHECK(is_power_of_two(1024));
    CHECK(!is_power_of_two(1023));
    CHECK(is_power_of_two(std::uint64_t{1} << 63));
    CHECK(!is_power_of_two((std::uint64_t{1} << 63) + 1));
}

TEST_CASE("reverse_words") {
    CHECK_EQ(reverse_words("hello world"), std::string("world hello"));
    CHECK_EQ(reverse_words("  hello   big world "), std::string("world big hello"));
    CHECK_EQ(reverse_words(""), std::string(""));
    CHECK_EQ(reverse_words("   "), std::string(""));
    CHECK_EQ(reverse_words("single"), std::string("single"));
}

TEST_CASE("swap_values") {
    int a = 1, b = 2;
    swap_values(a, b);
    CHECK_EQ(a, 2);
    CHECK_EQ(b, 1);
    int c = 5;
    swap_values(c, c);
    CHECK_EQ(c, 5);
}

TEST_CASE("years_to_double") {
    CHECK_EQ(years_to_double(1.0), 1);
    CHECK_EQ(years_to_double(0.10), 8);
    CHECK_EQ(years_to_double(0.07), 11);
    CHECK_EQ(years_to_double(0.01), 70);
    CHECK_THROWS_AS(years_to_double(0.0), std::invalid_argument);
    CHECK_THROWS_AS(years_to_double(-0.05), std::invalid_argument);
}

TEST_CASE("digit_histogram") {
    const auto h = digit_histogram("Price: 100.25 USD, qty 7");
    const std::array<int, 10> expected{2, 1, 1, 0, 0, 1, 0, 1, 0, 0};
    CHECK_EQ(h, expected);
    CHECK_EQ(digit_histogram(""), (std::array<int, 10>{}));
}

TEST_CASE("newton_sqrt") {
    for (double a : {0.0, 1e-10, 0.25, 1.0, 2.0, 10.0, 12345.678, 1e20}) {
        const double expected = std::sqrt(a);
        CHECK(std::abs(newton_sqrt(a) - expected) <= 1e-12 * (expected > 1 ? expected : 1));
    }
    CHECK_THROWS_AS(newton_sqrt(-1.0), std::invalid_argument);
}

TEST_CASE("fibonacci") {
    CHECK_EQ(fibonacci(0), std::uint64_t{0});
    CHECK_EQ(fibonacci(1), std::uint64_t{1});
    CHECK_EQ(fibonacci(10), std::uint64_t{55});
    CHECK_EQ(fibonacci(50), std::uint64_t{12586269025ULL});
    CHECK_EQ(fibonacci(93), std::uint64_t{12200160415121876738ULL});
    CHECK_THROWS_AS(fibonacci(94), std::overflow_error);
    CHECK_THROWS_AS(fibonacci(-1), std::invalid_argument);
}

TEST_CASE("to_binary") {
    CHECK_EQ(to_binary(0), std::string("0"));
    CHECK_EQ(to_binary(1), std::string("1"));
    CHECK_EQ(to_binary(10), std::string("1010"));
    CHECK_EQ(to_binary(255), std::string("11111111"));
    CHECK_EQ(to_binary(UINT32_MAX), std::string(32, '1'));
}

CHECK_MAIN("01_basics")
