/* Exact chromatic polynomials by equality partitions of the active vertices. */
#include <limits.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef QUARTIC_ORDER
#define QUARTIC_ORDER 18
#endif
enum { ORDER = QUARTIC_ORDER, WIDTH = 8, STATES = 4140, COEFFICIENTS = ORDER+1,
       RECORD_LENGTH = (ORDER*(ORDER-1)/2+5)/6+2 };
#ifndef QUARTIC_FRONTIER_CAP
#define QUARTIC_FRONTIER_CAP WIDTH
#endif

typedef uint32_t Mask;
typedef struct { uint8_t label[WIDTH], classes; } Partition;
typedef struct {
    uint16_t base, fresh, old_color[WIDTH];
    uint8_t surviving_colors;
} Projection;
typedef struct { uint64_t coefficient[COEFFICIENTS]; uint32_t stamp; } Vector;

static const int bell[] = {1, 1, 2, 5, 15, 52, 203, 877, 4140};
static Partition patterns[WIDTH+1][STATES];
static int pattern_count[WIDTH+1], completions[WIDTH+1][WIDTH+2];
static uint8_t forbidden[WIDTH+1][STATES][1<<WIDTH];
static Projection *projections[WIDTH+1][1<<WIDTH];
#ifndef QUARTIC_FALLING
static Vector layer[2][STATES];
#endif
static uint32_t generation;
static int initialized;

#ifdef __cplusplus
#define API extern "C"
#else
#define API
#endif
API int quartic_reference_batch(const unsigned char *, int, int, int64_t *);

static int size(Mask s) { return __builtin_popcount(s); }
static Mask first(Mask s) { return s & -s; }
static int index_of(Mask s) { return __builtin_ctz(s); }

static void enumerate(int width, int position, int classes, Partition *p) {
    if (position == width) {
        p->classes = classes;
        patterns[width][pattern_count[width]++] = *p;
        return;
    }
    for (int next = 0; next <= classes; ++next) {
        p->label[position] = next;
        enumerate(width, position+1, classes+(next == classes), p);
    }
}

static void initialize(void) {
    if (initialized) return;
    for (int k = 0; k <= WIDTH+1; ++k) completions[0][k] = 1;
    for (int r = 1; r <= WIDTH; ++r)
        for (int k = 0; k <= WIDTH-r+1; ++k)
            completions[r][k] = k*completions[r-1][k] + completions[r-1][k+1];
    for (int b = 0; b <= WIDTH; ++b) {
        Partition p = {0};
        enumerate(b, 0, 0, &p);
        if (pattern_count[b] != bell[b]) abort();
        for (int j = 0; j < pattern_count[b]; ++j)
            for (Mask s = 1; s < (1u<<b); ++s)
                forbidden[b][j][s] = forbidden[b][j][s^first(s)] |
                                     (1u<<patterns[b][j].label[index_of(s)]);
    }
    initialized = 1;
}

/* Ranks in lexicographic restricted-growth order, after projecting to keep. */
static Projection *projection(int b, Mask keep) {
    if (projections[b][keep]) return projections[b][keep];
    Projection *p = (Projection *)calloc(pattern_count[b], sizeof(*p));
    if (!p) abort();
    int w = size(keep);
    for (int j = 0; j < pattern_count[b]; ++j) {
        int image[WIDTH], k = 0, prefix = 0, base = 0, i = 0;
        for (int a = 0; a < WIDTH; ++a) image[a] = -1;
        for (Mask s = keep; s; s ^= first(s)) {
            int a = patterns[b][j].label[index_of(s)];
            int digit = image[a] < 0 ? k : image[a];
            base += digit*completions[w-i-1][k];
            if (w < WIDTH) prefix += digit*completions[w-i][k];
            if (image[a] < 0) {
                image[a] = k++;
                p[j].surviving_colors |= 1u<<a;
            }
            ++i;
        }
        p[j].base = base;
        if (w < WIDTH) {
            p[j].fresh = prefix+k;
            for (int a = 0; a < patterns[b][j].classes; ++a)
                p[j].old_color[a] = prefix+(image[a] < 0 ? k : image[a]);
        }
    }
    return projections[b][keep] = p;
}

