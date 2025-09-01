function(add_important_dependencies target)
	find_package(test-conan-build-scripts-library REQUIRED)
	target_link_libraries("${target}" PRIVATE test-library)
endfunction()
