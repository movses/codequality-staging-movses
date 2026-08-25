#include <cstdlib>
#include <cstdio>
#include <cstring>
#include <cstdarg>
#include <string>
#include <unistd.h>
#include <spawn.h>

using namespace std;

static inline bool MungeAndDiffTestStderr(const string& golden_filename) {
    string munged_golden = golden_filename + ".munged";
    string munged_captured = string("captured") + ".munged";
    string diffcmd("diff -u " + munged_golden + " " + munged_captured);
    // ruleid: AIK_c_shell_system
    if (system(diffcmd.c_str()) != 0) {
        return false;
    }
    return true;
}

void system_string_param_bad(const string& cmd) {
    // ruleid: AIK_c_shell_system
    system(cmd.c_str());
}

void system_concat_param_bad(const string& path) {
    // ruleid: AIK_c_shell_system
    system(("ls " + path).c_str());
}

void prop_solve_ok() {
    string qbf_tmp_file = "quantor.qdimacs";
    string result_tmp_file = "quantor.out";
    // ok: AIK_c_shell_system
    int res = system(("quantor " + qbf_tmp_file + " -o " + result_tmp_file).c_str());
    (void)res;
}

void system_ok_literal_cpp() {
    // ok: AIK_c_shell_system
    system("ls -la");
}

void system_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    system(argv[1]);
}

void qualified_exec_argv_bad(int argc, char **argv) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_system
    ::system(argv[1]);
    // ruleid: AIK_c_shell_system
    ::popen(argv[1], "r");
    // ruleid: AIK_c_shell_system
    ::execv(argv[1], args);
    // ruleid: AIK_c_shell_system
    ::execve(argv[1], args, NULL);
    // ruleid: AIK_c_shell_system
    ::execvp(argv[1], args);
}

void std_qualified_exec_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    std::system(argv[1]);
}

void global_qualified_platform_exec_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    ::_wsystem(argv[1]);
    // ruleid: AIK_c_shell_system
    ::_popen(argv[1], "r");
    // ruleid: AIK_c_shell_system
    ::WinExec(argv[1], 1);
    // ruleid: AIK_c_shell_system
    ::g_spawn_command_line_sync(argv[1], NULL, NULL, NULL, NULL);
}

void system_getenv_bad() {
    char *cmd = getenv("CMD");
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void popen_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    popen(argv[1], "r");
}

void _popen_getenv_bad() {
    char *cmd = getenv("CMD");
    // ruleid: AIK_c_shell_system
    _popen(cmd, "r");
}

void _wsystem_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    _wsystem(argv[1]);
}

void winexec_getenv_bad() {
    char *cmd = getenv("WIN_CMD");
    // ruleid: AIK_c_shell_system
    WinExec(cmd, 1);
}

void winexec_show_ok(int show) {
    // ok: AIK_c_shell_system
    WinExec("fixed.exe", show);
}

void shellexecute_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    ShellExecute(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecute_show_ok(int show) {
    // ok: AIK_c_shell_system
    ShellExecute(NULL, "open", "fixed.exe", NULL, NULL, show);
}

void shellexecute_non_path_ok(char *operation, char *params, char *dir) {
    // ok: AIK_c_shell_system
    ShellExecute(NULL, operation, "fixed.exe", params, dir, 1);
}

void g_spawn_getenv_bad() {
    char *cmd = getenv("GCMD");
    // ruleid: AIK_c_shell_system
    g_spawn_command_line_sync(cmd, NULL, NULL, NULL, NULL);
}

void execv_argv_bad(int argc, char **argv) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_system
    execv(argv[1], args);
}

void execve_getenv_bad() {
    char *path = getenv("BIN");
    char *args[] = { path, NULL };
    // ruleid: AIK_c_shell_system
    execve(path, args, NULL);
}

void execvp_argv_bad(int argc, char **argv) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_system
    execvp(argv[1], args);
}

void execve_non_path_ok(char **args, char **envp) {
    // ok: AIK_c_shell_system
    execve("/bin/ls", args, envp);
}

