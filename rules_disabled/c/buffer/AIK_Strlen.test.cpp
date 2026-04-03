#include <iostream>
using namespace std;

int f(char *src) {
  char dest[256];
  strcpy(dest, "Result: ");
  char dest[256];
  strncpy(dest, src, sizeof dest); // Truncation may happen
  // ruleid: AIK_c_Strlen
  wcslen(dest); // Sensitive: might overflow
  return doSomethingWith(dest);
}

int f(char *src) {
  char dest[256];
  strcpy(dest, "Result: ");
  char dest[256];
  strncpy(dest, src, sizeof dest); // Truncation may happen
  // ok: AIK_c_Strlen
  wcslength(dest); // Sensitive: might overflow
  return doSomethingWith(dest);
}

size_t f(char *src) {
  char dest[256];
  strncpy(dest, src, sizeof dest); // Truncation may happen
  dest[sizeof dest - 1] = 0;
  // ok: AIK_c_Strlen
  return strlen(dest); // Compliant: "dest" is guaranteed to be null-terminated
}

size_t f(char *src) {
  char dest[256];
  strncpy(dest, src, sizeof dest); // Truncation may happen
  dest = 0;
  // ruleid: AIK_c_Strlen
  return strlen(dest); // Compliant: "dest" is guaranteed to be null-terminated
}