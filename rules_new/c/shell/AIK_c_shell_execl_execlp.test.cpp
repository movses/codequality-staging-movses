#include <cstdio>
#include <cstring>
#include <string>
#include <unistd.h>
#include <spawn.h>

using namespace std;

void global_exec_argv_bad(int argc, char **argv) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    ::execl(argv[1], "sh", NULL);
    // ruleid: AIK_c_shell_execl_execlp
    ::execlp(argv[1], "sh", NULL);
    // ruleid: AIK_c_shell_execl_execlp
    ::execv(argv[1], args);
    // ruleid: AIK_c_shell_execl_execlp
    ::execvp(argv[1], args);
    // ruleid: AIK_c_shell_execl_execlp
    ::execve(argv[1], args, NULL);
    // ruleid: AIK_c_shell_execl_execlp
    ::popen(argv[1], "r");
}

void popen_string_param_bad(const string& cmd) {
    // ruleid: AIK_c_shell_execl_execlp
    popen(cmd.c_str(), "r");
}

void popen_concat_param_bad(const string& path) {
    // ruleid: AIK_c_shell_execl_execlp
    popen(("cat " + path).c_str(), "r");
}

void execl_string_param_bad(const string& path) {
    // ruleid: AIK_c_shell_execl_execlp
    execl(path.c_str(), "sh", nullptr);
}

void global_exec_ok_literal(char **args, char **envp) {
    // ok: AIK_c_shell_execl_execlp
    ::execl("/bin/ls", "ls", nullptr);
    // ok: AIK_c_shell_execl_execlp
    ::execv("/bin/ls", args);
    // ok: AIK_c_shell_execl_execlp
    ::execve("/bin/ls", args, envp);
    // ok: AIK_c_shell_execl_execlp
    ::popen("cat /etc/hosts", "r");
}

void global_shellexecute_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    ::ShellExecute(NULL, "open", argv[1], NULL, NULL, 1);
    // ruleid: AIK_c_shell_execl_execlp
    ::ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
    // ruleid: AIK_c_shell_execl_execlp
    ::ShellExecuteW(NULL, L"open", argv[1], NULL, NULL, 1);
}

void global_shellexecute_ok_literal(char *operation, char *params, char *dir) {
    // ok: AIK_c_shell_execl_execlp
    ::ShellExecute(NULL, operation, "fixed.exe", params, dir, 1);
}

void global_posix_spawn_path_bad(int argc, char **argv) {
    pid_t pid;
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    ::posix_spawn(&pid, argv[1], nullptr, nullptr, args, nullptr);
}

void global_posix_spawn_ok_literal(char **args, char **envp) {
    pid_t pid;
    // ok: AIK_c_shell_execl_execlp
    ::posix_spawn(&pid, "/bin/echo", nullptr, nullptr, args, envp);
}

void global_createprocess_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    ::CreateProcess(argv[1], nullptr, nullptr, nullptr, 0, 0, nullptr, nullptr, nullptr, nullptr);
    // ruleid: AIK_c_shell_execl_execlp
    ::CreateProcessA("proc.exe", argv[1], nullptr, nullptr, 0, 0, nullptr, nullptr, nullptr, nullptr);
}

void global_createprocess_ok_literal(int inherit, unsigned flags, void *env, char *cwd,
                                     void *startup, void *info) {
    // ok: AIK_c_shell_execl_execlp
    ::CreateProcess("proc.exe", nullptr, nullptr, nullptr, inherit, flags, env, cwd, startup, info);
}

namespace jobs {
    int popen(const char *label, const char *mode, int flags);
}

void namespaced_popen_ok(int argc, char **argv) {
    // ok: AIK_c_shell_execl_execlp
    jobs::popen(argv[1], "r", 0);
}