#include <cstdlib>
#include <cstdio>
#include <cstring>
#include <cstdarg>
#include <string>
#include <unistd.h>
#include <spawn.h>

using namespace std;

void system_string_param_bad(const string& cmd) {
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd.c_str());
}

void system_concat_param_bad(const string& path) {
    // ruleid: AIK_c_shell_execl_execlp
    system(("ls " + path).c_str());
}

void prop_solve_ok() {
    string qbf_tmp_file = "quantor.qdimacs";
    string result_tmp_file = "quantor.out";
    // ok: AIK_c_shell_execl_execlp
    int res = system(("quantor " + qbf_tmp_file + " -o " + result_tmp_file).c_str());
    (void)res;
}

void system_ok_literal_cpp() {
    // ok: AIK_c_shell_execl_execlp
    system("ls -la");
}

void system_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    system(argv[1]);
}

void qualified_exec_argv_bad(int argc, char **argv) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    ::system(argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    ::popen(argv[1], "r");
    // ruleid: AIK_c_shell_execl_execlp
    ::execv(argv[1], args);
    // ruleid: AIK_c_shell_execl_execlp
    ::execve(argv[1], args, NULL);
    // ruleid: AIK_c_shell_execl_execlp
    ::execvp(argv[1], args);
}

void std_qualified_exec_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    std::system(argv[1]);
}

void popen_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    popen(argv[1], "r");
}

void _wsystem_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    _wsystem(argv[1]);
}

void winexec_show_ok(int show) {
    // ok: AIK_c_shell_execl_execlp
    WinExec("fixed.exe", show);
}

void shellexecute_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    ShellExecute(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecute_show_ok(int show) {
    // ok: AIK_c_shell_execl_execlp
    ShellExecute(NULL, "open", "fixed.exe", NULL, NULL, show);
}

void shellexecute_non_path_ok(char *operation, char *params, char *dir) {
    // ok: AIK_c_shell_execl_execlp
    ShellExecute(NULL, operation, "fixed.exe", params, dir, 1);
}

void execv_argv_bad(int argc, char **argv) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    execv(argv[1], args);
}

void execvp_argv_bad(int argc, char **argv) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    execvp(argv[1], args);
}

void execve_non_path_ok(char **args, char **envp) {
    // ok: AIK_c_shell_execl_execlp
    execve("/bin/ls", args, envp);
}

void execl_path_param_bad(char *path, char **envp) {
    // ruleid: AIK_c_shell_execl_execlp
    execl(path, "sh", nullptr);
    // ruleid: AIK_c_shell_execl_execlp
    execlp(path, "sh", nullptr);
    // ruleid: AIK_c_shell_execl_execlp
    execle(path, "sh", nullptr, envp);
}

void execl_argument_param_bad(char *cmd, char **envp) {
    // ruleid: AIK_c_shell_execl_execlp
    execl("/bin/sh", "sh", "-c", cmd, nullptr);
    // ruleid: AIK_c_shell_execl_execlp
    execlp("sh", "sh", "-c", cmd, nullptr);
    // ruleid: AIK_c_shell_execl_execlp
    execle("/bin/sh", "sh", "-c", cmd, nullptr, envp);
}

void qualified_execl_family_param_bad(char *path, char *cmd) {
    // ruleid: AIK_c_shell_execl_execlp
    ::execl(path, "sh", nullptr);
    // ruleid: AIK_c_shell_execl_execlp
    ::execlp("sh", "sh", "-c", cmd, nullptr);
}

void execl_snprintf_param_bad(char *tainted) {
    char cmd[256];
    std::snprintf(cmd, sizeof(cmd), "ls %s", tainted);
    // ruleid: AIK_c_shell_execl_execlp
    ::execl("/bin/sh", "sh", "-c", cmd, nullptr);
}

void execl_family_literals_ok() {
    // ok: AIK_c_shell_execl_execlp
    execl("/bin/ls", "ls", "-l", nullptr);
    // ok: AIK_c_shell_execl_execlp
    execlp("ls", "ls", "-l", nullptr);
    // ok: AIK_c_shell_execl_execlp
    ::execle("/bin/ls", "ls", nullptr, nullptr);
}

void posix_spawn_argv_bad(int argc, char **argv) {
    pid_t pid;
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    posix_spawn(&pid, argv[1], NULL, NULL, args, NULL);
    // ruleid: AIK_c_shell_execl_execlp
    ::posix_spawn(&pid, argv[1], NULL, NULL, args, NULL);
}

