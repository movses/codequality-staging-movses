#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>
#include <unistd.h>
#include <spawn.h>

void execl_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    execl(argv[1], "sh", NULL);
}

void execlp_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    execlp(argv[1], "sh", NULL);
}

void execle_argv_bad(int argc, char **argv, char **envp) {
    // ruleid: AIK_c_shell_execl_execlp
    execle(argv[1], "sh", NULL, envp);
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

void execve_argv_bad(int argc, char **argv, char **envp) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    execve(argv[1], args, envp);
}

void popen_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    popen(argv[1], "r");
}

void popen_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    snprintf(cmd, sizeof(cmd), "cat %s", argv[1]);
    // ruleid: AIK_c_shell_execl_execlp
    popen(cmd, "r");
}

void _popen_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    _popen(argv[1], "r");
}

void winexec_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    WinExec(argv[1], 1);
}

void execl_ok_literal(void) {
    // ok: AIK_c_shell_execl_execlp
    execl("/bin/ls", "ls", "-l", NULL);
}

void execlp_ok_literal(void) {
    // ok: AIK_c_shell_execl_execlp
    execlp("ls", "ls", "-l", NULL);
}

void execle_ok_literal(char **envp) {
    // ok: AIK_c_shell_execl_execlp
    execle("/bin/ls", "ls", NULL, envp);
}

void execv_ok_literal(char **args) {
    // ok: AIK_c_shell_execl_execlp
    execv("/bin/ls", args);
}

void execve_ok_literal(char **args, char **envp) {
    // ok: AIK_c_shell_execl_execlp
    execve("/bin/ls", args, envp);
}

void popen_ok_literal(char *mode) {
    // ok: AIK_c_shell_execl_execlp
    FILE *fp = popen("cat /etc/hosts", mode);
    if (fp) {
        pclose(fp);
    }
}

void winexec_ok_literal(int show) {
    // ok: AIK_c_shell_execl_execlp
    WinExec("fixed.exe", show);
}

void shellexecute_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    ShellExecute(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecutea_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecutew_param_bad(wchar_t *path) {
    // ruleid: AIK_c_shell_execl_execlp
    ShellExecuteW(NULL, L"open", path, NULL, NULL, 1);
}

void shellexecute_non_path_ok(char *operation, char *params, char *dir, int show) {
    // ok: AIK_c_shell_execl_execlp
    ShellExecute(NULL, operation, "fixed.exe", params, dir, show);
}

void posix_spawn_path_bad(int argc, char **argv) {
    pid_t pid;
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    posix_spawn(&pid, argv[1], NULL, NULL, args, NULL);
}

void posix_spawnp_path_bad(int argc, char **argv) {
    pid_t pid;
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_execl_execlp
    posix_spawnp(&pid, argv[1], NULL, NULL, args, NULL);
}

void posix_spawn_literal_path_ok(char **args, char **envp) {
    pid_t pid;
    // ok: AIK_c_shell_execl_execlp
    posix_spawn(&pid, "/bin/echo", NULL, NULL, args, envp);
}

void createprocess_appname_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    CreateProcess(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocess_cmdline_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    CreateProcess("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocessa_cmdline_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_execl_execlp
    CreateProcessA("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocessw_cmdline_bad(wchar_t *cmdline) {
    // ruleid: AIK_c_shell_execl_execlp
    CreateProcessW("proc.exe", cmdline, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void createprocess_non_path_ok(int inherit, unsigned flags, void *env, char *cwd,
                               void *startup, void *info) {
    // ok: AIK_c_shell_execl_execlp
    CreateProcess("proc.exe", NULL, NULL, NULL, inherit, flags, env, cwd, startup, info);
}

void createprocess_literal_cmdline_ok(int inherit, unsigned flags, void *env, char *cwd,
                                      void *startup, void *info) {
    // ok: AIK_c_shell_execl_execlp
    CreateProcess("proc.exe", "proc.exe -v", NULL, NULL, inherit, flags, env, cwd, startup, info);
}

void unrelated_helper_ok(int argc, char **argv) {
    // ok: AIK_c_shell_execl_execlp
    my_execl(argv[1], "sh", NULL);
}