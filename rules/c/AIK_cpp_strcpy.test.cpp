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

char* fs_merge(const char* left, const char* right) {
    if (!left || !right) return nullptr;

    size_t l_len = std::strlen(left);
    size_t r_len = std::strlen(right);

    if (r_len && right[0] == '/') {
        return ::strdup(right);
    }

    bool slash = (l_len && left[l_len - 1] == '/');
    size_t size = l_len + r_len + (slash ? 0 : 1) + 1;

    char* out = (char*)std::malloc(size);
    if (!out) return nullptr;

    // ok: AIK_cpp_strcpy
    std::strcpy(out, left);

    if (!slash) {
        out[l_len] = '/';
        // ok: AIK_cpp_strcpy
        std::strcpy(out + l_len + 1, right);
    }
}


char* text_swap(const char* input, const char* needle, const char* replacement) {
    if (!input || !needle || !replacement) return nullptr;

    size_t in_len = std::strlen(input);
    size_t needle_len = std::strlen(needle);

    if (needle_len == 0) {
        char* copy = (char*)std::malloc(in_len + 1);
        // ok: AIK_cpp_strcpy
        if (copy) std::strcpy(copy, input);
    }
}


inline char* clone_cstr(const char* src) {
    // ok: AIK_cpp_strcpy
    return std::strcpy(
        new char[std::strlen(src) + 1],
        src
    );
}


inline std::size_t buffer_copy(
    char* dst,
    std::size_t capacity,
    const char* src
) {
    if (std::strlen(src) + 1 > capacity)
        return 42;
    
    // ok: AIK_cpp_strcpy
    std::strcpy(dst, src);
}
