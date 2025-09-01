cmake_minimum_required(VERSION 4.0)
project(test-conan-build-script-application)

include(test-conan-build-scripts)
add_executable(test-application main.cpp)
add_important_dependencies(test-application)
