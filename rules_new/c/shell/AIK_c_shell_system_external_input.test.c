#include <stdarg.h>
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
    CreateProcess("fixed.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
    // ruleid: AIK_c_shell_system_external_input
    CreateProcessA(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
    // ruleid: AIK_c_shell_system_external_input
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

void printf_propagators_bad(int argc, char **argv) {
    char sprintf_cmd[256];
    char snprintf_cmd[256];
    sprintf(sprintf_cmd, "ls %s", argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    system(sprintf_cmd);
    snprintf(snprintf_cmd, sizeof(snprintf_cmd), "ls %s", argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    system(snprintf_cmd);
}

void vprintf_propagators_bad(va_list ap) {
    char vsprintf_cmd[256];
    char vsnprintf_cmd[256];
    char *fmt = getenv("FMT");
    vsprintf(vsprintf_cmd, fmt, ap);
    // ruleid: AIK_c_shell_system_external_input
    system(vsprintf_cmd);
    vsnprintf(vsnprintf_cmd, sizeof(vsnprintf_cmd), fmt, ap);
    // ruleid: AIK_c_shell_system_external_input
    system(vsnprintf_cmd);
}

void string_copy_propagators_bad(int argc, char **argv) {
    char strcpy_cmd[256];
    char stpcpy_cmd[256];
    char strcat_cmd[256];
    strcpy(strcpy_cmd, argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    system(strcpy_cmd);
    stpcpy(stpcpy_cmd, argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    system(stpcpy_cmd);
    strcat(strcat_cmd, argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    system(strcat_cmd);
}

void bounded_copy_propagators_bad(int argc, char **argv) {
    char strncpy_cmd[256];
    char strncat_cmd[256];
    char strlcpy_cmd[256];
    char strlcat_cmd[256];
    strncpy(strncpy_cmd, argv[1], sizeof(strncpy_cmd));
    // ruleid: AIK_c_shell_system_external_input
    system(strncpy_cmd);
    strncat(strncat_cmd, argv[1], sizeof(strncat_cmd));
    // ruleid: AIK_c_shell_system_external_input
    system(strncat_cmd);
    strlcpy(strlcpy_cmd, argv[1], sizeof(strlcpy_cmd));
    // ruleid: AIK_c_shell_system_external_input
    system(strlcpy_cmd);
    strlcat(strlcat_cmd, argv[1], sizeof(strlcat_cmd));
    // ruleid: AIK_c_shell_system_external_input
    system(strlcat_cmd);
}

void memory_copy_propagators_bad(int argc, char **argv) {
    char memcpy_cmd[256];
    char memmove_cmd[256];
    memcpy(memcpy_cmd, argv[1], sizeof(memcpy_cmd));
    // ruleid: AIK_c_shell_system_external_input
    system(memcpy_cmd);
    memmove(memmove_cmd, argv[1], sizeof(memmove_cmd));
    // ruleid: AIK_c_shell_system_external_input
    system(memmove_cmd);
}

void propagator_to_other_sinks_bad(int argc, char **argv) {
    char popen_cmd[256];
    char shell_cmd[256];
    strcpy(popen_cmd, argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    popen(popen_cmd, "r");
    snprintf(shell_cmd, sizeof(shell_cmd), "%s", argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    ShellExecute(NULL, "open", shell_cmd, NULL, NULL, 1);
}

void propagator_literal_sources_ok(void) {
    char strcpy_cmd[256];
    char snprintf_cmd[256];
    strcpy(strcpy_cmd, "ls -la");
    // ok: AIK_c_shell_system_external_input
    system(strcpy_cmd);
    snprintf(snprintf_cmd, sizeof(snprintf_cmd), "ls %s", "-la");
    // ok: AIK_c_shell_system_external_input
    system(snprintf_cmd);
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
