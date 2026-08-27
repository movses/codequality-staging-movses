#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <spawn.h>

void direct_exec_sinks_bad(int argc, char **argv) {
    char *args[] = {argv[1], NULL};
    // ruleid: AIK_c_shell_system_external_input
    system(argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    popen(argv[1], "r");
    // ruleid: AIK_c_shell_system_external_input
    _popen(argv[1], "r");
    // ruleid: AIK_c_shell_system_external_input
    _wsystem(argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    WinExec(argv[1], 1);
    // ruleid: AIK_c_shell_system_external_input
    execv(argv[1], args);
    // ruleid: AIK_c_shell_system_external_input
    execve(argv[1], args, NULL);
    // ruleid: AIK_c_shell_system_external_input
    execvp(argv[1], args);
}

void shell_execute_sinks_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system_external_input
    ShellExecute(NULL, "open", argv[1], NULL, NULL, 1);
    // ruleid: AIK_c_shell_system_external_input
    ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
    // ruleid: AIK_c_shell_system_external_input
    ShellExecuteW(NULL, L"open", argv[1], NULL, NULL, 1);
}

void spawn_sinks_bad(int argc, char **argv) {
    pid_t pid;
    char *args[] = {argv[1], NULL};
    // ruleid: AIK_c_shell_system_external_input
    posix_spawn(&pid, argv[1], NULL, NULL, args, NULL);
    // ruleid: AIK_c_shell_system_external_input
    posix_spawnp(&pid, argv[1], NULL, NULL, args, NULL);
}

void create_process_sinks_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system_external_input
    CreateProcess(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
    // ruleid: AIK_c_shell_system_external_input
    CreateProcess(NULL, argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
    // ruleid: AIK_c_shell_system_external_input
    CreateProcessA(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
    // ruleid: AIK_c_shell_system_external_input
    CreateProcessW("cmd.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void create_process_fixed_image_ok(int argc, char **argv) {
    // ok: AIK_c_shell_system_external_input
    CreateProcess("fixed.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
    // ok: AIK_c_shell_system_external_input
    CreateProcessW("fixed.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void getenv_source_bad(void) {
    char *cmd = getenv("CMD");
    // ruleid: AIK_c_shell_system_external_input
    system(cmd);
}

void stdio_sources_bad(FILE *fp) {
    char buf[256];
    fgets(buf, sizeof(buf), fp);
    // ruleid: AIK_c_shell_system_external_input
    system(buf);
    fread(buf, 1, sizeof(buf), fp);
    // ruleid: AIK_c_shell_system_external_input
    system(buf);
    scanf("%255s", buf);
    // ruleid: AIK_c_shell_system_external_input
    system(buf);
    fscanf(fp, "%255s", buf);
    // ruleid: AIK_c_shell_system_external_input
    system(buf);
    gets(buf);
    // ruleid: AIK_c_shell_system_external_input
    system(buf);
}

void posix_sources_bad(int sock, int fd) {
    char buf[256];
    recv(sock, buf, sizeof(buf), 0);
    // ruleid: AIK_c_shell_system_external_input
    system(buf);
    read(fd, buf, sizeof(buf));
    // ruleid: AIK_c_shell_system_external_input
    system(buf);
}

void later_scanf_destinations_bad(FILE *fp) {
    char ignored[32];
    char cmd[256];
    scanf("%31s %255s", ignored, cmd);
    // ruleid: AIK_c_shell_system_external_input
    system(cmd);
    fscanf(fp, "%31s %255s", ignored, cmd);
    // ruleid: AIK_c_shell_system_external_input
    system(cmd);
}

void sscanf_propagators_bad(int argc, char **argv) {
    char ignored[32];
    char cmd[256];
    sscanf(argv[1], "%255s", cmd);
    // ruleid: AIK_c_shell_system_external_input
    system(cmd);
    sscanf(argv[1], "%31s %255s", ignored, cmd);
    // ruleid: AIK_c_shell_system_external_input
    system(cmd);
    sscanf_s(argv[1], "%255s", cmd, sizeof(cmd));
    // ruleid: AIK_c_shell_system_external_input
    system(cmd);
}

void safe_literals_ok(void) {
    char *args[] = {"/bin/ls", NULL};
    // ok: AIK_c_shell_system_external_input
    system("ls -la");
    // ok: AIK_c_shell_system_external_input
    popen("ls -la", "r");
    // ok: AIK_c_shell_system_external_input
    execv("/bin/ls", args);
    // ok: AIK_c_shell_system_external_input
    ShellExecute(NULL, "open", "fixed.exe", NULL, NULL, 1);
}

void unrelated_sink_arguments_ok(int show, char *operation, char **args) {
    pid_t pid;
    // ok: AIK_c_shell_system_external_input
    WinExec("fixed.exe", show);
    // ok: AIK_c_shell_system_external_input
    ShellExecute(NULL, operation, "fixed.exe", NULL, NULL, show);
    // ok: AIK_c_shell_system_external_input
    execve("/bin/ls", args, NULL);
    // ok: AIK_c_shell_system_external_input
    posix_spawn(&pid, "/bin/ls", NULL, NULL, args, NULL);
}

void unexecuted_input_ok(int argc, char **argv) {
    char *value = getenv("VALUE");
    char copy[256];
    strcpy(copy, argv[1]);
    (void)value;
    (void)copy;
}

void shell_execute_params_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system_external_input
    ShellExecute(NULL, "open", "cmd.exe", argv[1], NULL, 1);
    // ruleid: AIK_c_shell_system_external_input
    ShellExecuteA(NULL, "open", "powershell.exe", argv[1], NULL, 1);
    // ruleid: AIK_c_shell_system_external_input
    ShellExecuteW(NULL, L"open", L"cmd.exe", argv[1], NULL, 1);
}

void shell_execute_params_fixed_image_ok(int argc, char **argv) {
    // ok: AIK_c_shell_system_external_input
    ShellExecute(NULL, "open", "fixed.exe", argv[1], NULL, 1);
}

void exec_tainted_vector_bad(void) {
    pid_t pid;
    char **args = (char **)getenv("ARGS");
    // ruleid: AIK_c_shell_system_external_input
    execv("/bin/sh", args);
    // ruleid: AIK_c_shell_system_external_input
    execve("/bin/sh", args, NULL);
    // ruleid: AIK_c_shell_system_external_input
    posix_spawnp(&pid, "bash", NULL, NULL, args, NULL);
}

void exec_tainted_vector_fixed_image_ok(void) {
    pid_t pid;
    char **args = (char **)getenv("ARGS");
    // ok: AIK_c_shell_system_external_input
    execv("/bin/ls", args);
    // ok: AIK_c_shell_system_external_input
    posix_spawnp(&pid, "/bin/ls", NULL, NULL, args, NULL);
}
