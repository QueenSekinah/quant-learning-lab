// Sandbox – try out anything you like here.
//
// Build & run:
//   cmake --build --preset debug --target playground
//   build/debug/playground.exe        (Linux/macOS: build/debug/playground)
//
// Ideas: print sizeof() of various types, experiment with static_assert,
// provoke undefined behavior (and make it visible with -fsanitize=undefined
// under Linux/WSL), compare code on https://godbolt.org.

#include <cstdint>
#include <iostream>

int main() {
    std::cout << "sizeof(int)       = " << sizeof(int) << "\n";
    std::cout << "sizeof(long)      = " << sizeof(long) << "  (Windows: 4, Linux: 8!)\n";
    std::cout << "sizeof(void*)     = " << sizeof(void*) << "\n";
    std::cout << "sizeof(int64_t)   = " << sizeof(std::int64_t) << "\n";
    std::cout << "__cplusplus       = " << __cplusplus << "\n";
    return 0;
}
