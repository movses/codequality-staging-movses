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
    ::CreateProcessW(nullptr, argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void qualified_create_process_fixed_image_ok(int argc, char **argv) {
    // ok: AIK_c_shell_system_external_input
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

void shell_execute_params_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system_external_input
    ::ShellExecuteA(NULL, "open", "cmd.exe", argv[1], NULL, 1);
    // ruleid: AIK_c_shell_system_external_input
    ::ShellExecuteW(NULL, L"open", L"powershell.exe", argv[1], NULL, 1);
}

void shell_execute_params_fixed_image_ok(int argc, char **argv) {
    // ok: AIK_c_shell_system_external_input
    ::ShellExecuteA(NULL, "open", "fixed.exe", argv[1], NULL, 1);
}

void exec_tainted_vector_bad() {
    pid_t pid;
    char **args = (char **)::getenv("ARGS");
    // ruleid: AIK_c_shell_system_external_input
    ::execv("/bin/sh", args);
    // ruleid: AIK_c_shell_system_external_input
    ::execve("/bin/sh", args, nullptr);
    // ruleid: AIK_c_shell_system_external_input
    ::posix_spawnp(&pid, "bash", nullptr, nullptr, args, nullptr);
}

void exec_tainted_vector_fixed_image_ok() {
    pid_t pid;
    char **args = (char **)::getenv("ARGS");
    // ok: AIK_c_shell_system_external_input
    ::execv("/bin/ls", args);
    // ok: AIK_c_shell_system_external_input
    ::posix_spawnp(&pid, "/bin/ls", nullptr, nullptr, args, nullptr);
}