/* A heuristic chooses the order only. evaluate() computes its actual frontiers. */
static int candidate(const Mask *g, int start, int *order, int *cost) {
    Mask remaining = (1u<<ORDER)-1, live = 0;
    int total = 0, width = 0;
    for (int i = 0; i < ORDER; ++i) {
        Mask expiring[ORDER] = {0}, next_live = 0;
        for (Mask s = live; s; s ^= first(s)) {
            Mask future = g[index_of(s)] & remaining;
            if (future && !(future & (future-1))) expiring[index_of(future)] |= first(s);
        }
        int best = INT_MAX, choice = -1;
        for (Mask s = i ? remaining : 1u<<start; s; s ^= first(s)) {
            Mask bit = first(s);
            int v = index_of(bit);
            Mask future = g[v] & remaining, kept = live ^ expiring[v];
            Mask next = kept | (future ? bit : 0);
            int score = 2048*size(next) + 24*size(future) - 45*size(g[v]&kept);
            if (score < best) { best = score; choice = v; next_live = next; }
        }
        order[i] = choice;
        remaining ^= 1u<<choice;
        live = next_live;
        int w = size(live), incidences = 0;
        if (w > WIDTH) return WIDTH+1;
        if (w > width) width = w;
        for (Mask s = live; s; s ^= first(s)) incidences += size(g[index_of(s)] & live);
        total += 8*bell[w]/(4+incidences/2)+1;
    }
    *cost = total;
    return width;
}

static int choose_order(const Mask *g, int cap, int *order) {
    int best = INT_MAX, width = WIDTH+1;
    for (int j = 0; j < 3; ++j) {
        int trial[ORDER], cost = 0;
        int w = candidate(g, ORDER-1-((7*j)%ORDER), trial, &cost);
        if (w <= cap && cost < best) {
            best = cost;
            width = w;
            memcpy(order, trial, sizeof(trial));
        }
    }
    return width;
}

#if defined(QUARTIC_BACKWARD) || defined(QUARTIC_BAGS)
#include "quartic_magnitude_lift.hpp"
#include "quartic_backward.hpp"
#ifdef QUARTIC_BAGS
#include "quartic_small_bags.hpp"
#endif
#elif defined(QUARTIC_FALLING)
#include "quartic_falling.hpp"
#else
static Vector *destination(Vector *plane, int rank, int *ranks, int *count) {
    Vector *v = plane+rank;
    if (v->stamp != generation) {
        v->stamp = generation;
        memset(v->coefficient, 0, sizeof(v->coefficient));
        ranks[(*count)++] = rank;
    }
    return v;
}

