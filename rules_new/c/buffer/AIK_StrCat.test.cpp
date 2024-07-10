#include <iostream>
using namespace std;

int f(char *src) {
  char dest[256];
  // ruleid: AIK_c_StrCat_Strcpy
  StrCat(dest, src); // Sensitive: might overflow
  // ruleid: AIK_c_StrCat_Strcpy
  strcat(dest, src); // Sensitive: might overflow
  return doSomethingWith(dest);
}

int f(char *src) {
  char result[] = "Result: ";
  char *dest = malloc(sizeof(result) + strlen(src)); // Not need of +1 for final 0 because sizeof will already count one 0
  // ok: AIK_c_StrCat_Strcpy
  strcat(dest, src); // Compliant: the buffer size was carefully crafted
  int r = doSomethingWith(dest);
  free(dest);
  return r;
}