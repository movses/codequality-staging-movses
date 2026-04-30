#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <string>
#include <vector>
#include <map>

#define MAXLEN 1024
typedef char* string;

extern void* sqlite3_malloc64(size_t);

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

inline bool b3CommandLineArgs::GetCmdLineArgument<char *>(const char *arg_name, char *&val)
{
	std::map<std::string, std::string>::iterator itr;
	if ((itr = pairs.find(arg_name)) != pairs.end())
	{
		std::string s = itr->second;
		val = (char *)malloc(sizeof(char) * (s.length() + 1));
        // ok: AIK_cpp_strcpy
		std::strcpy(val, s.c_str());
    }
}

char *sqlite3_strdup(const char *str) {
	char *result = (char *)sqlite3_malloc64(strlen(str) + 1);
    // ok: AIK_cpp_strcpy
	strcpy(result, str);
}

void NnApiHandler::SetDeviceName(const std::string& name) {
  delete[] nnapi_device_name_;
  nnapi_device_name_ = new char[name.size() + 1];
    // ok: AIK_cpp_strcpy
  std::strcpy(nnapi_device_name_, name.c_str());
}

void push_back(std::vector<char*> &vec, const std::string &str)
{
  if (!str.empty())
  {
    char *val = new char[str.length() + 1];
    // ok: AIK_cpp_strcpy
    std::strcpy(val, str.c_str());
  }
}

void test_strcpy(const char *vm) {
    std::string label = vm[*key].as<std::string>();
    char labelBuf[32];
    // ruleid: AIK_cpp_strcpy
    strcpy(labelBuf, label.c_str());
    std::printf(labelBuf);
    std::printf("\nlabel fingerprint: %lu\n", fingerprintLabel(labelBuf));
}

char *sqlite3_strdup_custom(const char *str) {
    char *result = (char *)sqlite3_malloc64(std::strlen(str) + 1);
    // ok: AIK_cpp_strcpy
    std::strcpy(result, str);
    return result;
}

void push_back_unsafe(const std::string &label) {
    char labelBuf[32];
    // ruleid: AIK_cpp_strcpy
    std::strcpy(labelBuf, label.c_str());
}

void alias_test(const char* input) {
    char* p = new char[std::strlen(input) + 1];
    char* alias = p;
    // ok: AIK_cpp_strcpy
    std::strcpy(alias, input);
}

void pointer_arithmetic_unsafe(const char* input) {
    char buffer[10];
    // ruleid: AIK_cpp_strcpy
    std::strcpy(buffer + 2, input);
}