void bare_names() {
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary("version.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibraryA("version.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibraryW(L"version.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibraryEx("plugin.dll", 0, 0);
    // ruleid: AIK_c_dll_hijacking
    LoadLibraryExA("plugin.dll", 0, 0);
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary(TEXT("version.dll"));
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary(_T("plugin.dll"));
    // ruleid: AIK_c_dll_hijacking
    LoadLibraryEx(TEXT("plugin.dll"), 0, 0);
}

void full_paths() {
    // ok: AIK_c_dll_hijacking
    LoadLibrary("C:\\Windows\\System32\\version.dll");
    // ok: AIK_c_dll_hijacking
    LoadLibraryA("C:/Windows/System32/version.dll");
    // ok: AIK_c_dll_hijacking
    LoadLibraryEx("C:\\Windows\\System32\\foo.dll", 0, 0);
    // ok: AIK_c_dll_hijacking
    LoadLibraryExW(L"C:\\Windows\\System32\\foo.dll", 0, 0);
    // ok: AIK_c_dll_hijacking
    LoadLibrary(TEXT("C:\\Windows\\System32\\version.dll"));
    // ok: AIK_c_dll_hijacking
    LoadLibrary("\\\\server\\share\\x.dll");
}

void relative_paths() {
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary("libs\\x.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary("libs/x.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary(".\\plugin.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary(TEXT("libs\\x.dll"));
}

void safe_flags() {
    // ok: AIK_c_dll_hijacking
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_SEARCH_SYSTEM32);
    // ok: AIK_c_dll_hijacking
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE);
    // ok: AIK_c_dll_hijacking
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE_EXCLUSIVE);
    // ok: AIK_c_dll_hijacking
    LoadLibraryEx("version.dll", 0, LOAD_LIBRARY_AS_IMAGE_RESOURCE);
    // ok: AIK_c_dll_hijacking
    LoadLibraryExA("version.dll", 0, LOAD_LIBRARY_AS_DATAFILE | LOAD_LIBRARY_AS_IMAGE_RESOURCE);
    // ok: AIK_c_dll_hijacking
    LoadLibraryEx(_T("version.dll"), 0, LOAD_LIBRARY_SEARCH_SYSTEM32);
}

void known_dlls() {
    // ok: AIK_c_dll_hijacking
    LoadLibrary("kernel32.dll");
    // ok: AIK_c_dll_hijacking
    LoadLibraryA("kernel32");
    // ok: AIK_c_dll_hijacking
    LoadLibrary(TEXT("kernel32.dll"));
    // ok: AIK_c_dll_hijacking
    LoadLibrary(_T("ntdll"));
    // ok: AIK_c_dll_hijacking
    LoadLibraryA("KERNEL32.DLL");
    // ok: AIK_c_dll_hijacking
    LoadLibraryW(L"ntdll.dll");
    // ok: AIK_c_dll_hijacking
    LoadLibrary("user32.dll");
    // ok: AIK_c_dll_hijacking
    LoadLibrary("advapi32.dll");
    // ok: AIK_c_dll_hijacking
    LoadLibraryEx("shell32.dll", 0, 0);
}

void not_known_dlls() {
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary("comctl32.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary("crypt32.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary("wintrust.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary("version.dll");
    // ruleid: AIK_c_dll_hijacking
    LoadLibrary("version");
}

void from_a_variable(const char *name) {
    // ok: AIK_c_dll_hijacking
    LoadLibrary(name);
}
