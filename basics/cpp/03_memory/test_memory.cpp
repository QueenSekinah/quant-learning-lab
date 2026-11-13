// Tests for module 03 – Memory. Do not modify – implement ex_memory.hpp.
#include <string>
#include <type_traits>

#include "check.hpp"
#include "ex_memory.hpp"

using namespace ex;

namespace {
// Counts live objects – this is how the tests detect leaks and double deletes.
struct Tracked {
    static inline int alive = 0;
    int value;
    explicit Tracked(int v) : value(v) { ++alive; }
    ~Tracked() { --alive; }
    Tracked(const Tracked&) = delete;
    Tracked& operator=(const Tracked&) = delete;
};

long long outstanding() { return detail::outstanding_allocations(); }
}  // namespace

// --- Exercise 1: Buffer --------------------------------------------------------
TEST_CASE("buffer_basic") {
    const long long before = outstanding();
    {
        Buffer b(5);
        CHECK_EQ(b.size(), std::size_t{5});
        CHECK_EQ(b[0], 0.0);
        b[4] = 3.5;
        CHECK_EQ(b.at(4), 3.5);
        CHECK_THROWS_AS(b.at(5), std::out_of_range);
        CHECK_EQ(outstanding(), before + 1);
    }
    CHECK_EQ(outstanding(), before);  // the destructor has freed the memory
}

TEST_CASE("buffer_deep_copy") {
    const long long before = outstanding();
    {
        Buffer a(3);
        a[0] = 1.0;
        Buffer b(a);  // copy
        b[0] = 99.0;
        CHECK_EQ(a[0], 1.0);  // deep copy: a unchanged
        CHECK(a.data() != b.data());
        Buffer c(1);
        c = a;  // copy assignment
        CHECK_EQ(c.size(), std::size_t{3});
        CHECK_EQ(c[0], 1.0);
        Buffer& self = c;
        c = self;  // self-assignment must not break anything
        CHECK_EQ(c[0], 1.0);
        CHECK_EQ(outstanding(), before + 3);
    }
    CHECK_EQ(outstanding(), before);
}

TEST_CASE("buffer_move") {
    const long long before = outstanding();
    {
        Buffer a(4);
        a[1] = 7.0;
        const double* raw = a.data();
        Buffer b(std::move(a));
        CHECK_EQ(b.data(), raw);  // resource taken over, not copied
        CHECK_EQ(b[1], 7.0);
        CHECK_EQ(a.size(), std::size_t{0});  // NOLINT: moved-from state checked on purpose
        CHECK(a.data() == nullptr);
        Buffer c(2);
        c = std::move(b);
        CHECK_EQ(c.data(), raw);
        CHECK_EQ(outstanding(), before + 1);  // c's old memory was freed
    }
    CHECK_EQ(outstanding(), before);
    CHECK(std::is_nothrow_move_constructible_v<Buffer>);
    CHECK(std::is_nothrow_move_assignable_v<Buffer>);
}

TEST_CASE("buffer_in_vector") {
    const long long before = outstanding();
    {
        std::vector<Buffer> v;
        for (int i = 0; i < 100; ++i) v.emplace_back(10);  // reallocation moves (noexcept!)
        CHECK_EQ(outstanding(), before + 100);
    }
    CHECK_EQ(outstanding(), before);
}

// --- Exercise 2: UniquePtr ------------------------------------------------------
TEST_CASE("unique_ptr_basic") {
    {
        UniquePtr<Tracked> p(new Tracked(42));
        CHECK(static_cast<bool>(p));
        CHECK_EQ(p->value, 42);
        CHECK_EQ((*p).value, 42);
        CHECK_EQ(Tracked::alive, 1);
        UniquePtr<Tracked> empty;
        CHECK(!empty);
        CHECK(empty.get() == nullptr);
    }
    CHECK_EQ(Tracked::alive, 0);
    CHECK(!std::is_copy_constructible_v<UniquePtr<int>>);
    CHECK(!std::is_copy_assignable_v<UniquePtr<int>>);
}

