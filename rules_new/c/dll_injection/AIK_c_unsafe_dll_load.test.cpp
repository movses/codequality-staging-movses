#include <string>

void bare_names() {
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("plugin.dll");
    // ruleid: AIK_c_unsafe_dll_load
    ::LoadLibraryExA("plugin.dll", nullptr, 0);
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibraryW(L"plugin.dll");
}

void full_paths() {
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary("C:\\app\\plugin.dll");
    // ok: AIK_c_unsafe_dll_load
    ::LoadLibraryEx(L"C:\\Windows\\System32\\foo.dll", nullptr, 0);
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryEx("plugin.dll", nullptr, LOAD_LIBRARY_SEARCH_SYSTEM32);
    // ok: AIK_c_unsafe_dll_load
    ::LoadLibraryExW(L"plugin.dll", nullptr, LOAD_LIBRARY_AS_DATAFILE_EXCLUSIVE);
}

void known_dlls() {
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary("kernelbase.dll");
    // ok: AIK_c_unsafe_dll_load
    ::LoadLibraryExW(L"gdi32.dll", nullptr, 0);
}

void from_a_string(const std::string &name) {
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary(name.c_str());
}
