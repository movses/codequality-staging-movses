#include <stdio.h>
#include <stdlib.h>
#include <string.h>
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

void createprocess_argv_bad(int argc, char **argv) {
    // ruleid: AIK_c_shell_system
    CreateProcess(argv[1], NULL, NULL, NULL, 0, 0, NULL, NULL, NULL, NULL);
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
    // ruleid: AIK_c_shell_system
    char *cmd = strdup(argv[1]);
    // ruleid: AIK_c_shell_system
    system(cmd);
}

void system_strndup_getenv_bad(void) {
    char *file = getenv("FILE");
    // ruleid: AIK_c_shell_system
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
