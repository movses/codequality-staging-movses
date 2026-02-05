// License: MIT (c) GitLab Inc.

// printf tests
void main(int argc, char **argv) {
  if (argc > 1) {
    // ok: AIK_c_sec_use-printf-fn
    printf("Processing file '%s'\n", argv[1]);
  }
  // ok: AIK_c_sec_use-printf-fnExpand commentComment on lines R6 to R9Resolved
  printf("Writing results to '%s'\n", argv[2]);
}

void printf1(char *user_input) {
  // ok: AIK_c_sec_use-printf-fn
  printf("Hello %s\n", user_input);
}

void printf2(const char *userLogPrefix, int value) {
  char fmt[128];
  snprintf(fmt, sizeof(fmt), "[%s] %%d", userLogPrefix);
  // ruleid: AIK_c_sec_use-printf-fn
  printf(fmt, value);
}

void printf3(int argc, char **argv) {
  char buff[128];
  buff = return_something_user_controlled();
  // ruleid: AIK_c_sec_use-printf-fn
  printf(buff);
}

void printf4(char *buff) {
  const char *fmt = "Hello %s";
  printf(fmt, buff);
}

// sprintf tests
int main(int argc, char **argv) {
  char filePath[128];
  // ok: AIK_c_sec_use-printf-fn (format buffer isn't user controlled)
  sprintf(filePath, "%s/%s\0", argv[1], argv[2]);
}

void sprintf1(char *user_input) {
  char buf[128];
  // ruleid: AIK_c_sec_use-printf-fn
  sprintf(buf, user_input);
}

void sprintf2(char *fmt, int x) {
  char buf[128];
  // ruleid: AIK_c_sec_use-printf-fn
  sprintf(buf, fmt, x);
}

void sprintf5(char *user_input) {
  const char *fmt = "%s";
  char buf[128];
  // ok: fmt is a const char
  sprintf(buf, fmt, user_input);
}

// Can this be traced?
#define FMT "%s"
void sprintf6(char *user_input) {
  char buf[128];
  // ok: FMT is a defined str (currently failing)
  sprintf(buf, FMT, user_input);
}

// vsprintf tests
void vsprintf1(char *user_input, ...) {
  char buf[128];
  va_list args;
  va_start(args, user_input);
  // ruleid: AIK_c_sec_use-printf-fn
  vsprintf(buf, user_input, args);
  va_end(args);
}

void vsprintf2(char *s, ...) {
  char buf[128];
  va_list args;
  va_start(args, s);
  // ok: fmt isn't user controlled
  vsprintf(buf, "%s", args);
  va_end(args);
}
