cmake_minimum_required(VERSION 4.0)
project(test-conan-build-script-library)

add_library(test-library include/lib.hpp source/lib.cpp)
target_include_directories(test-library PUBLIC include)

install(TARGETS test-library)
