from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, cmake_layout

class Package(ConanFile):
	name = "test-conan-build-scripts-application"
	version = "0.1"

	settings = "os", "compiler", "build_type", "arch"
	layout = cmake_layout
	generators = "CMakeToolchain", "CMakeDeps"

	def requirements(self):
		self.requires("test-conan-build-scripts/0.1")

	def build(self):
		cmake = CMake(self)
		cmake.configure()
		cmake.build()
