#include <cstdlib>
#include <cstdio>
#include <cstring>
#include <string>
#include <unistd.h>
#include <spawn.h>

using namespace std;

void qualified_exec_sinks_bad(int argc, char **argv) {
    char *args[] = {argv[1], nullptr};
    // ruleid: AIK_c_shell_system_external_input
    ::system(argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    std::system(argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    ::popen(argv[1], "r");
    // ruleid: AIK_c_shell_system_external_input
    ::execv(argv[1], args);
    // ruleid: AIK_c_shell_system_external_input
    ::execve(argv[1], args, nullptr);
    // ruleid: AIK_c_shell_system_external_input
    ::execvp(argv[1], args);
}

void qualified_platform_sinks_bad(int argc, char **argv) {
    pid_t pid;
    char *args[] = {argv[1], nullptr};
    // ruleid: AIK_c_shell_system_external_input
    ::ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
    // ruleid: AIK_c_shell_system_external_input
    ::posix_spawn(&pid, argv[1], nullptr, nullptr, args, nullptr);
    // ruleid: AIK_c_shell_system_external_input
    ::posix_spawnp(&pid, argv[1], nullptr, nullptr, args, nullptr);
    // ruleid: AIK_c_shell_system_external_input
    ::CreateProcessA(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
    // ruleid: AIK_c_shell_system_external_input
    ::CreateProcessW("fixed.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void qualified_getenv_sources_bad() {
    char *std_cmd = std::getenv("STD_CMD");
    char *global_cmd = ::getenv("GLOBAL_CMD");
    // ruleid: AIK_c_shell_system_external_input
    std::system(std_cmd);
    // ruleid: AIK_c_shell_system_external_input
    ::system(global_cmd);
}

void stdio_sources_bad(FILE *fp) {
    char buf[256];
    std::fgets(buf, sizeof(buf), fp);
    // ruleid: AIK_c_shell_system_external_input
    std::system(buf);
    std::fread(buf, 1, sizeof(buf), fp);
    // ruleid: AIK_c_shell_system_external_input
    std::system(buf);
    std::scanf("%255s", buf);
    // ruleid: AIK_c_shell_system_external_input
    std::system(buf);
    std::fscanf(fp, "%255s", buf);
    // ruleid: AIK_c_shell_system_external_input
    std::system(buf);
}

void global_stdio_sources_bad(FILE *fp) {
    char buf[256];
    ::fgets(buf, sizeof(buf), fp);
    // ruleid: AIK_c_shell_system_external_input
    ::system(buf);
    ::fread(buf, 1, sizeof(buf), fp);
    // ruleid: AIK_c_shell_system_external_input
    ::system(buf);
    ::scanf("%255s", buf);
    // ruleid: AIK_c_shell_system_external_input
    ::system(buf);
    ::fscanf(fp, "%255s", buf);
    // ruleid: AIK_c_shell_system_external_input
    ::system(buf);
    ::gets(buf);
    // ruleid: AIK_c_shell_system_external_input
    ::system(buf);
}

void global_posix_sources_bad(int sock, int fd) {
    char buf[256];
    ::recv(sock, buf, sizeof(buf), 0);
    // ruleid: AIK_c_shell_system_external_input
    ::system(buf);
    ::read(fd, buf, sizeof(buf));
    // ruleid: AIK_c_shell_system_external_input
    ::system(buf);
}

void qualified_sscanf_propagators_bad(int argc, char **argv) {
    char ignored[32];
    char cmd[256];
    std::sscanf(argv[1], "%255s", cmd);
    // ruleid: AIK_c_shell_system_external_input
    std::system(cmd);
    ::sscanf(argv[1], "%31s %255s", ignored, cmd);
    // ruleid: AIK_c_shell_system_external_input
    ::system(cmd);
}

void qualified_printf_propagators_bad(int argc, char **argv) {
    char std_cmd[256];
    char global_cmd[256];
    std::snprintf(std_cmd, sizeof(std_cmd), "ls %s", argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    std::system(std_cmd);
    ::sprintf(global_cmd, "ls %s", argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    ::system(global_cmd);
}

void qualified_string_copy_propagators_bad(int argc, char **argv) {
    char strcpy_cmd[256];
    char strcat_cmd[256];
    char strncpy_cmd[256];
    std::strcpy(strcpy_cmd, argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    std::system(strcpy_cmd);
    ::strcat(strcat_cmd, argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    ::system(strcat_cmd);
    std::strncpy(strncpy_cmd, argv[1], sizeof(strncpy_cmd));
    // ruleid: AIK_c_shell_system_external_input
    std::system(strncpy_cmd);
}

void global_only_copy_propagators_bad(int argc, char **argv) {
    char stpcpy_cmd[256];
    char strlcpy_cmd[256];
    char strlcat_cmd[256];
    ::stpcpy(stpcpy_cmd, argv[1]);
    // ruleid: AIK_c_shell_system_external_input
    ::system(stpcpy_cmd);
    ::strlcpy(strlcpy_cmd, argv[1], sizeof(strlcpy_cmd));
    // ruleid: AIK_c_shell_system_external_input
    ::system(strlcpy_cmd);
    ::strlcat(strlcat_cmd, argv[1], sizeof(strlcat_cmd));
    // ruleid: AIK_c_shell_system_external_input
    ::system(strlcat_cmd);
}

void qualified_memory_copy_propagators_bad(int argc, char **argv) {
    char memcpy_cmd[256];
    char memmove_cmd[256];
    std::memcpy(memcpy_cmd, argv[1], sizeof(memcpy_cmd));
    // ruleid: AIK_c_shell_system_external_input
    std::system(memcpy_cmd);
    ::memmove(memmove_cmd, argv[1], sizeof(memmove_cmd));
    // ruleid: AIK_c_shell_system_external_input
    ::system(memmove_cmd);
}

void qualified_propagator_literal_sources_ok() {
    char cmd[256];
    std::strcpy(cmd, "ls -la");
    // ok: AIK_c_shell_system_external_input
    std::system(cmd);
}

void safe_literals_ok() {
    char *args[] = {const_cast<char *>("/bin/ls"), nullptr};
    // ok: AIK_c_shell_system_external_input
    std::system("ls -la");
    // ok: AIK_c_shell_system_external_input
    ::popen("ls -la", "r");
    // ok: AIK_c_shell_system_external_input
    ::execv("/bin/ls", args);
    // ok: AIK_c_shell_system_external_input
    ::ShellExecuteA(NULL, "open", "fixed.exe", NULL, NULL, 1);
}

void unrelated_sink_arguments_ok(
    int show,
    char *operation,
    char **args
) {
    pid_t pid;
    // ok: AIK_c_shell_system_external_input
    ::WinExec("fixed.exe", show);
    // ok: AIK_c_shell_system_external_input
    ::ShellExecuteA(NULL, operation, "fixed.exe", NULL, NULL, show);
    // ok: AIK_c_shell_system_external_input
    ::execve("/bin/ls", args, nullptr);
    // ok: AIK_c_shell_system_external_input
    ::posix_spawn(&pid, "/bin/ls", nullptr, nullptr, args, nullptr);
}

void unexecuted_sources_ok(int argc, char **argv) {
    char *value = std::getenv("VALUE");
    char copy[256];
    std::strcpy(copy, argv[1]);
    (void)value;
    (void)copy;
}
