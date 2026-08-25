#include <stdio.h>
#include <stdlib.h>
#include <stdarg.h>
#include <string.h>
#include <wchar.h>
#include <unistd.h>
#include <spawn.h>

void system_argv_bad(int argc, char **argv) {
    if (argc < 2) {
        return;
    }
    // ruleid: AIK_c_shell_system
    system(argv[1]);
}

void system_getenv_bad(void) {
    char *cmd = getenv("CMD");
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void popen_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    popen(argv[1], "r");
}

void _popen_getenv_bad(void) {
    char *cmd = getenv("CMD");
    // ruleid: AIK_c_shell_system
    _popen(cmd, "r");
}

void _wsystem_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    _wsystem(argv[1]);
}

void winexec_getenv_bad(void) {
    char *cmd = getenv("WIN_CMD");
    // ruleid: AIK_c_shell_system
    WinExec(cmd, 1);
}

void shellexecute_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    ShellExecute(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecute_show_ok(int show) {
    // ok: AIK_c_shell_system
    ShellExecute(NULL, "open", "fixed.exe", NULL, NULL, show);
}

void g_spawn_getenv_bad(void) {
    char *cmd = getenv("GCMD");
    // ruleid: AIK_c_shell_system
    g_spawn_command_line_sync(cmd, NULL, NULL, NULL, NULL);
}

void execv_argv_bad(int argc, char **argv) {
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_system
    execv(argv[1], args);
}

void execve_getenv_bad(void) {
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

void posix_spawn_argv_bad(int argc, char **argv) {
    pid_t pid;
    char *args[] = { argv[1], NULL };
    // ruleid: AIK_c_shell_system
    posix_spawn(&pid, argv[1], NULL, NULL, args, NULL);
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


void createprocessw_getenv_bad(void) {
    char *cmd = getenv("WCMD");
    // ruleid: AIK_c_shell_system
    CreateProcessW(cmd, NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
}

void system_ok_literal(void) {
    // ok: AIK_c_shell_system
    system("ls -la");
}

void popen_ok_literal(void) {
    // ok: AIK_c_shell_system
    FILE *fp = popen("cat /etc/hosts", "r");
    if (fp) {
        pclose(fp);
    }
}

void execv_ok_literal(void) {
    char *args[] = { "/bin/ls", "-l", NULL };
    // ok: AIK_c_shell_system
    execv("/bin/ls", args);
}

void execvp_ok_literal(void) {
    char *args[] = { "ls", "-l", NULL };
    // ok: AIK_c_shell_system
    execvp("ls", args);
}

void getenv_ok_not_command(void) {
    // ok: AIK_c_shell_system
    char *home = getenv("HOME");
    (void)home;
}


void system_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    if (argc < 2) {
        return;
    }
    // ruleid: AIK_c_shell_system
    snprintf(cmd, sizeof(cmd), "ls %s", argv[1]);
    system(cmd);
}

void system_sprintf_getenv_bad(void) {
    char cmd[256];
    char *file = getenv("FILE");
    // ruleid: AIK_c_shell_system
    sprintf(cmd, "cat %s", file);
    system(cmd);
}

void popen_snprintf_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    snprintf(cmd, sizeof(cmd), "%s %s %s > %s", "dtc", argv[1], argv[2], argv[3]);
    popen(cmd, "r");
}

void system_strcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    strcpy(cmd, argv[1]);
    system(cmd);
}

void system_strncpy_getenv_bad(void) {
    char cmd[256];
    char *file = getenv("FILE");
    // ruleid: AIK_c_shell_system
    strncpy(cmd, file, sizeof(cmd) - 1);
    system(cmd);
}

void system_strcat_argv_bad(int argc, char **argv) {
    char cmd[256] = "ls ";
    // ruleid: AIK_c_shell_system
    strcat(cmd, argv[1]);
    system(cmd);
}

void system_strncat_argv_bad(int argc, char **argv) {
    char cmd[256] = "cat ";
    // ruleid: AIK_c_shell_system
    strncat(cmd, argv[1], 100);
    system(cmd);
}

void system_memcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    memcpy(cmd, argv[1], 64);
    system(cmd);
}

