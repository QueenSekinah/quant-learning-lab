cmake_minimum_required(VERSION 3.20)
project(cpp_basics LANGUAGES CXX)

# ----------------------------------------------------------------------------
# C++ track: every module is a test executable that checks the exercises.
#
#   cmake --preset debug          # configure (once)
#   cmake --build --preset debug  # build
#   ctest --preset debug          # test all modules
#   build/debug/test_basics.exe   # one module directly (with details)
# ----------------------------------------------------------------------------

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

if(NOT CMAKE_BUILD_TYPE AND NOT CMAKE_CONFIGURATION_TYPES)
  set(CMAKE_BUILD_TYPE Debug CACHE STRING "Build type" FORCE)
endif()

option(ENABLE_SANITIZERS "AddressSanitizer + UBSan (Linux/WSL/macOS)" OFF)

find_package(Threads REQUIRED)
enable_testing()

# Settings shared by all exercises
add_library(exercise_common INTERFACE)
target_include_directories(exercise_common INTERFACE ${CMAKE_CURRENT_SOURCE_DIR}/common)
target_link_libraries(exercise_common INTERFACE Threads::Threads)

if(MSVC)
  target_compile_options(exercise_common INTERFACE /W4 /permissive- /utf-8 /EHsc)
else()
  # -Wno-unused-parameter: the stubs do not use their parameters yet.
  target_compile_options(exercise_common INTERFACE -Wall -Wextra -Wpedantic -Wshadow
                                                   -Wno-unused-parameter)
endif()

if(MINGW)
  # Link statically so that the .exe starts without the MSYS2 DLLs in PATH.
  target_link_options(exercise_common INTERFACE -static)
endif()

if(ENABLE_SANITIZERS AND NOT MSVC)
  target_compile_options(exercise_common INTERFACE -fsanitize=address,undefined
                                                   -fno-omit-frame-pointer)
  target_link_options(exercise_common INTERFACE -fsanitize=address,undefined)
endif()

# add_exercise(<folder> <test name>) -> executable + CTest entry
function(add_exercise dir name)
  add_executable(${name} ${dir}/${name}.cpp)
  target_include_directories(${name} PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/${dir})
  target_link_libraries(${name} PRIVATE exercise_common)
  add_test(NAME ${dir} COMMAND ${name})
  set_tests_properties(${dir} PROPERTIES TIMEOUT 60)
endfunction()

add_exercise(01_basics test_basics)
add_exercise(02_stl test_stl)
add_exercise(03_memory test_memory)
add_exercise(04_oop_templates test_oop_templates)
add_exercise(05_modern test_modern)
add_exercise(06_concurrency test_concurrency)

# Sandbox for your own experiments (not a test)
add_executable(playground playground/main.cpp)
target_link_libraries(playground PRIVATE exercise_common)
