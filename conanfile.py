from conans import ConanFile, CMake, tools
import os

class GoogleApisCPP(ConanFile):
    name = "googleapis"
    version = "0.6.0"
    url = "https://github.com/googleapis/cpp-cmakefiles"
    homepage = "https://github.com/googleapis/cpp-cmakefiles"
    settings = "os", "compiler", "build_type", "arch"
    generators = (
        "cmake",
        "cmake_paths"
    )
    license = "BSD"
    description = "Google APIs"
    requires = ()
    exports = ["CMakeLists.txt"]
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    _build_subfolder = "build_subfolder"

    def requirements(self):
        self.requires.add("grpc/1.24.3@{}/{}".format(self.user, self.channel))

    def source(self):
        self.run("wget -q https://github.com/googleapis/cpp-cmakefiles/archive/v{}.tar.gz --no-check-certificate".format(self.version))
        self.run("tar -xzvf v{}.tar.gz".format(self.version))
        self.run("mv cpp-cmakefiles-{} googleapis".format(self.version))

    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True
        cmake.definitions["BUILD_TESTING"] = False
        cmake.configure()
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build()

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        libs = [
                "googleapis_cpp_api_annotations_protos",
                "googleapis_cpp_api_auth_protos",
                "googleapis_cpp_api_client_protos",
                "googleapis_cpp_api_field_behavior_protos",
                "googleapis_cpp_api_http_protos",
                "googleapis_cpp_api_resource_protos",
                "googleapis_cpp_bigtable_protos",
                "googleapis_cpp_cloud_bigquery_protos",
                "googleapis_cpp_devtools_cloudtrace_v2_trace_protos",
                "googleapis_cpp_devtools_cloudtrace_v2_tracing_protos",
                "googleapis_cpp_iam_v1_iam_policy_protos",
                "googleapis_cpp_iam_v1_options_protos",
                "googleapis_cpp_iam_v1_policy_protos",
                "googleapis_cpp_longrunning_operations_protos",
                "googleapis_cpp_pubsub_protos",
                "googleapis_cpp_rpc_error_details_protos",
                "googleapis_cpp_rpc_status_protos",
                "googleapis_cpp_spanner_protos",
                "googleapis_cpp_storage_protos",
                "googleapis_cpp_type_expr_protos"]

        self.cpp_info.libs.extend(libs)
