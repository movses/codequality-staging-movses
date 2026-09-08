#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/random.h>

void bad_urandom() {
    // ruleid: AIK_c_sec_random-fd-exhaustion
    int fd = open("/dev/urandom", O_RDONLY);
    if (fd == -1) {
        perror("open");
        return;
    }
    read(fd, buffer, 10);
    close(fd);
}

void bad_random() {
    // ruleid: AIK_c_sec_random-fd-exhaustion
    int fd = open("/dev/random", O_RDONLY);
    if (fd == -1) {
        perror("open");
        return;
    }
    read(fd, buffer, 10);
    close(fd);
}

// ok: AIK_c_sec_random-fd-exhaustion
void good_random() {
    unsigned char buffer[10];
    getrandom(buffer, sizeof(buffer), 0);
}
