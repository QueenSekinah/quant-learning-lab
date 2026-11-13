#pragma once
// ============================================================================
// Module 03 – Memory: RAII, rule of five, smart pointers, layout, allocators
//
// To test:  cmake --build --preset debug && build/debug/test_memory.exe
//
// IMPORTANT about the stubs:
//  * Destructors are empty ({}), because a destructor must never throw.
//  * Move operations are NOT noexcept in the stubs, because a todo() inside a
//    noexcept function would trigger std::terminate. Part of the exercise:
//    make them noexcept as soon as you have implemented them (this is tested).
//  * The classes have no member variables yet – you design them yourself.
// ============================================================================

#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <memory>
#include <new>
#include <stdexcept>
#include <string_view>
#include <utility>
#include <vector>

#include "todo.hpp"

namespace ex {

// ---------------------------------------------------------------------------
// Given: counting allocation. Buffer MUST use these functions instead of
// new[]/delete[] – this is how the tests detect memory leaks.
// ---------------------------------------------------------------------------
namespace detail {
inline long long& outstanding_allocations() {
    static long long count = 0;
    return count;
}
inline double* tracked_alloc(std::size_t n) {
    ++outstanding_allocations();
    return new double[n]();  // () = initialized with 0.0
}
inline void tracked_free(double* p) noexcept {
    if (p != nullptr) {
        --outstanding_allocations();
        delete[] p;
    }
}
}  // namespace detail

// ===========================================================================
// Exercise 1 ⭐⭐⭐ – RAII & the rule of five: your own dynamic buffer
//
//  * Buffer(n): n doubles, all 0.0 (n == 0 is allowed: then data() may be nullptr)
//  * Copy = DEEP copy (own memory), assignment safe for a = a
//  * Move = take over the resource; the source is empty afterwards (size 0, data nullptr)
//  * The move constructor, move assignment and swap should be noexcept
//  * at(i) checks bounds (std::out_of_range), operator[] does not
//  Hint: the copy-and-swap idiom for the copy assignment.
// ===========================================================================
class Buffer {
public:
    explicit Buffer(std::size_t n) {
        todo();
    }

    ~Buffer() {
        // TODO: free the memory (detail::tracked_free)
    }

    Buffer(const Buffer& other) {
        todo();
    }

    Buffer& operator=(const Buffer& other) {
        todo();
    }

    Buffer(Buffer&& other) {  // TODO: noexcept
        todo();
    }

    Buffer& operator=(Buffer&& other) {  // TODO: noexcept
        todo();
    }

    void swap(Buffer& other) {  // TODO: noexcept
        todo();
    }

    std::size_t size() const {
        todo();
    }

    double* data() {
        todo();
    }

    const double* data() const {
        todo();
    }

    double& operator[](std::size_t i) {
        todo();
    }

    double& at(std::size_t i) {
        todo();
    }

private:
    // TODO: member variables
};

// ===========================================================================
// Exercise 2 ⭐⭐ – Your own unique_ptr (exclusive ownership)
//
//  * Copying forbidden (= delete), moving allowed (noexcept)
//  * get(), release() (gives up ownership), reset(p) (deletes the old object)
//  * operator*, operator->, explicit operator bool
//  * make_unique_ptr<T>(args...) with perfect forwarding
// ===========================================================================
template <class T>
class UniquePtr {
public:
    UniquePtr() {
        todo();
    }

    explicit UniquePtr(T* p) {
        todo();
    }

    ~UniquePtr() {
        // TODO: delete the object
    }

    // TODO: forbid the copy constructor and copy assignment

    UniquePtr(UniquePtr&& other) {  // TODO: noexcept
        todo();
    }

    UniquePtr& operator=(UniquePtr&& other) {  // TODO: noexcept
        todo();
    }

    T* get() const {
        todo();
    }

    T* release() {
        todo();
    }

    void reset(T* p = nullptr) {
        todo();
    }

    T& operator*() const {
        todo();
    }

    T* operator->() const {
        todo();
    }

    explicit operator bool() const {
        todo();
    }

private:
    // TODO: member variables
};

template <class T, class... Args>
UniquePtr<T> make_unique_ptr(Args&&... args) {
    todo();
}

// ===========================================================================
// Exercise 3 ⭐⭐⭐ – Your own shared_ptr (shared ownership, reference counting)
//
//  * A copy increments the counter, the destructor decrements it; at 0 the object
//    AND the counter are deleted
//  * A move takes over without changing the counter (noexcept)
//  * use_count() (0 for an empty pointer), get(), *, ->, bool, reset()
//  (Thread safety of the counter is NOT required here – why would
//   std::shared_ptr need a std::atomic for it?)
// ===========================================================================
template <class T>
class SharedPtr {
public:
    SharedPtr() {
        todo();
    }

