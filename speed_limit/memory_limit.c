// How fast can this machine read memory? Prints the best of plain and ask-early reads, median of 5, in GB/s.
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static char * buf; static size_t part; static int ahead; static volatile uint64_t sink;
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static void * touch(void * a) { memset(buf + (size_t) a * part, 1, part); return NULL; }
static void * reader(void * a) {
    const char * p = buf + (size_t) a * part; uint64_t s[32] = {0};
    for (size_t i = 0; i < part; i += 256) {
        if (ahead) for (int k = 0; k < 256; k += 64) __builtin_prefetch(p + i + k + ahead, 0, 3);
        const uint64_t * q = (const uint64_t *) (p + i);
        for (int k = 0; k < 32; k++) s[k] += q[k];
    }
    uint64_t t = 0; for (int k = 0; k < 32; k++) t += s[k];
    sink += t; return NULL;
}
static double run(int n, void * (*f)(void *)) {
    pthread_t t[256]; double a = now();
    for (int i = 0; i < n; i++) pthread_create(&t[i], NULL, f, (void *) (size_t) i);
    for (int i = 0; i < n; i++) pthread_join(t[i], NULL);
    return (double) part * n / (now() - a) / 1e9;
}
static int cmp(const void * a, const void * b) { double x = *(const double *) a, y = *(const double *) b; return (x > y) - (x < y); }
int main(int c, char ** v) {
    int n = c > 1 ? atoi(v[1]) : 4; part = (((size_t) 1 << 30) / n) & ~(size_t) 4095;
    if (posix_memalign((void **) &buf, 4096, part * n)) return 1;
    run(n, touch); double best = 0;
    for (ahead = 0; ahead <= 2048; ahead += 2048) { double r[5]; for (int i = 0; i < 5; i++) r[i] = run(n, reader); qsort(r, 5, sizeof *r, cmp); if (r[2] > best) best = r[2]; }
    printf("%.2f\n", best);
}
