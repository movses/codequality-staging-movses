#include <syslog.h>

void syslog_bad_user_fmt(char *user_fmt) {
    // ruleid: AIK_c_format_syslog
    syslog(LOG_ERR, user_fmt);
}

void syslog_bad_fmt_var(const char *fmt, const char *msg) {
    // ruleid: AIK_c_format_syslog
    syslog(LOG_WARNING, fmt, msg);
}

void syslog_bad_argv(int argc, char **argv) {
    // ruleid: AIK_c_format_syslog
    syslog(LOG_INFO, argv[1]);
}

void syslog_bad_buffer(char *buf) {
    // ruleid: AIK_c_format_syslog
    syslog(LOG_DEBUG, buf, 42);
}

void syslog_ok_literal_only(void) {
    // ok: AIK_c_format_syslog
    syslog(LOG_NOTICE, "service started");
}

void syslog_ok_literal_with_args(const char *user_input) {
    // ok: AIK_c_format_syslog
    syslog(LOG_ERR, "failed to process '%s'", user_input);
}

void syslog_ok_literal_multi_args(int code, const char *path) {
    // ok: AIK_c_format_syslog
    syslog(LOG_WARNING, "error %d opening %s", code, path);
}

void syslog_ok_priority_and_literal(void) {
    // ok: AIK_c_format_syslog
    syslog(LOG_INFO | LOG_USER, "heartbeat ok");
}
