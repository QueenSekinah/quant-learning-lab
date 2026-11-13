// Tests for module 04 – OOP & templates. Do not modify – implement ex_oop_templates.hpp.
#include <list>
#include <random>
#include <sstream>

#include "check.hpp"
#include "ex_oop_templates.hpp"

using namespace ex;

// --- Exercise 1 ---------------------------------------------------------------
TEST_CASE("instruments_polymorphism") {
    const Stock stock("AAPL", 10);
    const CallOption call("AAPL C110", 110.0, 2);
    const PutOption put("AAPL P90", 90.0, 3);
    CHECK_EQ(stock.value(120.0), 1200.0);
    CHECK_EQ(call.value(120.0), 20.0);
    CHECK_EQ(call.value(100.0), 0.0);
    CHECK_EQ(put.value(80.0), 30.0);
    CHECK_EQ(put.value(95.0), 0.0);
    const Instrument& base = call;  // call through a base-class reference
    CHECK_EQ(base.name(), std::string("AAPL C110"));
    CHECK(std::has_virtual_destructor_v<Instrument>);
}

TEST_CASE("portfolio_of_instruments") {
    Portfolio pf;
    pf.add(std::make_unique<Stock>("AAPL", 100));
    pf.add(std::make_unique<PutOption>("AAPL P95", 95.0, 100));  // hedge
    CHECK_EQ(pf.size(), std::size_t{2});
    CHECK_EQ(pf.value(100.0), 10'000.0);
    CHECK_EQ(pf.value(80.0), 8'000.0 + 1'500.0);  // the put absorbs the loss
    CHECK_EQ(pf.names(), (std::vector<std::string>{"AAPL", "AAPL P95"}));
    CHECK_THROWS_AS(pf.add(nullptr), std::invalid_argument);
}

// --- Exercise 2 ---------------------------------------------------------------
TEST_CASE("ring_buffer") {
    RingBuffer<int, 3> rb;
    CHECK(rb.empty());
    CHECK_EQ((RingBuffer<int, 3>::capacity()), std::size_t{3});  // parentheses because of the comma inside the macro
    rb.push(1);
    rb.push(2);
    CHECK_EQ(rb.size(), std::size_t{2});
    CHECK_EQ(rb[0], 1);
    rb.push(3);
    CHECK(rb.full());
    rb.push(4);  // overwrites 1
    CHECK_EQ(rb.size(), std::size_t{3});
    CHECK_EQ(rb[0], 2);
    CHECK_EQ(rb[2], 4);
    CHECK_THROWS_AS(rb[3], std::out_of_range);
    CHECK_EQ(rb.pop(), std::optional<int>{2});
    CHECK_EQ(rb.pop(), std::optional<int>{3});
    rb.push(5);
    CHECK_EQ(rb[0], 4);
    CHECK_EQ(rb[1], 5);
    CHECK_EQ(rb.pop(), std::optional<int>{4});
    CHECK_EQ(rb.pop(), std::optional<int>{5});
    CHECK_EQ(rb.pop(), std::optional<int>{});
    CHECK(rb.empty());
}

TEST_CASE("ring_buffer_wraparound_many") {
    RingBuffer<int, 4> rb;
    for (int i = 0; i < 1000; ++i) rb.push(i);
    CHECK_EQ(rb[0], 996);
    CHECK_EQ(rb[3], 999);
}

// --- Exercise 3 ---------------------------------------------------------------
TEST_CASE("online_stats_basic") {
    OnlineStats<double> s;
    CHECK_THROWS_AS(s.mean(), std::logic_error);
    for (double x : {2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0}) s.add(x);
    CHECK_EQ(s.count(), std::size_t{8});
    CHECK_NEAR(s.mean(), 5.0, 1e-12);
    CHECK_NEAR(s.variance(), 32.0 / 7.0, 1e-12);
    CHECK_EQ(s.min(), 2.0);
    CHECK_EQ(s.max(), 9.0);
}

TEST_CASE("online_stats_numerically_stable") {
    // The naive formula E[x^2] - E[x]^2 fails completely here (catastrophic cancellation).
    OnlineStats<double> s;
    std::mt19937_64 gen(1);
    std::normal_distribution<double> dist(0.0, 1.0);
    for (int i = 0; i < 100'000; ++i) s.add(1e9 + dist(gen));
    CHECK_NEAR(s.variance(), 1.0, 0.02);
    OnlineStats<double> one;
    one.add(3.0);
    CHECK_THROWS_AS(one.variance(), std::logic_error);
}

// --- Exercise 4 ---------------------------------------------------------------
TEST_CASE("crtp_shapes") {
    CHECK_NEAR(Circle(1.0).area(), 3.141592653589793, 1e-12);
    CHECK_NEAR(Rectangle(2.0, 3.5).area(), 7.0, 1e-12);
    const std::vector<Rectangle> rects{Rectangle(1, 1), Rectangle(2, 2)};
    CHECK_NEAR(total_area(rects), 5.0, 1e-12);
    CHECK(!std::is_polymorphic_v<Circle>);  // no vtable!
}

// --- Exercise 5 ---------------------------------------------------------------
namespace {
struct Position {
    double px;
    int qty;
    double price() const { return px; }
    int quantity() const { return qty; }
};
struct NotPriced {
    int x;
};
}  // namespace

TEST_CASE("concepts_total_notional") {
    static_assert(Priced<Position>);
    static_assert(!Priced<NotPriced>);
    const std::vector<Position> book{{10.0, 5}, {20.0, -2}};
    CHECK_NEAR(total_notional(book), 10.0, 1e-12);
}

// --- Exercise 6 ---------------------------------------------------------------
TEST_CASE("variadic_templates") {
    CHECK_NEAR(sum_all(1, 2.5, 3), 6.5, 1e-12);
    CHECK_EQ(sum_all(), 0);
    CHECK_EQ(sum_all(1, 2, 3), 6);
    CHECK_EQ(concat("a", 1, 'b', 2.5), std::string("a1b2.5"));
    CHECK_EQ(concat(), std::string(""));
    CHECK(all_equal(3, 3, 3));
    CHECK(all_equal(1));
    CHECK(!all_equal(1, 1, 2));
}

// --- Exercise 7 ---------------------------------------------------------------
TEST_CASE("fixed_price") {
    const auto a = FixedPrice::from_double(101.25);
    const auto b = FixedPrice::from_double(0.0001);
    CHECK_EQ(a.ticks(), std::int64_t{1'012'500});
    CHECK_EQ(b.ticks(), std::int64_t{1});
    CHECK_EQ((a + b).to_string(), std::string("101.2501"));
    CHECK_EQ((b - a).to_string(), std::string("-101.2499"));
    CHECK_EQ((a * 3).to_string(), std::string("303.7500"));
    CHECK_EQ(FixedPrice::from_double(-0.5).to_string(), std::string("-0.5000"));
    CHECK_EQ(FixedPrice::from_ticks(7).to_string(), std::string("0.0007"));
    CHECK(b < a);
    CHECK(a == FixedPrice::from_ticks(1'012'500));
    CHECK_NEAR(a.to_double(), 101.25, 1e-12);
    std::ostringstream os;
    os << a;
    CHECK_EQ(os.str(), std::string("101.2500"));
}

TEST_CASE("fixed_price_exact_sum") {
    // Adding 0.1 ten times does not give exactly 1.0 with double – with ticks it does.
    double d = 0.0;
    FixedPrice p;
    const auto tenth = FixedPrice::from_double(0.1);
    for (int i = 0; i < 10; ++i) {
        d += 0.1;
        p = p + tenth;
    }
    CHECK(d != 1.0);
    CHECK(p == FixedPrice::from_double(1.0));
    CHECK_EQ(FixedPrice::from_double(2.00005).ticks(), std::int64_t{20001});  // rounding
}

// --- Exercise 8 ---------------------------------------------------------------
TEST_CASE("type_category") {
    CHECK_EQ(type_category<int>(), std::string("integral"));
    CHECK_EQ(type_category<bool>(), std::string("integral"));
    CHECK_EQ(type_category<double>(), std::string("floating_point"));
    CHECK_EQ(type_category<const char*>(), std::string("pointer"));
    CHECK_EQ(type_category<std::string>(), std::string("other"));
}

// --- Exercise 9 ---------------------------------------------------------------
TEST_CASE("max_value_generic") {
    const std::vector<int> v{3, 9, 2};
    const std::list<double> l{1.5, -2.0, 7.25};
    const int raw[] = {4, 8, 15, 16, 23, 42};
    CHECK_EQ(max_value(v.begin(), v.end()), 9);
    CHECK_EQ(max_value(l.begin(), l.end()), 7.25);
    CHECK_EQ(max_value(std::begin(raw), std::end(raw)), 42);
    CHECK_THROWS_AS(max_value(v.begin(), v.begin()), std::invalid_argument);
}

CHECK_MAIN("04_oop_templates")