    explicit SharedPtr(T* p) {
        todo();
    }

    SharedPtr(const SharedPtr& other) {
        todo();
    }

    SharedPtr(SharedPtr&& other) {  // TODO: noexcept
        todo();
    }

    SharedPtr& operator=(const SharedPtr& other) {
        todo();
    }

    SharedPtr& operator=(SharedPtr&& other) {  // TODO: noexcept
        todo();
    }

    ~SharedPtr() {
        // TODO: decrement the counter; if needed, delete the object and the counter
    }

    void swap(SharedPtr& other) {  // TODO: noexcept
        todo();
    }

    long use_count() const {
        todo();
    }

    T* get() const {
        todo();
    }

    T& operator*() const {
        todo();
    }

    T* operator->() const {
        todo();
    }

    explicit operator bool() const {
        todo();
    }

    void reset() {
        todo();
    }

private:
    // TODO: member variables (pointer to the object + pointer to the counter)
};

// ===========================================================================
// Exercise 4 ⭐⭐ – A matrix with contiguous memory (row-major)
//
//  * Matrix(rows, cols, init = 0.0); element (r, c) lives at data()[r * cols + c]
//  * operator()(r, c) without bounds checks; transpose(); identity(n)
//  * operator* : dimensions don't match -> std::invalid_argument
//    Hint: the loop order i-k-j is more cache-friendly than i-j-k (why?)
// ===========================================================================
class Matrix {
public:
    Matrix(std::size_t rows, std::size_t cols, double init = 0.0) {
        todo();
    }

    static Matrix identity(std::size_t n) {
        todo();
    }

    std::size_t rows() const {
        todo();
    }

    std::size_t cols() const {
        todo();
    }

    double& operator()(std::size_t r, std::size_t c) {
        todo();
    }

    double operator()(std::size_t r, std::size_t c) const {
        todo();
    }

    const std::vector<double>& data() const {
        todo();
    }

    Matrix transpose() const {
        todo();
    }

private:
    // TODO: member variables (hint: std::vector<double> + dimensions)
};

inline Matrix operator*(const Matrix& a, const Matrix& b) {
    todo();
}

// ===========================================================================
// Exercise 5 ⭐⭐ – A linked list with unique_ptr ownership
//
// Node is given. Every node OWNS its successor.
//  * build_list({1,2,3}) -> 1 -> 2 -> 3   (iteratively, not recursively!)
//  * to_vector(head), list_length(head)    (head may be nullptr)
//  * reverse_list(head) -> the reversed list, without creating new nodes
// ===========================================================================
struct Node {
    int value = 0;
    std::unique_ptr<Node> next;
};

inline std::unique_ptr<Node> build_list(const std::vector<int>& values) {
    todo();
}

inline std::vector<int> to_vector(const Node* head) {
    todo();
}

inline std::size_t list_length(const Node* head) {
    todo();
}

inline std::unique_ptr<Node> reverse_list(std::unique_ptr<Node> head) {
    todo();
}

// ===========================================================================
// Exercise 6 ⭐⭐⭐ – Arena allocator (bump allocator)
//
// One large block is allocated once; allocate() just advances an offset.
// There is no freeing of individual objects – only reset() for everything.
// This is exactly how low-latency systems avoid malloc on the hot path.
//
//  * allocate(bytes, alignment): an aligned pointer, or nullptr if there is
//    not enough space. alignment not a power of two -> std::invalid_argument
//  * create<T>(args...): get memory + placement new (nullptr when full)
//  * used(): bytes consumed incl. padding; capacity(); reset()
// ===========================================================================
class Arena {
public:
    explicit Arena(std::size_t capacity) {
        todo();
    }

    void* allocate(std::size_t bytes, std::size_t alignment = alignof(std::max_align_t)) {
        todo();
    }

    template <class T, class... Args>
    T* create(Args&&... args) {
        todo();
    }

    void reset() {
        todo();
    }

    std::size_t used() const {
        todo();
    }

    std::size_t capacity() const {
        todo();
    }

private:
    // TODO: member variables (hint: std::unique_ptr<std::byte[]>)
};

// ===========================================================================
// Exercise 7 ⭐ – Non-owning views: counting occurrences (non-overlapping)
// count_occurrences("aaaa", "aa") == 2. Empty needle -> std::invalid_argument
// ===========================================================================
inline std::size_t count_occurrences(std::string_view haystack, std::string_view needle) {
    todo();
}

}  // namespace ex
