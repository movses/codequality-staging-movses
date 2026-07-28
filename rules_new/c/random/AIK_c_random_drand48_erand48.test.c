#include <stdlib.h>
#include <string.h>
#include <sys/random.h>


void srand_bad(unsigned int seed) {
    // ruleid: AIK_c_random_drand48_erand48
    srand(seed);
}

void random_bad(void) {
    // ruleid: AIK_c_random_drand48_erand48
    long x = random();
    (void)x;
}

void srandom_bad(unsigned int seed) {
    // ruleid: AIK_c_random_drand48_erand48
    srandom(seed);
}

void setstate_bad(char *state) {
    // ruleid: AIK_c_random_drand48_erand48
    setstate(state);
}

void drand48_bad(void) {
    // ruleid: AIK_c_random_drand48_erand48
    double x = drand48();
    (void)x;
}

void erand48_bad(unsigned short xsubi[3]) {
    // ruleid: AIK_c_random_drand48_erand48
    double x = erand48(xsubi);
    (void)x;
}

void jrand48_bad(unsigned short xsubi[3]) {
    // ruleid: AIK_c_random_drand48_erand48
    long x = jrand48(xsubi);
    (void)x;
}

void lcong48_bad(unsigned short param[7]) {
    // ruleid: AIK_c_random_drand48_erand48
    lcong48(param);
}

void lrand48_bad(void) {
    // ruleid: AIK_c_random_drand48_erand48
    long x = lrand48();
    (void)x;
}

void mrand48_bad(void) {
    // ruleid: AIK_c_random_drand48_erand48
    long x = mrand48();
    (void)x;
}

void nrand48_bad(unsigned short xsubi[3]) {
    // ruleid: AIK_c_random_drand48_erand48
    long x = nrand48(xsubi);
    (void)x;
}

void seed48_bad(unsigned short seed16v[3]) {
    // ruleid: AIK_c_random_drand48_erand48
    seed48(seed16v);
}

void strfry_bad(char *s) {
    // ruleid: AIK_c_random_drand48_erand48
    strfry(s);
}

void g_rand_bad(GRand *rand) {
    // ruleid: AIK_c_random_drand48_erand48
    gboolean b = g_rand_boolean(rand);
    // ruleid: AIK_c_random_drand48_erand48
    gint i = g_rand_int(rand);
    // ruleid: AIK_c_random_drand48_erand48
    gint r = g_rand_int_range(rand, 0, 10);
    // ruleid: AIK_c_random_drand48_erand48
    gdouble d = g_rand_double(rand);
    // ruleid: AIK_c_random_drand48_erand48
    gdouble dr = g_rand_double_range(rand, 0.0, 1.0);
    (void)b;
    (void)i;
    (void)r;
    (void)d;
    (void)dr;
}

void g_random_bad(void) {
    // ruleid: AIK_c_random_drand48_erand48
    gboolean b = g_random_boolean();
    // ruleid: AIK_c_random_drand48_erand48
    gint i = g_random_int();
    // ruleid: AIK_c_random_drand48_erand48
    gint r = g_random_int_range(0, 10);
    // ruleid: AIK_c_random_drand48_erand48
    gdouble d = g_random_double();
    // ruleid: AIK_c_random_drand48_erand48
    gdouble dr = g_random_double_range(0.0, 1.0);
    (void)b;
    (void)i;
    (void)r;
    (void)d;
    (void)dr;
}


void getrandom_ok(void) {
    unsigned char buf[16];
    // ok: AIK_c_random_drand48_erand48
    ssize_t n = getrandom(buf, sizeof(buf), 0);
    (void)n;
}

void arc4random_ok(void) {
    // ok: AIK_c_random_drand48_erand48
    uint32_t x = arc4random();
    // ok: AIK_c_random_drand48_erand48
    uint32_t y = arc4random_uniform(100);
    (void)x;
    (void)y;
}

void rand_bytes_ok(unsigned char *buf, int len) {
    // ok: AIK_c_random_drand48_erand48
    int rc = RAND_bytes(buf, len);
    (void)rc;
}
