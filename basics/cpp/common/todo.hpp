#pragma once
// todo() marks a function that is not implemented yet.
//
// Every stub in the exercise files calls todo(). This throws a
// todo_detail::NotImplemented exception, which the test framework (check.hpp)
// reports as "TODO" – instead of as a failure. Replace the todo() call with
// your solution.
//
// NotImplemented deliberately does NOT derive from std::exception, so that a
// `catch (const std::exception&)` in your own code does not swallow it by
// accident.

#include <source_location>

namespace todo_detail {
struct NotImplemented {
    const char* where;
};
}  // namespace todo_detail

[[noreturn]] inline void todo(std::source_location loc = std::source_location::current()) {
    throw todo_detail::NotImplemented{loc.function_name()};
}
