void bare_names() {
    // ruleid: AIK_c_dll_injection
    LoadLibrary("version.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibraryA("version.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibraryW(L"version.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibraryEx("plugin.dll", 0, 0);
    // ruleid: AIK_c_dll_injection
    LoadLibraryExA("plugin.dll", 0, 0);
    // ruleid: AIK_c_dll_injection
    LoadLibrary(TEXT("version.dll"));
    // ruleid: AIK_c_dll_injection
    LoadLibrary(_T("plugin.dll"));
    // ruleid: AIK_c_dll_injection
    LoadLibraryEx(TEXT("plugin.dll"), 0, 0);
}

void full_paths() {
    // ok: AIK_c_dll_injection
    LoadLibrary("C:\\Windows\\System32\\version.dll");
    // ok: AIK_c_dll_injection
    LoadLibraryA("C:/Windows/System32/version.dll");
    // ok: AIK_c_dll_injection
    LoadLibraryEx("C:\\Windows\\System32\\foo.dll", 0, 0);
    // ok: AIK_c_dll_injection
    LoadLibraryExW(L"C:\\Windows\\System32\\foo.dll", 0, 0);
    // ok: AIK_c_dll_injection
    LoadLibrary(TEXT("C:\\Windows\\System32\\version.dll"));
    // ok: AIK_c_dll_injection
    LoadLibrary("\\\\server\\share\\x.dll");
}

void relative_paths() {
    // ruleid: AIK_c_dll_injection
    LoadLibrary("libs\\x.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibrary("libs/x.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibrary(".\\plugin.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibrary(TEXT("libs\\x.dll"));
}

void safe_flags() {
    // ok: AIK_c_dll_injection
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_SEARCH_SYSTEM32);
    // ok: AIK_c_dll_injection
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE);
    // ok: AIK_c_dll_injection
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE_EXCLUSIVE);
    // ok: AIK_c_dll_injection
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_IMAGE_RESOURCE);
    // ok: AIK_c_dll_injection
    LoadLibraryExA("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE | LOAD_LIBRARY_AS_IMAGE_RESOURCE);
    // ok: AIK_c_dll_injection
    LoadLibraryEx(_T("version.dll"), 0, LOAD_LIBRARY_SEARCH_SYSTEM32);
}

void known_dlls() {
    // ok: AIK_c_dll_injection
    LoadLibrary("kernel32.dll");
    // ok: AIK_c_dll_injection
    LoadLibraryA("kernel32");
    // ok: AIK_c_dll_injection
    LoadLibrary(TEXT("kernel32.dll"));
    // ok: AIK_c_dll_injection
    LoadLibrary(_T("ntdll"));
    // ok: AIK_c_dll_injection
    LoadLibraryA("KERNEL32.DLL");
    // ok: AIK_c_dll_injection
    LoadLibraryW(L"ntdll.dll");
    // ok: AIK_c_dll_injection
    LoadLibrary("user32.dll");
    // ok: AIK_c_dll_injection
    LoadLibrary("advapi32.dll");
    // ok: AIK_c_dll_injection
    LoadLibraryEx("shell32.dll", 0, 0);
}

void not_known_dlls() {
    // ruleid: AIK_c_dll_injection
    LoadLibrary("comctl32.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibrary("crypt32.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibrary("wintrust.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibrary("version.dll");
    // ruleid: AIK_c_dll_injection
    LoadLibrary("version");
}

void from_a_variable(const char *name) {
    // ok: AIK_c_dll_injection
    LoadLibrary(name);
}
