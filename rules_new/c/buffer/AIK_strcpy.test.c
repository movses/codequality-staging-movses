#include <stdio.h>
#include <string.h>
#define MAXLEN 1024
typedef char* string;

int main(int argc, char *argv[]) {
    char pathbuf[MAXLEN];

    if (argc < 2) {
        fprintf(stderr, "Usage: %s <input_string>\n", argv[0]);
        return 1;
    }

    // ruleid: AIK_c_Strcpy
    strcpy(pathbuf, argv[1]); 
    printf("Copied string: %s\n", pathbuf);

    return 0;
}

static char *create_name_3(char base, char suffix[])
{
    char pathbuf[MAXLEN];

    // ruleid: AIK_c_Strcpy
    strcpy(pathbuf, base);
    return result;
}

static char *create_name_3(char *base, char suffix[])
{
    char pathbuf[MAXLEN];

    // ruleid: AIK_c_Strcpy
    strcpy(pathbuf, base);
    return result;
}

static char *create_name_3(char base[], char suffix[])
{
    size_t base_len = strlen(base);
    size_t suffix_len = strlen(suffix);
    size_t total_len = base_len + suffix_len + 1;

    char *result = malloc(total_len);
    if (result == NULL)
        return NULL;
    
    // ok: AIK_c_Strcpy
    strcpy(result, base);
    return result;
}

int semver_parse (const char *str, semver_t *ver) {
    int valid, res;
    size_t len;
    char *buf;
    valid = semver_is_valid(str);
    if (!valid) return -1;

    len = strlen(str);
    buf = calloc(len + 1, sizeof(*buf));
    if (buf == NULL) return -1;
    // ok: AIK_c_Strcpy
    strcpy(buf, str);
}

static char *create_name(const char *base, const char *suffix)
{
    size_t base_len = strlen(base);
    size_t suffix_len = strlen(suffix);
    size_t total_len = base_len + suffix_len + 1;

    char *result = malloc(total_len);
    if (result == NULL)
        return NULL;
    
    // ok: AIK_c_Strcpy
    strcpy(result, base);
    return result;
}

static string create_name_2(const char *base, const char *suffix)
{
    size_t base_len = strlen(base);
    size_t suffix_len = strlen(suffix);
    size_t total_len = base_len + suffix_len + 1;

    string result = malloc(total_len);
    if (result == NULL)
        return NULL;
    
    // ok: AIK_c_Strcpy
    strcpy(result, base);
    return result;
}