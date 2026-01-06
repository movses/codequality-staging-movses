#include <cstdio>
#include <cstring>
#include <cstdlib>

#define MAXLEN 1024
typedef char* string;

int main(int argc, char *argv[]) {
    char pathbuf[MAXLEN];

    if (argc < 2) {
        std::fprintf(stderr, "Usage: %s <input_string>\n", argv[0]);
        return 1;
    }

    // ruleid: AIK_cpp_strcpy
    std::strcpy(pathbuf, argv[1]);
    std::printf("Copied string: %s\n", pathbuf);

    return 0;
}

static char *create_name_3(char base, char suffix[]) {
    char pathbuf[MAXLEN];

    // ruleid: AIK_cpp_strcpy
    std::strcpy(pathbuf, &base);
    return nullptr;
}

static char *create_name_3(char *base, char suffix[]) {
    char pathbuf[MAXLEN];

    // ruleid: AIK_cpp_strcpy
    std::strcpy(pathbuf, base);
    return nullptr;
}