void shellexecute_qualified_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    ::ShellExecute(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecutea_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
    // ruleid: AIK_c_shell_execl_execlp
    ::ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecutew_param_bad(wchar_t *path) {
    // ruleid: AIK_c_shell_execl_execlp
    ShellExecuteW(NULL, L"open", path, NULL, NULL, 1);
    // ruleid: AIK_c_shell_execl_execlp
    ::ShellExecuteW(NULL, L"open", path, NULL, NULL, 1);
}

void shellexecutea_show_ok(int show) {
    // ok: AIK_c_shell_execl_execlp
    ShellExecuteA(NULL, "open", "fixed.exe", NULL, NULL, show);
}

void shellexecutew_non_path_ok(wchar_t *operation, wchar_t *params, wchar_t *dir) {
    // ok: AIK_c_shell_execl_execlp
    ShellExecuteW(NULL, operation, L"fixed.exe", params, dir, 1);
}

void posix_spawn_argv_param_bad(posix_spawn_file_actions_t *file_actions,
                                posix_spawnattr_t *attributes,
                                char **spawn_argv,
                                char **envp) {
    pid_t pid;
    // ruleid: AIK_c_shell_execl_execlp
    posix_spawn(&pid, "/bin/echo", file_actions, attributes, spawn_argv, envp);
}

void posix_spawn_literal_params_ok() {
    pid_t pid;
    char *args[] = { "/bin/echo", "hi", NULL };
    // ok: AIK_c_shell_execl_execlp
    posix_spawn(&pid, "/bin/echo", nullptr, nullptr, args, nullptr);
}

void createprocess_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    CreateProcess(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_execl_execlp
    CreateProcess("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocessa_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    CreateProcessA(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_execl_execlp
    CreateProcessA("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocessw_cmdline_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    CreateProcessW("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocess_non_path_ok(int inherit, unsigned flags, void *env, char *cwd,
                               void *startup, void *info) {
    // ok: AIK_c_shell_execl_execlp
    CreateProcess("proc.exe", NULL, NULL, NULL, inherit, flags, env, cwd, startup, info);
}

void createprocess_qualified_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    ::CreateProcess(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_execl_execlp
    ::CreateProcessA("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_execl_execlp
    ::CreateProcessW("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void popen_ok_literal() {
    // ok: AIK_c_shell_execl_execlp
    FILE *fp = popen("cat /etc/hosts", "r");
    if (fp) {
        pclose(fp);
    }
}

void popen_mode_ok(char *mode) {
    // ok: AIK_c_shell_execl_execlp
    popen("ls -la", mode);
}

void execv_ok_literal() {
    char *args[] = { "/bin/ls", "-l", NULL };
    // ok: AIK_c_shell_execl_execlp
    execv("/bin/ls", args);
}

void std_scanf_extra_arg_ok() {
    char verb[64];
    char cmd[256];
    std::scanf("%63s", verb, cmd);
    // ruleid: AIK_c_shell_execl_execlp
    std::system(cmd);
}

void std_fscanf_extra_arg_ok(FILE *fp) {
    char verb[64];
    char cmd[256];
    std::fscanf(fp, "%63s", verb, cmd);
    // ruleid: AIK_c_shell_execl_execlp
    std::system(cmd);
}

void std_scanf_newline_escape_ok() {
    char verb[64];
    char cmd[256];
    std::scanf("%63s\n", verb, cmd);
    // ruleid: AIK_c_shell_execl_execlp
    std::system(cmd);
}

void system_param_cmd_bad(char *cmd) {
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void system_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    snprintf(cmd, sizeof(cmd), "ls %s", argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void std_format_builders_argv_bad(int argc, char **argv) {
    char cmd[256];
    std::snprintf(cmd, sizeof(cmd), "ls %s", argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    std::system(cmd);
    std::sprintf(cmd, "cat %s", argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    std::system(cmd);
}

void global_format_builders_argv_bad(int argc, char **argv) {
    char cmd[256];
    ::snprintf(cmd, sizeof(cmd), "ls %s", argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    ::system(cmd);
    ::sprintf(cmd, "cat %s", argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    ::system(cmd);
}

void std_vsnprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    std::vsnprintf(cmd, sizeof(cmd), fmt, ap);
    // ruleid: AIK_c_shell_execl_execlp
    std::system(cmd);
    va_end(ap);
}

void global_vsprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    ::vsprintf(cmd, fmt, ap);
    // ruleid: AIK_c_shell_execl_execlp
    ::system(cmd);
    va_end(ap);
}

void std_vsprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    std::vsprintf(cmd, fmt, ap);
    // ruleid: AIK_c_shell_execl_execlp
    std::system(cmd);
    va_end(ap);
}

void global_vsnprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    ::vsnprintf(cmd, sizeof(cmd), fmt, ap);
    // ruleid: AIK_c_shell_execl_execlp
    ::system(cmd);
    va_end(ap);
}

void popen_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    snprintf(cmd, sizeof(cmd), "cat %s", argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    popen(cmd, "r");
}

void system_strcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    strcpy(cmd, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void std_system_strcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    std::strcpy(cmd, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    std::system(cmd);
}

void system_strcat_argv_bad(int argc, char **argv) {
    char cmd[256] = "ls ";
    strcat(cmd, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void system_memcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    memcpy(cmd, argv[1], 64);
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void popen_strcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    strcpy(cmd, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    popen(cmd, "r");
}

void _popen_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    snprintf(cmd, sizeof(cmd), "cat %s", argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    _popen(cmd, "r");
}

void system_stpcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    stpcpy(cmd, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void system_strlcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    strlcpy(cmd, argv[1], sizeof(cmd));
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void system_memmove_argv_bad(int argc, char **argv) {
    char cmd[256];
    memmove(cmd, argv[1], 64);
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void system_strncpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    strncpy(cmd, argv[1], sizeof(cmd) - 1);
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void popen_strncat_argv_bad(int argc, char **argv) {
    char cmd[256] = "cat ";
    strncat(cmd, argv[1], 100);
    // ruleid: AIK_c_shell_execl_execlp
    popen(cmd, "r");
}

void system_strlcat_argv_bad(int argc, char **argv) {
    char cmd[256] = "ls ";
    strlcat(cmd, argv[1], sizeof(cmd));
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void global_copy_family_argv_bad(int argc, char **argv) {
    char a[256], b[256] = "ls ", c[256];
    ::strcpy(a, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    system(a);
    ::strcat(b, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    system(b);
    ::stpcpy(c, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    system(c);
}

void global_copyn_family_argv_bad(int argc, char **argv) {
    char a[256], b[256] = "ls ", c[256], d[256] = "cat ", e[256], f[256];
    ::strncpy(a, argv[1], sizeof(a) - 1);
    // ruleid: AIK_c_shell_execl_execlp
    system(a);
    ::strncat(b, argv[1], 100);
    // ruleid: AIK_c_shell_execl_execlp
    system(b);
    ::strlcpy(c, argv[1], sizeof(c));
    // ruleid: AIK_c_shell_execl_execlp
    system(c);
    ::strlcat(d, argv[1], sizeof(d));
    // ruleid: AIK_c_shell_execl_execlp
    system(d);
    ::memcpy(e, argv[1], 64);
    // ruleid: AIK_c_shell_execl_execlp
    system(e);
    ::memmove(f, argv[1], 64);
    // ruleid: AIK_c_shell_execl_execlp
    system(f);
}

void std_copy_family_argv_bad(int argc, char **argv) {
    char a[256] = "ls ", b[256], c[256] = "cat ", d[256], e[256];
    std::strcat(a, argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    system(a);
    std::strncpy(b, argv[1], sizeof(b) - 1);
    // ruleid: AIK_c_shell_execl_execlp
    system(b);
    std::strncat(c, argv[1], 100);
    // ruleid: AIK_c_shell_execl_execlp
    system(c);
    std::memcpy(d, argv[1], 64);
    // ruleid: AIK_c_shell_execl_execlp
    system(d);
    std::memmove(e, argv[1], 64);
    // ruleid: AIK_c_shell_execl_execlp
    system(e);
}

void system_snprintf_size_ok(int n) {
    char cmd[256];
    snprintf(cmd, n, "ls -la");
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void system_snprintf_fmt_bad(char *fmt) {
    char cmd[256];
    snprintf(cmd, sizeof(cmd), fmt);
    // ruleid: AIK_c_shell_execl_execlp
    system(cmd);
}

void system_strcpy_ok_literal() {
    char cmd[256];
    // ok: AIK_c_shell_execl_execlp
    strcpy(cmd, "ls -la");
    // ok: AIK_c_shell_execl_execlp
    system(cmd);
}

namespace jobs {
    int system(const char *label, int flags);
    int popen(const char *label, const char *mode, int flags);
    int execv(const char *label, char **fields, int flags);
}

using namespace jobs;

void overloaded_system_ok(int argc, char **argv) {
    // ok: AIK_c_shell_execl_execlp
    system(argv[1], 0);
}

void overloaded_popen_ok(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    popen(argv[1], "r", 0);
}

void overloaded_execv_ok(int argc, char **argv) {
    char *fields[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    execv(argv[1], fields, 0);
}

void overloaded_system_after_sprintf_ok(int argc, char **argv) {
    char label[256];
    // ok: AIK_c_shell_execl_execlp
    snprintf(label, sizeof(label), "job %s", argv[1]);
    system(label, 0);
}

void overloaded_system_after_strcpy_ok(int argc, char **argv) {
    char label[256];
    // ok: AIK_c_shell_execl_execlp
    strcpy(label, argv[1]);
    system(label, 0);
}
