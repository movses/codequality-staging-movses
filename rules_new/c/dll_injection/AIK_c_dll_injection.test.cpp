#include <string>

void load_string_param(const std::string &name) {
    // ruleid: AIK_c_dll_injection
    LoadLibrary(name.c_str());
}

void load_concat(const std::string &dir, const char *name) {
    // ruleid: AIK_c_dll_injection
    LoadLibrary((dir + "\\" + name).c_str());
}

void load_ex_string(const std::string &name) {
    // ruleid: AIK_c_dll_injection
    ::LoadLibraryExA(name.c_str(), nullptr, 0);
}

void load_dlopen_string(const std::string &name) {
    // ruleid: AIK_c_dll_injection
    dlopen(name.c_str(), 2);
}

void load_literal() {
    // ok: AIK_c_dll_injection
    LoadLibrary("kernel32.dll");
    // ok: AIK_c_dll_injection
    ::LoadLibraryEx(L"C:\\Windows\\System32\\foo.dll", nullptr, 0);
    // ok: AIK_c_dll_injection
    dlopen("/usr/lib/libm.so", 2);
}

void load_fixed_string() {
    std::string name = "kernel32.dll";
    // ok: AIK_c_dll_injection
    LoadLibrary(name.c_str());
}
