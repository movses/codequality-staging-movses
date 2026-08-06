#include <stdio.h>

void test() {
    char buffer[10];
    // ruleid: AIK_c_sec_use-gets-fn
    gets(buffer);
}

void test2() {
    char buffer[10];
    // ok: AIK_c_sec_use-gets-fn
    fgets(buffer, sizeof(buffer), stdin);
}

void test3() {
    char buffer[10];
    // ok: AIK_c_sec_use-gets-fn
    gets_s(buffer, sizeof(buffer));
}