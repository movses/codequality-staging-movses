// ruleid: AIK_swift-forbidden-api
ptrace(PTRACE_DENY_ATTACH , 0, 0, 0)

// ok: AIK_swift-forbidden-api
dlsym(RTLD_SELF, "memcpy")

// ruleid: AIK_swift-forbidden-api
dlsym(RTLD_SELF, "ptrace")