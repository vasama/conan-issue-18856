from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, cmake_layout

class Package(ConanFile):
	name = "test-conan-build-scripts-library"
	version = "0.1"
	package_type = "static-library"

	settings = "os", "compiler", "build_type", "arch"
	layout = cmake_layout
	generators = "CMakeToolchain"
	exports_sources = "CMakeLists.txt", "include/*", "source/*"

	def build(self):
		cmake = CMake(self)
		cmake.configure()
		cmake.build()

	def package(self):
		cmake = CMake(self)
		cmake.install()

	def package_info(self):
		self.cpp_info.libs.append("consumer_1")
