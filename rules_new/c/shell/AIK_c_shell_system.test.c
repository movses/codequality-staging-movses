#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>

void system_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    system(argv[1]);
}

void system_param_bad(char *cmd) {
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    snprintf(cmd, sizeof(cmd), "ls %s", argv[1]);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void wsystem_param_bad(wchar_t *cmd) {
    // ruleid: AIK_c_shell_system
    _wsystem(cmd);
}

void system_ok_literal(void) {
    // ok: AIK_c_shell_system
    system("ls -la");
}

void wsystem_ok_literal(void) {
    // ok: AIK_c_shell_system
    _wsystem(L"dir");
}

void system_ok_null(void) {
    // ok: AIK_c_shell_system
    if (system(NULL) == 0) {
        return;
    }
}

void system_ok_nullptr(void) {
    // ok: AIK_c_shell_system
    if (system(nullptr) == 0) {
        return;
    }
}

// Constant propagation resolves cmd to its literal initializer.
void system_ok_constant_buffer(void) {
    char cmd[256] = "ls -la";
    // ok: AIK_c_shell_system
    system(cmd);
}

void other_sink_ok(char *cmd) {
    // ok: AIK_c_shell_system
    puts(cmd);
}