TEST_CASE("unique_ptr_move_reset_release") {
    {
        auto a = make_unique_ptr<Tracked>(1);
        UniquePtr<Tracked> b(std::move(a));
        CHECK(!a);  // NOLINT
        CHECK_EQ(b->value, 1);
        b.reset(new Tracked(2));
        CHECK_EQ(Tracked::alive, 1);  // old object deleted
        CHECK_EQ(b->value, 2);
        UniquePtr<Tracked> c;
        c = std::move(b);
        CHECK_EQ(c->value, 2);
        Tracked* raw = c.release();
        CHECK(!c);
        CHECK_EQ(Tracked::alive, 1);  // release does NOT delete
        delete raw;
        CHECK_EQ(Tracked::alive, 0);
    }
    CHECK_EQ(Tracked::alive, 0);
    CHECK(std::is_nothrow_move_constructible_v<UniquePtr<int>>);
}

// --- Exercise 3: SharedPtr -------------------------------------------------------
TEST_CASE("shared_ptr_ref_counting") {
    {
        SharedPtr<Tracked> a(new Tracked(5));
        CHECK_EQ(a.use_count(), 1L);
        {
            SharedPtr<Tracked> b(a);
            CHECK_EQ(a.use_count(), 2L);
            SharedPtr<Tracked> c;
            CHECK_EQ(c.use_count(), 0L);
            c = b;
            CHECK_EQ(a.use_count(), 3L);
            CHECK_EQ(c->value, 5);
        }
        CHECK_EQ(a.use_count(), 1L);
        CHECK_EQ(Tracked::alive, 1);
    }
    CHECK_EQ(Tracked::alive, 0);
}

TEST_CASE("shared_ptr_move_and_reset") {
    {
        SharedPtr<Tracked> a(new Tracked(1));
        SharedPtr<Tracked> b(std::move(a));
        CHECK(!a);  // NOLINT
        CHECK_EQ(b.use_count(), 1L);
        SharedPtr<Tracked> c(new Tracked(2));
        c = b;  // c's old object (2) must die
        CHECK_EQ(Tracked::alive, 1);
        CHECK_EQ(b.use_count(), 2L);
        c.reset();
        CHECK(!c);
        CHECK_EQ(b.use_count(), 1L);
        SharedPtr<Tracked>& self = b;
        b = self;  // self-assignment
        CHECK_EQ(b.use_count(), 1L);
        SharedPtr<Tracked> d;
        d = std::move(b);
        CHECK_EQ(d->value, 1);
    }
    CHECK_EQ(Tracked::alive, 0);
    CHECK(std::is_nothrow_move_constructible_v<SharedPtr<int>>);
}

// --- Exercise 4: Matrix ------------------------------------------------------------
TEST_CASE("matrix_layout_and_ops") {
    Matrix m(2, 3);
    m(0, 1) = 1.0;
    m(1, 2) = 5.0;
    CHECK_EQ(m.rows(), std::size_t{2});
    CHECK_EQ(m.cols(), std::size_t{3});
    CHECK_EQ(m.data()[1], 1.0);      // row-major: (0,1) -> index 1
    CHECK_EQ(m.data()[1 * 3 + 2], 5.0);
    const Matrix t = m.transpose();
    CHECK_EQ(t.rows(), std::size_t{3});
    CHECK_EQ(t(2, 1), 5.0);
    const Matrix filled(2, 2, 7.0);
    CHECK_EQ(filled(1, 1), 7.0);
}