void system_strdup_argv_bad(int argc, char **argv) {
    char *cmd = strdup(argv[1]);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_strndup_getenv_bad(void) {
    char *file = getenv("FILE");
    char *cmd = strndup(file, 128);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void popen_strcpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    strcpy(cmd, argv[1]);
    popen(cmd, "r");
}

void system_strcpy_ok_literal(void) {
    char cmd[256];
    // ok: AIK_c_shell_system
    strcpy(cmd, "ls -la");
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_strcat_ok_literal(void) {
    char cmd[256] = "echo ";
    // ok: AIK_c_shell_system
    strcat(cmd, "hello");
    // ok: AIK_c_shell_system
    system(cmd);
}

struct image_tool_params {
    char *imagefile;
    char *datafile;
    char *dtc;
    char *cmdname;
};

#define MKIMAGE_MAX_TMPFILE_LEN 256
#define MKIMAGE_MAX_DTC_CMDLINE_LEN 512
#define MKIMAGE_TMPFILE_SUFFIX ".tmp"
#define MKIMAGE_DTC "dtc"

static int fit_handle_file(struct image_tool_params *params)
{
    char tmpfile[MKIMAGE_MAX_TMPFILE_LEN];
    char cmd[MKIMAGE_MAX_DTC_CMDLINE_LEN];

    sprintf(tmpfile, "%s%s", params->imagefile, MKIMAGE_TMPFILE_SUFFIX);

    snprintf(cmd, sizeof(cmd), "%s %s -o %s %s",
         // ruleid: AIK_c_shell_system
         MKIMAGE_DTC, params->dtc, tmpfile, params->datafile);
    system(cmd);
    return 0;
}

void fit_handle_file_cp_branch(struct image_tool_params *params)
{
    char tmpfile[MKIMAGE_MAX_TMPFILE_LEN];
    char cmd[MKIMAGE_MAX_DTC_CMDLINE_LEN];

    sprintf(tmpfile, "%s%s", params->imagefile, MKIMAGE_TMPFILE_SUFFIX);
    // ruleid: AIK_c_shell_system
    snprintf(cmd, sizeof(cmd), "cp \"%s\" \"%s\"", params->imagefile, tmpfile);
    system(cmd);
}

void system_param_cmd_bad(char *cmd) {
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_fgets_bad(void) {
    char buf[256];
    fgets(buf, sizeof(buf), stdin);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_scanf_bad(void) {
    char buf[256];
    scanf("%255s", buf);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_fscanf_bad(FILE *fp) {
    char buf[256];
    fscanf(fp, "%255s", buf);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_scanf_second_dest_bad(void) {
    char verb[64];
    char cmd[256];
    scanf("%63s %255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_fscanf_second_dest_bad(FILE *fp) {
    char verb[64];
    char cmd[256];
    fscanf(fp, "%63s %255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_sscanf_argv_bad(int argc, char **argv) {
    char cmd[256];
    sscanf(argv[1], "%255s", cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_sscanf_param_bad(char *line) {
    char cmd[256];
    sscanf(line, "%255s", cmd);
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

void popen_sscanf_getenv_bad(void) {
    char cmd[256];
    sscanf(getenv("REQUEST"), "%255s", cmd);
    // ruleid: AIK_c_shell_system
    popen(cmd, "r");
}

void system_sscanf_s_argv_bad(int argc, char **argv) {
    char cmd[256];
    sscanf_s(argv[1], "%255s", cmd, sizeof(cmd));
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_swscanf_param_bad(wchar_t *line) {
    wchar_t cmd[256];
    swscanf(line, L"%255ls", cmd);
    // ruleid: AIK_c_shell_system
    _wsystem(cmd);
}

void system_sscanf_literal_ok(void) {
    char cmd[256];
    sscanf("ls -la", "%255s", cmd);
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_scanf_extra_arg_ok(void) {
    char verb[64];
    char cmd[256];
    scanf("%63s", verb, cmd);
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_fscanf_extra_arg_ok(FILE *fp) {
    char verb[64];
    char cmd[256];
    fscanf(fp, "%63s", verb, cmd);
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_sscanf_extra_arg_ok(int argc, char **argv) {
    char verb[64];
    char cmd[256];
    sscanf(argv[1], "%63s", verb, cmd);
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_scanf_suppressed_conversion_ok(void) {
    char verb[64];
    char cmd[256];
    scanf("%*d %63s", verb, cmd);
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_scanf_escaped_percent_ok(void) {
    char verb[64];
    char cmd[256];
    scanf("100%% %63s", verb, cmd);
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_scanf_suppressed_plus_two_bad(void) {
    char verb[64];
    char cmd[256];
    scanf("%*d %63s %255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_sscanf_escaped_percent_two_conversions_bad(int argc, char **argv) {
    char verb[64];
    char cmd[256];
    sscanf(argv[1], "100%% %63s %255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_scanf_octal_percent_escape_bad(void) {
    char verb[64];
    char cmd[256];
    scanf("\04563s \045255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_sscanf_hex_percent_escape_bad(char *line) {
    char verb[64];
    char cmd[256];
    sscanf(line, "\x25s \x25s", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_fscanf_octal_percent_escape_bad(FILE *fp) {
    char verb[64];
    char cmd[256];
    fscanf(fp, "\04563s \045255s", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

// A numeric escape can decode to a percent, so the conversions in this format
// cannot be counted from its source spelling and the destination is treated as
// written. Here the decoded format is "%63s", which never fills cmd.
void system_scanf_octal_percent_escape_single_conversion_ok(void) {
    char verb[64];
    char cmd[256];
    scanf("\04563s", verb, cmd);
    // todook: AIK_c_shell_system
    system(cmd);
}

void system_scanf_newline_escape_ok(void) {
    char verb[64];
    char cmd[256];
    scanf("%63s\n", verb, cmd);
    // ok: AIK_c_shell_system
    system(cmd);
}

void system_scanf_newline_escape_second_dest_bad(void) {
    char verb[64];
    char cmd[256];
    scanf("%63s %255s\n", verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_sscanf_dynamic_format_bad(char *line, const char *fmt) {
    int n;
    char cmd[256];
    sscanf(line, fmt, &n, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_scanf_dynamic_format_bad(const char *fmt) {
    char verb[64];
    char cmd[256];
    scanf(fmt, verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_fscanf_dynamic_format_bad(FILE *fp, const char *fmt) {
    char verb[64];
    char cmd[256];
    fscanf(fp, fmt, verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_sscanf_built_format_bad(char *line, int width) {
    char fmt[32];
    int n;
    char cmd[256];
    snprintf(fmt, sizeof(fmt), "%%d %%%ds", width);
    sscanf(line, fmt, &n, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_swscanf_wide_extra_arg_ok(wchar_t *line) {
    wchar_t verb[64];
    wchar_t cmd[256];
    swscanf(line, L"%63ls", verb, cmd);
    // ok: AIK_c_shell_system
    _wsystem(cmd);
}

void system_swscanf_wide_second_dest_bad(wchar_t *line) {
    wchar_t verb[64];
    wchar_t cmd[256];
    swscanf(line, L"%63ls %255ls", verb, cmd);
    // ruleid: AIK_c_shell_system
    _wsystem(cmd);
}

void system_scanf_third_dest_bad(void) {
    int n;
    char verb[64];
    char cmd[256];
    scanf("%d %63s %255s", &n, verb, cmd);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_fread_bad(void) {
    char buf[256];
    fread(buf, 1, sizeof(buf) - 1, stdin);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_gets_bad(void) {
    char buf[256];
    gets(buf);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_recv_bad(int sock) {
    char buf[256];
    recv(sock, buf, sizeof(buf) - 1, 0);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void system_read_bad(int fd) {
    char buf[256];
    read(fd, buf, sizeof(buf) - 1);
    // ruleid: AIK_c_shell_system
    system(buf);
}

void winexec_show_ok(int show) {
    // ok: AIK_c_shell_system
    WinExec("fixed.exe", show);
}

void popen_mode_ok(char *mode) {
    // ok: AIK_c_shell_system
    popen("ls -la", mode);
}

void shellexecute_non_path_ok(char *operation, char *params, char *dir) {
    // ok: AIK_c_shell_system
    ShellExecute(NULL, operation, "fixed.exe", params, dir, 1);
}

void shellexecutea_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    ShellExecuteA(NULL, "open", argv[1], NULL, NULL, 1);
}

void shellexecutea_getenv_bad(void) {
    char *path = getenv("EXE");
    // ruleid: AIK_c_shell_system
    ShellExecuteA(NULL, "open", path, NULL, NULL, 1);
}

void shellexecutew_param_bad(wchar_t *path) {
    // ruleid: AIK_c_shell_system
    ShellExecuteW(NULL, L"open", path, NULL, NULL, 1);
}

void shellexecutea_show_ok(int show) {
    // ok: AIK_c_shell_system
    ShellExecuteA(NULL, "open", "fixed.exe", NULL, NULL, show);
}

void shellexecutew_non_path_ok(wchar_t *operation, wchar_t *params, wchar_t *dir) {
    // ok: AIK_c_shell_system
    ShellExecuteW(NULL, operation, L"fixed.exe", params, dir, 1);
}

void execve_non_path_ok(char **args, char **envp) {
    // ok: AIK_c_shell_system
    execve("/bin/ls", args, envp);
}

void createprocessa_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    CreateProcessA(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);

    // ruleid: AIK_c_shell_system
    CreateProcessA("proc.exe", argv[1], NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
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

void createprocessw_non_path_ok(int inherit, unsigned flags, void *env, char *cwd,
                                void *startup, void *info) {
    // ok: AIK_c_shell_system
    CreateProcessW("proc.exe", NULL, NULL, NULL, inherit, flags, env, cwd, startup, info);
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

void system_strlcat_argv_bad(int argc, char **argv) {
    char cmd[256] = "ls ";
    // ruleid: AIK_c_shell_system
    strlcat(cmd, argv[1], sizeof(cmd));
    system(cmd);
}

void system_memmove_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    memmove(cmd, argv[1], 64);
    system(cmd);
}

void system_vsnprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    // ruleid: AIK_c_shell_system
    vsnprintf(cmd, sizeof(cmd), fmt, ap);
    system(cmd);
    va_end(ap);
}

void system_vsprintf_fmt_bad(char *fmt, ...) {
    char cmd[256];
    va_list ap;
    va_start(ap, fmt);
    // ruleid: AIK_c_shell_system
    vsprintf(cmd, fmt, ap);
    system(cmd);
    va_end(ap);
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

void popen_strncpy_argv_bad(int argc, char **argv) {
    char cmd[256];
    // ruleid: AIK_c_shell_system
    strncpy(cmd, argv[1], sizeof(cmd) - 1);
    popen(cmd, "r");
}

void popen_strcat_argv_bad(int argc, char **argv) {
    char cmd[256] = "ls ";
    // ruleid: AIK_c_shell_system
    strcat(cmd, argv[1]);
    popen(cmd, "r");
}

void popen_strncat_argv_bad(int argc, char **argv) {
    char cmd[256] = "cat ";
    // ruleid: AIK_c_shell_system
    strncat(cmd, argv[1], 100);
    popen(cmd, "r");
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