void posix_spawn_argv_bad(int argc, char **argv) {
    pid_t pid;
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_system
    posix_spawn(&pid, argv[1], NULL, NULL, args, NULL);
    // ruleid: AIK_c_shell_system
    ::posix_spawn(&pid, argv[1], NULL, NULL, args, NULL);
}

void shellexecute_qualified_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    ::ShellExecute(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecutea_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
    // ruleid: AIK_c_shell_system
    ::ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecutew_param_bad(wchar_t *path) {
    // ruleid: AIK_c_shell_system
    ShellExecuteW(NULL, L"open", path, NULL, NULL, 1);
    // ruleid: AIK_c_shell_system
    ::ShellExecuteW(NULL, L"open", path, NULL, NULL, 1);
}

void shellexecutea_show_ok(int show) {
    // ok: AIK_c_shell_system
    ShellExecuteA(NULL, "open", "fixed.exe", NULL, NULL, show);
}

void shellexecutew_non_path_ok(wchar_t *operation, wchar_t *params, wchar_t *dir) {
    // ok: AIK_c_shell_system
    ShellExecuteW(NULL, operation, L"fixed.exe", params, dir, 1);
}

void posix_spawn_non_path_params_ok(posix_spawn_file_actions_t *file_actions,
                                    posix_spawnattr_t *attributes,
                                    char **spawn_argv,
                                    char **envp) {
    pid_t pid;
    // ok: AIK_c_shell_system
    posix_spawn(&pid, "/bin/echo", file_actions, attributes, spawn_argv, envp);
}

void createprocess_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    CreateProcess(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_system
    CreateProcess("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocessa_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    CreateProcessA(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_system
    CreateProcessA("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocessw_getenv_bad() {
    char *cmd = getenv("WCMD");
    // ruleid: AIK_c_shell_system
    CreateProcessW(cmd, NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocessw_cmdline_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    CreateProcessW("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocess_non_path_ok(int inherit, unsigned flags, void *env, char *cwd,
                               void *startup, void *info) {
    // ok: AIK_c_shell_system
    CreateProcess("proc.exe", NULL, NULL, NULL, inherit, flags, env, cwd, startup, info);
}

void createprocess_qualified_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    ::CreateProcess(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_system
    ::CreateProcessA("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_system
    ::CreateProcessW("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void popen_ok_literal() {
    // ok: AIK_c_shell_system
    FILE *fp = popen("cat /etc/hosts", "r");
    if (fp) {
        pclose(fp);
    }
}

void popen_mode_ok(char *mode) {
    // ok: AIK_c_shell_system
    popen("ls -la", mode);
}

void execv_ok_literal() {
    char *args[] = { "/bin/ls", "-l", NULL };
    // ok: AIK_c_shell_system
    execv("/bin/ls", args);
}

void system_fgets_bad() {
    char buf[256];
    fgets(buf, sizeof(buf), stdin);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_scanf_bad() {
    char buf[256];
    scanf("%255s", buf);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void std_stdio_sources_bad() {
    char buf[256];
    char *env = std::getenv("CMD");
    // ruleid: AIK_c_shell_system
    system(env);
    std::fgets(buf, sizeof(buf), stdin);
    // ruleid: AIK_c_shell_system
    system(buf);
    std::scanf("%255s", buf);
    // ruleid: AIK_c_shell_system
    system(buf);
    std::fread(buf, 1, sizeof(buf) - 1, stdin);
    // ruleid: AIK_c_shell_system
    system(buf);
    std::fscanf(stdin, "%255s", buf);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void global_stdio_sources_bad() {
    char buf[256];
    char *env = ::getenv("CMD");
    // ruleid: AIK_c_shell_system
    system(env);
    ::fgets(buf, sizeof(buf), stdin);
    // ruleid: AIK_c_shell_system
    system(buf);
    ::scanf("%255s", buf);
    // ruleid: AIK_c_shell_system
    system(buf);
    ::fread(buf, 1, sizeof(buf) - 1, stdin);
    // ruleid: AIK_c_shell_system
    system(buf);
    ::fscanf(stdin, "%255s", buf);
    // ruleid: AIK_c_shell_system
    system(buf);
    ::gets(buf);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_sscanf_argv_bad(int argc, char **argv) {
    char cmd[256];
    sscanf(argv[1], "%255s", cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_sscanf_second_dest_bad(int argc, char **argv) {
    char verb[64];
    char cmd[256];
    sscanf(argv[1], "%63s %255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void std_sscanf_param_bad(const string& line) {
    char cmd[256];
    std::sscanf(line.c_str(), "%255s", cmd);
    // ruleid: AIK_c_shell_system
    std::system(cmd);
}

void global_sscanf_param_bad(char *line) {
    char cmd[256];
    ::sscanf(line, "%255s", cmd);
    // ruleid: AIK_c_shell_system
    ::system(cmd);
}

void std_swscanf_param_bad(wchar_t *line) {
    wchar_t cmd[256];
    std::swscanf(line, L"%255ls", cmd);
    // ruleid: AIK_c_shell_system
    _wsystem(cmd);
}

void global_swscanf_param_bad(wchar_t *line) {
    wchar_t cmd[256];
    ::swscanf(line, L"%255ls", cmd);
    // ruleid: AIK_c_shell_system
    _wsystem(cmd);
}

void global_sscanf_s_param_bad(char *line) {
    char cmd[256];
    ::sscanf_s(line, "%255s", cmd, sizeof(cmd));
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void global_swscanf_s_param_bad(wchar_t *line) {
    wchar_t cmd[256];
    ::swscanf_s(line, L"%255ls", cmd, 256);
    // ruleid: AIK_c_shell_system
    _wsystem(cmd);
}

void sscanf_s_param_bad(char *line) {
    char cmd[256];
    sscanf_s(line, "%255s", cmd, sizeof(cmd));
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void swscanf_s_param_bad(wchar_t *line) {
    wchar_t cmd[256];
    swscanf_s(line, L"%255ls", cmd, 256);
    // ruleid: AIK_c_shell_system
    _wsystem(cmd);
}

void system_sscanf_literal_ok() {
    char cmd[256];
    sscanf("ls -la", "%255s", cmd);
    // ok: AIK_c_shell_system
    system(cmd);
}

void std_sscanf_literal_ok() {
    char cmd[256];
    std::sscanf("ls -la", "%255s", cmd);
    // ok: AIK_c_shell_system
    std::system(cmd);
}

void std_scanf_extra_arg_ok() {
    char verb[64];
    char cmd[256];
    std::scanf("%63s", verb, cmd);
    // ok: AIK_c_shell_system
    std::system(cmd);
}

void std_fscanf_extra_arg_ok(FILE *fp) {
    char verb[64];
    char cmd[256];
    std::fscanf(fp, "%63s", verb, cmd);
    // ok: AIK_c_shell_system
    std::system(cmd);
}

void std_sscanf_extra_arg_ok(const string& line) {
    char verb[64];
    char cmd[256];
    std::sscanf(line.c_str(), "%63s", verb, cmd);
    // ok: AIK_c_shell_system
    std::system(cmd);
}

void global_sscanf_suppressed_conversion_ok(int argc, char **argv) {
    char verb[64];
    char cmd[256];
    ::sscanf(argv[1], "%*d %63s", verb, cmd);
    // ok: AIK_c_shell_system
    ::system(cmd);
}

void std_sscanf_escaped_percent_ok(const string& line) {
    char verb[64];
    char cmd[256];
    std::sscanf(line.c_str(), "100%% %63s", verb, cmd);
    // ok: AIK_c_shell_system
    std::system(cmd);
}

void std_sscanf_suppressed_plus_two_bad(const string& line) {
    char verb[64];
    char cmd[256];
    std::sscanf(line.c_str(), "%*d %63s %255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    std::system(cmd);
}

void std_sscanf_octal_percent_escape_bad(const string& line) {
    char verb[64];
    char cmd[256];
    std::sscanf(line.c_str(), "\04563s \045255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    std::system(cmd);
}

void global_scanf_hex_percent_escape_bad() {
    char verb[64];
    char cmd[256];
    ::scanf("\x25s \x25s", verb, cmd);
    // ruleid: AIK_c_shell_system
    ::system(cmd);
}

void std_scanf_newline_escape_ok() {
    char verb[64];
    char cmd[256];
    std::scanf("%63s\n", verb, cmd);
    // ok: AIK_c_shell_system
    std::system(cmd);
}

void std_sscanf_dynamic_format_bad(const string& line, const char *fmt) {
    int n;
    char cmd[256];
    std::sscanf(line.c_str(), fmt, &n, cmd);
    // ruleid: AIK_c_shell_system
    std::system(cmd);
}

void global_scanf_dynamic_format_bad(const char *fmt) {
    char verb[64];
    char cmd[256];
    ::scanf(fmt, verb, cmd);
    // ruleid: AIK_c_shell_system
    ::system(cmd);
}

void std_fscanf_dynamic_format_bad(FILE *fp, const string& fmt) {
    char verb[64];
    char cmd[256];
    std::fscanf(fp, fmt.c_str(), verb, cmd);
    // ruleid: AIK_c_shell_system
    std::system(cmd);
}

void global_scanf_third_dest_bad() {
    int n;
    char verb[64];
    char cmd[256];
    ::scanf("%d %63s %255s", &n, verb, cmd);
    // ruleid: AIK_c_shell_system
    ::system(cmd);
}

void global_posix_sources_bad(int sock, int fd) {
    char buf[256];
    ::recv(sock, buf, sizeof(buf) - 1, 0);
    // ruleid: AIK_c_shell_system
    system(buf);
    ::read(fd, buf, sizeof(buf) - 1);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_param_cmd_bad(char *cmd) {
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    snprintf(cmd, sizeof(cmd), "ls %s", argv[1]);
    system(cmd);
}

void system_sprintf_getenv_bad() {
    char cmd[256];
    char *file = getenv("FILE");
    // ruleid: AIK_c_shell_system
    sprintf(cmd, "cat %s", file);
    system(cmd);
}

void std_format_builders_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    std::snprintf(cmd, sizeof(cmd), "ls %s", argv[1]);
    std::system(cmd);
    // ruleid: AIK_c_shell_system
    std::sprintf(cmd, "cat %s", argv[1]);
    std::system(cmd);
}

void global_format_builders_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    ::snprintf(cmd, sizeof(cmd), "ls %s", argv[1]);
    ::system(cmd);
    // ruleid: AIK_c_shell_system
    ::sprintf(cmd, "cat %s", argv[1]);
    ::system(cmd);
}

void std_vsnprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    // ruleid: AIK_c_shell_system
    std::vsnprintf(cmd, sizeof(cmd), fmt, ap);
    std::system(cmd);
    va_end(ap);
}

void global_vsprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    // ruleid: AIK_c_shell_system
    ::vsprintf(cmd, fmt, ap);
    ::system(cmd);
    va_end(ap);
}

void std_vsprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    // ruleid: AIK_c_shell_system
    std::vsprintf(cmd, fmt, ap);
    std::system(cmd);
    va_end(ap);
}

void global_vsnprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    // ruleid: AIK_c_shell_system
    ::vsnprintf(cmd, sizeof(cmd), fmt, ap);
    ::system(cmd);
    va_end(ap);
}

void popen_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    snprintf(cmd, sizeof(cmd), "cat %s", argv[1]);
    popen(cmd, "r");
}

void system_strcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    strcpy(cmd, argv[1]);
    system(cmd);
}

void std_system_strcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    std::strcpy(cmd, argv[1]);
    std::system(cmd);
}

void system_strcat_argv_bad(int argc, char **argv) {
    char cmd[256] = "ls ";
    // ruleid: AIK_c_shell_system
    strcat(cmd, argv[1]);
    system(cmd);
}

void system_memcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    memcpy(cmd, argv[1], 64);
    system(cmd);
}

void popen_strcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    strcpy(cmd, argv[1]);
    popen(cmd, "r");
}

void _popen_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    snprintf(cmd, sizeof(cmd), "cat %s", argv[1]);
    _popen(cmd, "r");
}

void g_spawn_sprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    sprintf(cmd, "cat %s", argv[1]);
    g_spawn_command_line_sync(cmd, NULL, NULL, NULL, NULL);
}

void system_stpcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    stpcpy(cmd, argv[1]);
    system(cmd);
}

void system_strlcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    strlcpy(cmd, argv[1], sizeof(cmd));
    system(cmd);
}

void system_memmove_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    memmove(cmd, argv[1], 64);
    system(cmd);
}

void system_strncpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    strncpy(cmd, argv[1], sizeof(cmd) - 1);
    system(cmd);
}

void popen_strncat_argv_bad(int argc, char **argv) {
    char cmd[256] = "cat ";
    // ruleid: AIK_c_shell_system
    strncat(cmd, argv[1], 100);
    popen(cmd, "r");
}

void system_strlcat_argv_bad(int argc, char **argv) {
    char cmd[256] = "ls ";
    // ruleid: AIK_c_shell_system
    strlcat(cmd, argv[1], sizeof(cmd));
    system(cmd);
}

void global_copy_family_argv_bad(int argc, char **argv) {
    char a[256], b[256] = "ls ", c[256];
    // ruleid: AIK_c_shell_system
    ::strcpy(a, argv[1]);
    system(a);
    // ruleid: AIK_c_shell_system
    ::strcat(b, argv[1]);
    system(b);
    // ruleid: AIK_c_shell_system
    ::stpcpy(c, argv[1]);
    system(c);
}

void global_copyn_family_argv_bad(int argc, char **argv) {
    char a[256], b[256] = "ls ", c[256], d[256] = "cat ", e[256], f[256];
    // ruleid: AIK_c_shell_system
    ::strncpy(a, argv[1], sizeof(a) - 1);
    system(a);
    // ruleid: AIK_c_shell_system
    ::strncat(b, argv[1], 100);
    system(b);
    // ruleid: AIK_c_shell_system
    ::strlcpy(c, argv[1], sizeof(c));
    system(c);
    // ruleid: AIK_c_shell_system
    ::strlcat(d, argv[1], sizeof(d));
    system(d);
    // ruleid: AIK_c_shell_system
    ::memcpy(e, argv[1], 64);
    system(e);
    // ruleid: AIK_c_shell_system
    ::memmove(f, argv[1], 64);
    system(f);
}

void std_copy_family_argv_bad(int argc, char **argv) {
    char a[256] = "ls ", b[256], c[256] = "cat ", d[256], e[256];
    // ruleid: AIK_c_shell_system
    std::strcat(a, argv[1]);
    system(a);
    // ruleid: AIK_c_shell_system
    std::strncpy(b, argv[1], sizeof(b) - 1);
    system(b);
    // ruleid: AIK_c_shell_system
    std::strncat(c, argv[1], 100);
    system(c);
    // ruleid: AIK_c_shell_system
    std::memcpy(d, argv[1], 64);
    system(d);
    // ruleid: AIK_c_shell_system
    std::memmove(e, argv[1], 64);
    system(e);
}

void system_snprintf_size_ok(int n) {
    char cmd[256];
    snprintf(cmd, n, "ls -la");
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_snprintf_fmt_bad(char *fmt) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    snprintf(cmd, sizeof(cmd), fmt);
    system(cmd);
}

void system_strcpy_ok_literal() {
    char cmd[256];
    // ok: AIK_c_shell_system
    strcpy(cmd, "ls -la");
    // ok: AIK_c_shell_system
    system(cmd);
}

namespace jobs {
    int system(const char *label, int flags);
    int popen(const char *label, const char *mode, int flags);
    int execv(const char *label, char **fields, int flags);
}

using namespace jobs;

void overloaded_system_ok(int argc, char **argv) {
    // ok: AIK_c_shell_system
    system(argv[1], 0);
}

void overloaded_popen_ok(int argc, char **argv) {
    // ok: AIK_c_shell_system
    popen(argv[1], "r", 0);
}

void overloaded_execv_ok(int argc, char **argv) {
    char *fields[] = { argv[1], NULL };
    // ok: AIK_c_shell_system
    execv(argv[1], fields, 0);
}

void overloaded_system_after_sprintf_ok(int argc, char **argv) {
    char label[256];
    // ok: AIK_c_shell_system
    snprintf(label, sizeof(label), "job %s", argv[1]);
    system(label, 0);
}

void overloaded_system_after_strcpy_ok(int argc, char **argv) {
    char label[256];
    // ok: AIK_c_shell_system
    strcpy(label, argv[1]);
    system(label, 0);
}
