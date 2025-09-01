from conan import ConanFile
from conan.tools.files import copy

from os.path import join

class Package(ConanFile):
	no_copy_source = True

	name = "test-conan-build-scripts"
	version = "0.1"

	package_type = "build-scripts"
	requires = ("test-conan-build-scripts-library/0.1")

	def layout(self):
		self.folders.generators = "build"

	def package(self):
		copy(
			self,
			"*.cmake",
			join(self.source_folder, "cmake"),
			join(self.package_folder, "cmake"))

	def package_info(self):
		self.cpp_info.includedirs = []
		self.cpp_info.libdirs = []
		self.cpp_info.builddirs.append("cmake")