static int evaluate(const Mask *g, const int *order, int cap, int64_t *out) {
    if (generation > UINT32_MAX-ORDER) {
        memset(layer, 0, sizeof(layer));
        generation = 0;
    }
    int ranks[2][STATES], live[WIDTH], b = 0, active = 1;
    Mask remaining = (1u<<ORDER)-1;
    memset(layer[0][0].coefficient, 0, sizeof(layer[0][0].coefficient));
    layer[0][0].coefficient[0] = 1;
    ranks[0][0] = 0;
    for (int i = 0; i < ORDER; ++i) {
        int v = order[i], side = i&1, next_count = 0;
        Mask keep = 0, neighbors = 0;
        remaining ^= 1u<<v;
        int fresh = !!(g[v]&remaining);
        for (int j = 0; j < b; ++j) {
            if (g[live[j]]&remaining) keep |= 1u<<j;
            if (g[v]&(1u<<live[j])) neighbors |= 1u<<j;
        }
        if (size(keep)+fresh > cap) return 6;
        const Projection *map = projection(b, keep);
        Vector *next = layer[1-side];
        ++generation;
        for (int h = 0; h < active; ++h) {
            int rank = ranks[side][h];
            Mask bad = forbidden[b][rank][neighbors];
            const Projection *pr = map+rank;
            const uint64_t *src = layer[side][rank].coefficient;
            int d = fresh ? size(pr->surviving_colors|bad) : size(bad);
            int target = fresh ? pr->fresh : pr->base;
            uint64_t *dst = destination(next, target, ranks[1-side], &next_count)->coefficient;
            dst[0] -= (uint64_t)d*src[0];
            for (int k = 1; k <= i; ++k) dst[k] += src[k-1] - (uint64_t)d*src[k];
            dst[i+1] += src[i];
            if (fresh) for (Mask a = pr->surviving_colors & ~bad; a; a ^= first(a)) {
                int old = pr->old_color[index_of(a)];
                dst = destination(next, old, ranks[1-side], &next_count)->coefficient;
                for (int k = 0; k <= i; ++k) dst[k] += src[k];
            }
        }
        int w = 0;
        for (int j = 0; j < b; ++j) if ((keep>>j)&1u) live[w++] = live[j];
        if (fresh) live[w++] = v;
        b = w;
        active = next_count;
    }
    if (active != 1 || ranks[ORDER&1][0] != 0 || b) return 7;
    for (int k = 0; k <= ORDER; ++k) {
        uint64_t u = layer[ORDER&1][0].coefficient[k];
        int negative = (ORDER-k)&1;
        uint64_t magnitude = negative ? 0-u : u;
        if (magnitude > (UINT64_C(1)<<(2*ORDER))) return 8;
        out[k] = negative ? -(int64_t)magnitude : (int64_t)magnitude;
    }
    return 0;
}
#endif

/* Widths above cap return the individually checked top-elimination polynomial. */
API int quartic_partition_batch(const unsigned char *raw, int n, int count, int cap,
                            int64_t *out, uint8_t *widths) {
    if (n != ORDER || count < 0 || cap < 0 || cap > WIDTH) return 1;
    initialize();
    for (int i = 0; i < count; ++i, raw += RECORD_LENGTH, out += COEFFICIENTS) {
        if (raw[0] != 63+ORDER || raw[RECORD_LENGTH-1] != '\n') return 2;
        Mask g[ORDER] = {0};
        int m = 0, pos = 0, order[ORDER];
        for (int v = 1; v < ORDER; ++v) for (int u = 0; u < v; ++u, ++pos) {
            unsigned value = (unsigned)raw[1+pos/6]-63;
            if (value > 63) return 3;
            if (value & (32u>>(pos%6))) { g[u] |= 1u<<v; g[v] |= 1u<<u; ++m; }
        }
        for (int v = 0; v < ORDER; ++v) if (size(g[v]) > 4) return 4;
#ifdef QUARTIC_BAGS
        int w = quartic_bags::choose(g, cap, order);
#elif defined(QUARTIC_BACKWARD_OPT)
        int w = backward::choose(g, cap, order);
#else
        int w = choose_order(g, cap, order);
#endif
        if (widths) widths[i] = w;
        int rc = w <= cap ? evaluate(g, order, cap, out)
                          : quartic_reference_batch(raw, n, 1, out);
#if defined(QUARTIC_BAGS) || defined(QUARTIC_BACKWARD_MOD32)
        if (rc == 6) rc = quartic_reference_batch(raw, n, 1, out);
#endif
        if (rc) return rc;
        if (out[n] != 1 || out[n-1] != -m) return 5;
    }
    return 0;
}

API int chrom_batch(const unsigned char *raw, int n, int count, int64_t *out) {
    if (n != ORDER) return quartic_reference_batch(raw, n, count, out);
    return quartic_partition_batch(raw, n, count, QUARTIC_FRONTIER_CAP, out, NULL);
}
