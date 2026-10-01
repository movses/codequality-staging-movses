void load_param(const char *name) {
    // ruleid: AIK_c_dll_injection
    LoadLibrary(name);
}

void load_a(char *name) {
    // ruleid: AIK_c_dll_injection
    LoadLibraryA(name);
}

void load_w(wchar_t *name) {
    // ruleid: AIK_c_dll_injection
    LoadLibraryW(name);
}

void load_ex(const char *name) {
    // ruleid: AIK_c_dll_injection
    LoadLibraryEx(name, 0, 0);
}

void load_ex_a(const char *name) {
    // ruleid: AIK_c_dll_injection
    LoadLibraryExA(name, 0, 0);
}

void load_argv(int argc, char **argv) {
    // ruleid: AIK_c_dll_injection
    LoadLibrary(argv[1]);
}

void load_dlopen(const char *name) {
    // ruleid: AIK_c_dll_injection
    dlopen(name, 2);
}

void load_literal() {
    // ok: AIK_c_dll_injection
    LoadLibrary("kernel32.dll");
    // ok: AIK_c_dll_injection
    LoadLibraryA("kernel32.dll");
    // ok: AIK_c_dll_injection
    LoadLibraryEx("C:\\Windows\\System32\\foo.dll", 0, 0);
    // ok: AIK_c_dll_injection
    LoadLibraryExW(L"C:\\Windows\\System32\\foo.dll", 0, 0);
    // ok: AIK_c_dll_injection
    dlopen("/usr/lib/libm.so", 2);
}

void load_local_copy(const char *name) {
    const char *fixed = "kernel32.dll";
    // ok: AIK_c_dll_injection
    LoadLibrary(fixed);
}
