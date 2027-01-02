/* Exact chromatic coefficients. Each vertex set is a bit mask on the input labels.
   The small labeled-graph table is a memo only; resetting it changes no result. */
#include <stdint.h>
#include <string.h>
#include <stdlib.h>

#ifdef CHROM_WIDE
#define LIMIT 62
#define EDGE_LIMIT 120
typedef uint64_t Mask;
typedef __int128 Coeff;
#elif defined(CHROM_ORDER_29)
#define LIMIT 29
#define EDGE_LIMIT 58
typedef uint32_t Mask;
typedef int64_t Coeff;
#else
#define LIMIT 26
#define EDGE_LIMIT 56
typedef uint32_t Mask;
typedef int64_t Coeff;
#endif
#define SMALL 6
#define LENGTH (LIMIT + 1)
static Coeff memo[33868][SMALL+1];
static unsigned char known[33868];
static const int offsets[] = {0, 1, 2, 4, 12, 76, 1100};

static int size(Mask s) { return __builtin_popcountll(s); }
static Mask first(Mask s) { return s & -s; }
static int index_of(Mask bit) { return __builtin_ctzll(bit); }

static void add(Coeff *value, Coeff change) {
    if (__builtin_add_overflow(*value,change,value)) abort();
}

static int memo_index(Mask active, const Mask *rows, int n) {
    int key = 0, position = 0;
#ifdef __BMI2__
    int count = 0;
    for (Mask rest=active; rest; rest &= rest-1) {
        Mask v=first(rest), lower=active & (v-1);
        key |= (int)__builtin_ia32_pext_di(rows[index_of(v)],lower) << position;
        position += count++;
    }
#else
    for (Mask cols=active; cols; cols &= cols-1) {
        Mask v = first(cols);
        Mask row = rows[index_of(v)];
        for (Mask prev=active & (v-1); prev; prev &= prev-1) {
            key |= !!(row & first(prev)) << position++;
        }
    }
#endif
    return offsets[n] + key;
}

#ifdef CHROM_CACHE
/* Full labeled keys include the order. Hash collisions only evict entries. */
#define TABLE_BITS 17
typedef struct { uint64_t key; Coeff p[12]; } Entry;
static Entry table[1<<TABLE_BITS];

static uint64_t row_key(Mask active, const Mask *rows, int n) {
    uint64_t result = (uint64_t)1 << (n*(n-1)/2);
    int offset = 0, lower_count = 0;
    for (Mask rest=active; rest; rest &= rest-1) {
        Mask v = first(rest), lower = active & (v-1);
        Mask row = rows[index_of(v)];
#ifdef __BMI2__
        uint64_t packed = __builtin_ia32_pext_di(row,lower);
#else
        uint64_t packed = 0;
        for (int k=0; lower; ++k, lower &= lower-1)
            packed |= (uint64_t)!!(row & first(lower)) << k;
#endif
        result |= packed << offset;
        offset += lower_count++;
    }
    return result;
}
#endif

#ifdef CHROM_ATLAS
#include "small_atlas.h"
#endif

