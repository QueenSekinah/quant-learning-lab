// Tests for module 05 – Modern C++. Do not modify – implement ex_modern.hpp.
#include <cmath>

#include "check.hpp"
#include "ex_modern.hpp"

using namespace ex;
using namespace std::chrono;

TEST_CASE("safe_divide") {
    CHECK_EQ(safe_divide(10.0, 4.0), std::optional<double>(2.5));
    CHECK(!safe_divide(1.0, 0.0).has_value());
    CHECK_EQ(safe_divide(1.0, 0.0).value_or(-1.0), -1.0);
}

TEST_CASE("variant_describe") {
    CHECK_EQ(describe(NewOrder{1, 'B', 1'015'000, 100}),
             std::string("NEW id=1 side=B qty=100 px=1015000"));
    CHECK_EQ(describe(CancelOrder{7}), std::string("CANCEL id=7"));
    CHECK_EQ(describe(ModifyOrder{3, 50}), std::string("MODIFY id=3 qty=50"));
}

TEST_CASE("variant_apply_messages") {
    const std::vector<OrderMsg> msgs{
        NewOrder{1, 'B', 100, 10}, NewOrder{2, 'S', 101, 5}, ModifyOrder{1, 7},
        CancelOrder{2},           CancelOrder{99},          NewOrder{3, 'B', 99, 1},
        ModifyOrder{3, 0},        ModifyOrder{42, 5},
    };
    const std::map<std::uint64_t, std::int32_t> expected{{1, 7}};
    CHECK_EQ(apply_messages(msgs), expected);
    CHECK_THROWS_AS(apply_messages({NewOrder{1, 'B', 1, 1}, NewOrder{1, 'S', 1, 1}}),
                    std::invalid_argument);
}

TEST_CASE("structured_bindings") {
    const std::map<std::string, double> r{{"AAA", 0.05}, {"BBB", 0.12}, {"CCC", 0.12}};
    const auto [name, ret] = best_performer(r);
    CHECK_EQ(name, std::string("BBB"));
    CHECK_EQ(ret, 0.12);
    CHECK_THROWS_AS(best_performer({}), std::invalid_argument);
    const auto [lo, hi, avg] = min_max_mean({3.0, -1.0, 4.0});
    CHECK_EQ(lo, -1.0);
    CHECK_EQ(hi, 4.0);
    CHECK_NEAR(avg, 2.0, 1e-12);
    CHECK_THROWS_AS(min_max_mean({}), std::invalid_argument);
}

TEST_CASE("constexpr_functions") {
    CHECK_EQ(factorial(0), std::uint64_t{1});
    CHECK_EQ(factorial(5), std::uint64_t{120});
    CHECK_EQ(factorial(20), std::uint64_t{2'432'902'008'176'640'000ULL});
    CHECK_THROWS_AS(factorial(21), std::out_of_range);
    CHECK_THROWS_AS(factorial(-1), std::out_of_range);
    const auto t = pow10_table();
    CHECK_EQ(t[0], std::uint64_t{1});
    CHECK_EQ(t[3], std::uint64_t{1000});
    CHECK_EQ(t[19], std::uint64_t{10'000'000'000'000'000'000ULL});
}

TEST_CASE("ranges_views") {
    CHECK_EQ(even_squares({1, 2, 3, 4, 5, 6}), (std::vector<int>{4, 16, 36}));
    CHECK(even_squares({1, 3}).empty());
    const std::vector<std::pair<std::string, double>> data{
        {"AAA", 1.0}, {"BBB", 3.0}, {"CCC", 2.0}, {"DDD", 0.5}};
    CHECK_EQ(top_symbols(data, 2), (std::vector<std::string>{"BBB", "CCC"}));
    CHECK_EQ(top_symbols(data, 10).size(), std::size_t{4});
}

TEST_CASE("span_dot") {
    const std::vector<double> a{1, 2, 3};
    const double b[] = {4, 5, 6};
    CHECK_EQ(dot(a, b), 32.0);
    CHECK_EQ(dot(std::span(a).subspan(1), std::span(b).first(2)), 2 * 4 + 3 * 5.0);
    CHECK_THROWS_AS(dot(a, std::span(b).first(2)), std::invalid_argument);
}

TEST_CASE("string_view_split") {
    const std::string line = "2024-03-15,AAPL,,185.25";
    const auto parts = split(line, ',');
    CHECK_EQ(parts.size(), std::size_t{4});
    CHECK(parts[1] == "AAPL");
    CHECK(parts[2].empty());
    CHECK(parts[1].data() == line.data() + 11);  // no copy!
    CHECK_EQ(split("", ',').size(), std::size_t{1});
    CHECK_EQ(split(",", ',').size(), std::size_t{2});
}

TEST_CASE("lambdas") {
    auto counter = make_counter(5);
    CHECK_EQ(counter(), 5);
    CHECK_EQ(counter(), 6);
    auto other = make_counter(0);
    CHECK_EQ(other(), 0);
    CHECK_EQ(counter(), 7);  // independent state
    const auto f = compose([](double x) { return x * 2; }, [](double x) { return x + 1; });
    CHECK_EQ(f(3.0), 8.0);
    const auto g = compose([](double x) { return std::sqrt(x); }, [](double x) { return x * x; });
    CHECK_EQ(g(-4.0), 4.0);
}

TEST_CASE("chrono_calendar") {
    const sys_days mon_jan1 = 2024y / January / 1;
    CHECK_EQ(weekdays_between(mon_jan1, sys_days{2024y / January / 8}), 5);
    CHECK_EQ(weekdays_between(mon_jan1, mon_jan1), 0);
    CHECK_EQ(weekdays_between(mon_jan1, sys_days{2025y / January / 1}), 262);
    CHECK_THROWS_AS(weekdays_between(sys_days{2024y / 1 / 8}, mon_jan1), std::invalid_argument);
    CHECK(third_friday(2024y, March) == 2024y / March / 15);
    CHECK(third_friday(2025y, January) == 2025y / January / 17);
    CHECK(third_friday(2026y, May) == 2026y / May / 15);
}

TEST_CASE("std_format") {
    CHECK_EQ(format_trade("AAPL", 100, 185.257), std::string("AAPL     100 @ 185.26"));
    CHECK_EQ(format_trade("MSFT", -5, 0.5), std::string("MSFT      -5 @ 0.50"));
}

CHECK_MAIN("05_modern")