TEST_CASE("matrix_multiply") {
    Matrix a(2, 3);
    Matrix b(3, 2);
    double x = 1.0;
    for (std::size_t r = 0; r < 2; ++r)
        for (std::size_t c = 0; c < 3; ++c) a(r, c) = x++;  // [[1,2,3],[4,5,6]]
    for (std::size_t r = 0; r < 3; ++r)
        for (std::size_t c = 0; c < 2; ++c) b(r, c) = x++;  // [[7,8],[9,10],[11,12]]
    const Matrix p = a * b;
    CHECK_EQ(p.rows(), std::size_t{2});
    CHECK_EQ(p.cols(), std::size_t{2});
    CHECK_EQ(p(0, 0), 58.0);
    CHECK_EQ(p(0, 1), 64.0);
    CHECK_EQ(p(1, 0), 139.0);
    CHECK_EQ(p(1, 1), 154.0);
    const Matrix i3 = Matrix::identity(3);
    const Matrix same = a * i3;
    CHECK_EQ(same.data(), a.data());
    CHECK_THROWS_AS(a * a, std::invalid_argument);
}

// --- Exercise 5: List ------------------------------------------------------------------
TEST_CASE("linked_list") {
    auto head = build_list({1, 2, 3, 4});
    CHECK_EQ(list_length(head.get()), std::size_t{4});
    CHECK_EQ(to_vector(head.get()), (std::vector<int>{1, 2, 3, 4}));
    const Node* second = head->next.get();
    head = reverse_list(std::move(head));
    CHECK_EQ(to_vector(head.get()), (std::vector<int>{4, 3, 2, 1}));
    CHECK(head->next->next.get() == second);  // the same nodes, just relinked
    CHECK(build_list({}) == nullptr);
    CHECK_EQ(list_length(nullptr), std::size_t{0});
    CHECK(reverse_list(nullptr) == nullptr);
}

TEST_CASE("linked_list_long") {
    std::vector<int> values(5000);
    for (int i = 0; i < 5000; ++i) values[static_cast<std::size_t>(i)] = i;
    auto head = reverse_list(build_list(values));
    CHECK_EQ(head->value, 4999);
    CHECK_EQ(list_length(head.get()), std::size_t{5000});
}

// --- Exercise 6: Arena ------------------------------------------------------------------
TEST_CASE("arena_alignment_and_capacity") {
    Arena arena(256);
    CHECK_EQ(arena.capacity(), std::size_t{256});
    void* a = arena.allocate(1, 1);
    void* b = arena.allocate(8, 8);
    void* c = arena.allocate(16, 64);
    CHECK(a != nullptr && b != nullptr && c != nullptr);
    CHECK(reinterpret_cast<std::uintptr_t>(b) % 8 == 0);
    CHECK(reinterpret_cast<std::uintptr_t>(c) % 64 == 0);
    CHECK(static_cast<char*>(b) >= static_cast<char*>(a) + 1);
    CHECK(arena.used() >= std::size_t{1 + 8 + 16});
    CHECK(arena.allocate(1000) == nullptr);  // too large
    CHECK_THROWS_AS(arena.allocate(8, 3), std::invalid_argument);
    arena.reset();
    CHECK_EQ(arena.used(), std::size_t{0});
}

TEST_CASE("arena_create") {
    struct Point {
        double x, y;
        Point(double px, double py) : x(px), y(py) {}
    };
    Arena arena(64);
    Point* p = arena.create<Point>(1.5, 2.5);
    CHECK(p != nullptr);
    CHECK_EQ(p->x, 1.5);
    CHECK_EQ(p->y, 2.5);
    CHECK(reinterpret_cast<std::uintptr_t>(p) % alignof(Point) == 0);
    int created = 1;
    while (arena.create<Point>(0.0, 0.0) != nullptr) ++created;
    CHECK(created >= 2 && created <= 4);
}

// --- Exercise 7 --------------------------------------------------------------------------
TEST_CASE("count_occurrences") {
    CHECK_EQ(count_occurrences("aaaa", "aa"), std::size_t{2});
    CHECK_EQ(count_occurrences("BUY SELL BUY BUY", "BUY"), std::size_t{3});
    CHECK_EQ(count_occurrences("abc", "x"), std::size_t{0});
    CHECK_EQ(count_occurrences("", "x"), std::size_t{0});
    CHECK_THROWS_AS(count_occurrences("abc", ""), std::invalid_argument);
}

CHECK_MAIN("03_memory")