static void chrom(Mask active, const Mask *rows, int n_input, Coeff *out) {
    int n = size(active);
    if (n == 0) { out[0] = 1; return; }
    int cache = -1;
    if (n <= SMALL) {
        cache = memo_index(active,rows,n);
        if (known[cache]) {
            memcpy(out,memo[cache],(n+1)*sizeof(Coeff));
            return;
        }
    }
#ifdef CHROM_CACHE
    uint64_t key = 0;
    Entry *slot = 0;
    if (n > SMALL && n <= 11) {
        key = row_key(active,rows,n);
#ifdef CHROM_ATLAS
        if (atlas7 && n<=(atlas10 ? 10 : 9)) {
            const int32_t *p=atlas_polynomial(key,n);
            for (int i=0;i<=n;++i) out[i]=p[i];
            return;
        }
#endif
        size_t index = (key*UINT64_C(11400714819323198485)) >> (64-TABLE_BITS);
        slot = &table[index];
        if (slot->key == key) {
            memcpy(out,slot->p,(n+1)*sizeof(Coeff));
            return;
        }
    }
#endif
    Mask v = first(active);
    int degree = size(rows[index_of(v)] & active);
    for (Mask remaining=active & ~v; remaining; remaining &= remaining-1) {
        Mask u = first(remaining);
        int d = size(rows[index_of(u)] & active);
        if (d < degree) { v = u; degree = d; }
    }
    Mask neighbors = rows[index_of(v)] & active;
    Mask smaller = active ^ v;
    Coeff term[LENGTH];
    chrom(smaller,rows,n_input,term);
    for (int i=0; i<=n; ++i) {
        out[i] = i ? term[i-1] : 0;
        if (i < n) {
            Coeff change;
            if (__builtin_mul_overflow(term[i],(Coeff)-degree,&change)) abort();
            add(out+i,change);
        }
    }
    for (Mask s=neighbors; s; s=(s-1)&neighbors) {
        Mask rep = first(s);
        if (s == rep) continue;
        Mask union_rows = 0;
        for (Mask vertices=s; vertices; vertices &= vertices-1)
            union_rows |= rows[index_of(first(vertices))];
        if (union_rows & s) continue;
        Mask new_rows[LIMIT];
        memcpy(new_rows,rows,n_input*sizeof(Mask));
        Mask next = (smaller & ~s) | rep;
        union_rows &= next;
        new_rows[index_of(rep)] = union_rows;
        for (Mask touched=union_rows; touched; touched &= touched-1)
            new_rows[index_of(first(touched))] |= rep;
        chrom(next,new_rows,n_input,term);
        int width = size(s);
        for (int i=0; i<=n-width; ++i)
            add(out+i,(width & 1) ? -term[i] : term[i]);
    }
#ifdef CHROM_CACHE
    if (slot) {
        memcpy(slot->p,out,(n+1)*sizeof(Coeff));
        slot->key = key;
    }
#endif
    if (cache >= 0) {
        memcpy(memo[cache],out,(n+1)*sizeof(Coeff));
        known[cache] = 1;
    }
}

/* Consecutive short graph6 records of the same order with a newline after each. */
int chrom_batch(const unsigned char *data, int n, int count, Coeff *out) {
    if (n < 1 || n > LIMIT || count < 0) return 1;
    int length = (n*(n-1)/2+5)/6 + 2;
    for (int k=0; k<count; ++k, data+=length, out+=n+1) {
        if (data[0] != n+63 || data[length-1] != '\n') return 2;
        Mask rows[LIMIT] = {0};
        int pos = 0, m = 0;
        for (int j=1; j<n; ++j) for (int i=0; i<j; ++i,++pos) {
            int code = (int)data[1+pos/6]-63;
            if (code < 0 || code > 63) return 3;
            if ((code << (pos%6)) & 32) {
                rows[i] |= ((Mask)1)<<j;
                rows[j] |= ((Mask)1)<<i;
                ++m;
            }
        }
        if (m > EDGE_LIMIT) return 4;
        chrom((((Mask)1)<<n)-1,rows,n,out);
        if (out[n]!=1 || out[n-1]!=-m) return 5;
    }
    return 0;
}

#ifdef CHROM_WIDE
/* Expose signed 128-bit coefficients as pairs of unsigned 64-bit limbs. */
int chrom_wide(const unsigned char *data, int n, uint64_t *limbs) {
    Coeff p[LENGTH];
    int error = chrom_batch(data,n,1,p);
    if (error) return error;
    for (int i=0; i<=n; ++i) {
        unsigned __int128 x = p[i];
        limbs[2*i] = (uint64_t)x;
        limbs[2*i+1] = (uint64_t)(x>>64);
    }
    return 0;
}
#endif
