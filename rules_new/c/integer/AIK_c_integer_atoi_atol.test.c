#include <stdlib.h>
#include <wchar.h>

void atoi_bad(const char *s) {
    // ruleid: AIK_c_integer_atoi_atol
    int n = atoi(s);
    (void)n;
}

void atol_bad(const char *s) {
    // ruleid: AIK_c_integer_atoi_atol
    long n = atol(s);
    (void)n;
}

void atoll_bad(const char *s) {
    // ruleid: AIK_c_integer_atoi_atol
    long long n = atoll(s);
    (void)n;
}

void wtoi_bad(const wchar_t *s) {
    // ruleid: AIK_c_integer_atoi_atol
    int n = _wtoi(s);
    (void)n;
}

void wtoi64_bad(const wchar_t *s) {
    // ruleid: AIK_c_integer_atoi_atol
    long long n = _wtoi64(s);
    (void)n;
}

void atoi64_bad(const char *s) {
    // ruleid: AIK_c_integer_atoi_atol
    long long n = _atoi64(s);
    (void)n;
}

void wtoi_no_underscore_bad(const wchar_t *s) {
    // ruleid: AIK_c_integer_atoi_atol
    int n = wtoi(s);
    (void)n;
}

void atoi_bad_argv(int argc, char **argv) {
    if (argc < 2) {
        return;
    }
    // ruleid: AIK_c_integer_atoi_atol
    int port = atoi(argv[1]);
    (void)port;
}

void strtol_ok(const char *s) {
    char *end = NULL;
    // ok: AIK_c_integer_atoi_atol
    long n = strtol(s, &end, 10);
    (void)n;
    (void)end;
}

void strtoul_ok(const char *s) {
    char *end = NULL;
    // ok: AIK_c_integer_atoi_atol
    unsigned long n = strtoul(s, &end, 10);
    (void)n;
    (void)end;
}

void strtoll_ok(const char *s) {
    char *end = NULL;
    // ok: AIK_c_integer_atoi_atol
    long long n = strtoll(s, &end, 10);
    (void)n;
    (void)end;
}

void wcstol_ok(const wchar_t *s) {
    wchar_t *end = NULL;
    // ok: AIK_c_integer_atoi_atol
    long n = wcstol(s, &end, 10);
    (void)n;
    (void)end;
}
