#include <stdio.h>
#include <unistd.h>
#include <sys/types.h>
#include <pwd.h>

int main() {
    // ruleid: AIK_c_misc_getlogin
    char *username_bad = getlogin();
    if (username_bad == NULL) {
        perror("getlogin failed");
    } else {
        printf("Current login name: %s\n", username_bad);
    }

    // ok: AIK_c_misc_getlogin
    char *username_good = getpwuid(geteuid())->pw_name;
    if (username_good == NULL) {
        perror("getpwuid failed");
    } else {
        printf("Current login name: %s\n", username_good);
    }

    return 0;
}