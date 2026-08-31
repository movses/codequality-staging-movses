#include <cstdlib>
#include <string>

using namespace std;

void std_system_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    std::system(argv[1]);
}

void global_system_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    ::system(argv[1]);
}

void system_string_param_bad(const string& cmd) {
    // ruleid: AIK_c_shell_system
    system(cmd.c_str());
}

void system_concat_param_bad(const string& path) {
    // ruleid: AIK_c_shell_system
    system(("ls " + path).c_str());
}

void std_system_ok_literal() {
    // ok: AIK_c_shell_system
    std::system("ls -la");
}

void global_system_ok_literal() {
    // ok: AIK_c_shell_system
    ::system("ls -la");
}

void system_ok_nullptr() {
    // ok: AIK_c_shell_system
    if (system(nullptr) == 0) {
        return;
    }
}

void std_system_ok_nullptr() {
    // ok: AIK_c_shell_system
    std::system(nullptr);
}

void global_system_ok_nullptr() {
    // ok: AIK_c_shell_system
    ::system(nullptr);
}