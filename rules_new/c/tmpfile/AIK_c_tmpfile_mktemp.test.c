#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {

    char *temp_file = "/tmp/test.XXXXXX";
    // ruleid: AIK_c_tmpfile_mktemp
    mktemp(temp_file);
    printf("File created: %s\n", temp_file);

    // ok: AIK_c_tmpfile_mktemp
    mkstemp(temp_file);
    printf("File created: %s\n", temp_file);

    return 0;
}