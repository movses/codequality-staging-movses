void bare_names() {
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("version.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibraryA("version.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibraryW(L"version.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibraryEx("plugin.dll", 0, 0);
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibraryExA("plugin.dll", 0, 0);
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary(TEXT("version.dll"));
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary(_T("plugin.dll"));
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibraryEx(TEXT("plugin.dll"), 0, 0);
}

void full_paths() {
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary("C:\\Windows\\System32\\version.dll");
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryA("C:/Windows/System32/version.dll");
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryEx("C:\\Windows\\System32\\foo.dll", 0, 0);
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryExW(L"C:\\Windows\\System32\\foo.dll", 0, 0);
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary(TEXT("C:\\Windows\\System32\\version.dll"));
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary("\\\\server\\share\\x.dll");
}

void relative_paths() {
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("libs\\x.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("libs/x.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary(".\\plugin.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary(TEXT("libs\\x.dll"));
}

void safe_flags() {
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_SEARCH_SYSTEM32);
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE);
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE_EXCLUSIVE);
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_IMAGE_RESOURCE);
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryExA("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE | LOAD_LIBRARY_AS_IMAGE_RESOURCE);
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryEx(_T("version.dll"), 0, LOAD_LIBRARY_SEARCH_SYSTEM32);
}

void known_dlls() {
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary("kernel32.dll");
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryA("kernel32");
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary(TEXT("kernel32.dll"));
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary(_T("ntdll"));
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryA("KERNEL32.DLL");
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryW(L"ntdll.dll");
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary("user32.dll");
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary("advapi32.dll");
    // ok: AIK_c_unsafe_dll_load
    LoadLibraryEx("shell32.dll", 0, 0);
}

void not_known_dlls() {
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("comctl32.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("crypt32.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("wintrust.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("version.dll");
    // ruleid: AIK_c_unsafe_dll_load
    LoadLibrary("version");
}

void from_a_variable(const char *name) {
    // ok: AIK_c_unsafe_dll_load
    LoadLibrary(name);
}
