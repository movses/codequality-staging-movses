#include <stdlib.h>

int bad_code1() {
    char *var = malloc(sizeof(char) * 10);
    free(var);
    // ruleid: AIK_c_sec_double-free
    free(var);
    return 0;
}

int okay_code1() {
    char *var = malloc(sizeof(char) * 10);
    free(var);
    var = NULL;
    // ok: AIK_c_sec_double-free
    free(var);
    return 0;
}

int okay_code2() {
    char *var = malloc(sizeof(char) * 10);
    free(var);
    var = malloc(sizeof(char) * 10);
    // ok: AIK_c_sec_double-free
    free(var);
    return 0;
}

int okay_code3() {
    char *var = malloc(sizeof(char) * 10);
    if (something) {
        goto fail;
    }
    free(var);
    return 0;
fail:
    // ok: AIK_c_sec_double-free
    free(var);
    return 1;
}

void okay_code4() {
    char *var = malloc(sizeof(char) * 10);
    if (something) {
        goto fail;
    }
    free(var);
    return;
fail:
    // ok: AIK_c_sec_double-free
    free(var);
    return;
}