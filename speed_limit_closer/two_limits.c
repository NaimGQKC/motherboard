// For each inner loop: how fast does it chew through weights when they are already close by (maths limit),
// and when they must come from main memory? Prints one JSON object per line, GB of weights per second.
#include <dlfcn.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef void (*gemv_t)(int, float *, size_t, const void *, const void *, int, int);
typedef struct { const char * name; int cols, block, weights, yblock; } loop_t;
static const loop_t loops[] = {
#if defined(__aarch64__)
    {"ggml_gemv_q4_0_4x8_q8_0", 4, 72, 32, 34}, {"ggml_gemv_q4_0_4x4_q8_0", 4, 72, 32, 34}, {"ggml_gemv_q8_0_4x8_q8_0", 4, 136, 32, 34}, {"ggml_gemv_q8_0_4x4_q8_0", 4, 136, 32, 34},
    {"ggml_gemv_q4_K_8x8_q8_K", 8, 1152, 256, 292}, {"ggml_gemv_q4_K_8x4_q8_K", 8, 1152, 256, 292}, {"ggml_gemv_q6_K_8x8_q8_K", 8, 1680, 256, 292}, {"ggml_gemv_q6_K_8x4_q8_K", 8, 1680, 256, 292},
#else
    {"ggml_gemv_q4_0_8x8_q8_0", 8, 144, 32, 34}, {"ggml_gemv_q4_K_8x8_q8_K", 8, 1152, 256, 292},
#endif
};
enum { N = 2048 };
static const loop_t * L; static gemv_t fn; static char * w; static size_t bytes, reps;
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static void * work(void * a) {
    const int nb = N / L->weights; const size_t group = (size_t) nb * L->block; const int per = 8; // groups per call
    char * y = calloc(nb, L->yblock); float out[8 * 8];
    for (int b = 0; b < nb; b++) { if (L->weights == 256) { float d = 1e-3f; memcpy(y + b * L->yblock, &d, 4); } else { uint16_t h = 0x1400; memcpy(y + b * L->yblock, &h, 2); } memset(y + b * L->yblock + (L->weights == 256 ? 4 : 2), 3, L->weights); }
    char * p = w + (size_t) a * bytes;
    for (size_t r = 0; r < reps; r++) for (size_t o = 0; o + per * group <= bytes; o += per * group) fn(N, out, 0, p + o, y, 1, L->cols * per);
    free(y); return NULL;
}
static double speed(int threads) {
    double r[5];
    for (int i = 0; i < 5; i++) { pthread_t t[64]; double a = now(); for (int k = 0; k < threads; k++) pthread_create(&t[k], 0, work, (void *) (size_t) k); for (int k = 0; k < threads; k++) pthread_join(t[k], 0); r[i] = now() - a; }
    for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) if (r[j] < r[i]) { double q = r[i]; r[i] = r[j]; r[j] = q; }
    const size_t per = 8 * (size_t) (N / L->weights) * L->block; return (double) (bytes / per * per) * reps * threads / r[2] / 1e9;
}
int main(int c, char ** v) {
    void * h = dlopen(v[1], RTLD_NOW); if (!h) { fprintf(stderr, "%s\n", dlerror()); return 1; }
    void (*init)(void) = (void (*)(void)) dlsym(h, "ggml_cpu_init"); if (init) init();
    const int T = c > 2 ? atoi(v[2]) : 4; const size_t big = (size_t) 192 << 20;
    if (posix_memalign((void **) &w, 4096, big * T)) return 1;
    memset(w, 0x3c, big * T);
    for (size_t i = 0; i < sizeof loops / sizeof *loops; i++) {
        L = &loops[i]; fn = (gemv_t) dlsym(h, L->name); if (!fn) continue;
        const size_t call = 8 * (size_t) (N / L->weights) * L->block; // smallest unit: about 37 to 110 KB
        bytes = call; reps = ((size_t) 256 << 20) / call; double near1 = speed(1);
        bytes = big; reps = 1; double far1 = speed(1), farT = speed(T);
        printf("{\"loop\":\"%s\",\"near_1core\":%.1f,\"memory_1core\":%.1f,\"memory_all\":%.1f}\n", L->name + 10, near1, far1, farT); fflush(stdout);
    }
}
