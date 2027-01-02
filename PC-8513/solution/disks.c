/* Rigorous short-integer filter for Schur reduction. Returning 0 means only
   that this filter did not prove containment. Caller then uses big integers. */
#include <stdint.h>
#include <string.h>
#include <stdlib.h>

typedef __int128 Wide;
typedef unsigned __int128 Natural;
#if !defined(MAX_DEG)
#if defined(CHROM_ORDER_30)
#define MAX_DEG 30
#elif defined(CHROM_ORDER_29)
#define MAX_DEG 29
#else
#define MAX_DEG 26
#endif
#endif

static Natural mag(Wide a) {
    return a < 0 ? -(Natural)a : (Natural)a;
}

static int bit_length(Natural a) {
    uint64_t hi = a >> 64, lo = a;
    return hi ? 128-__builtin_clzll(hi) : (lo ? 64-__builtin_clzll(lo) : 0);
}

/* Divide every center and the common absolute error by the same power of 2.
   Truncating the centers adds at most one unit to the new error. */
static int normalize(Wide *a, int n, Natural *error, Natural *maximum) {
    Natural largest = 0;
    for (int i=0; i<=n; ++i)
        if (mag(a[i]) > largest) largest = mag(a[i]);
    if (*error >= largest) return 0;
    int shift = bit_length(largest)-50;
    if (shift > 0) {
        for (int i=0; i<=n; ++i) {
            Wide value = (Wide)(mag(a[i]) >> shift);
            a[i] = a[i] < 0 ? -value : value;
        }
        Natural tail = (((Natural)1)<<shift)-1;
        *error = (*error >> shift) + !!(*error & tail) + 1;
        largest >>= shift;
    }
    *maximum = largest;
    return *error < largest;
}

/* The coefficients of p(sqrt(z)) p(-sqrt(z)) are signed integer sums.
   Its roots are squared; dominance of the leading coefficient on |z|=1
   therefore certifies the original disk. Every product uses the same
   absolute coefficient error bound. */
static int graeffe(Wide *a, int n) {
    Wide next[MAX_DEG+1];
    Natural error = 0, maximum;
    for (int pass=0; pass<=6; ++pass) {
        if (!normalize(a,n,&error,&maximum)) return 0;
        Natural tail = 0;
        for (int i=0; i<n; ++i) tail += mag(a[i]);
        if (mag(a[n]) > tail + (n+1)*error) return 1;
        if (pass == 6 || mag(a[0]) > mag(a[n])+2*error) return 0;
        for (int i=0; i<=n; ++i) {
            Wide even = 0, odd = 0;
            int start = 2*i>n ? 2*i-n : 0;
            for (int j=start; j<i; ++j) {
                Wide product = (Wide)(int64_t)a[j]*(int64_t)a[2*i-j];
                if (j&1) odd += product;
                else even += product;
            }
            Wide diagonal = (Wide)(int64_t)a[i]*(int64_t)a[i];
            next[i] = 2*(even-odd) + ((i&1) ? -diagonal : diagonal);
        }
        error = (n+1)*(2*maximum*error + error*error);
        memcpy(a,next,(n+1)*sizeof(Wide));
    }
    return 0;
}

static int contained(const Wide *p, int n, int center, const Wide *scales) {
    if (n == 0) return 1;
    Wide a[MAX_DEG+1], next[MAX_DEG+1];
    memcpy(a,p,(n+1)*sizeof(Wide));
    for (int step=0; step<center; ++step) {
        for (int j=n-1; j>=0; --j)
            for (int i=j; i<n; ++i)
                if (__builtin_add_overflow(a[i],a[i+1],a+i)) return 0;
    }
    for (int i=0; i<=n; ++i)
        if (__builtin_mul_overflow(a[i],scales[i],a+i)) return 0;
    Wide saved[MAX_DEG+1];
    memcpy(saved,a,(n+1)*sizeof(Wide));
    if (graeffe(saved,n)) return 1;
    Natural error = 0, maximum;
    for (int d=n; d>0; --d) {
        if (!normalize(a,d,&error,&maximum)) return 0;
        if (mag(a[d]) <= mag(a[0])+2*error) return 0;
        for (int i=0; i<d; ++i)
            next[i] = (Wide)(int64_t)a[d]*(int64_t)a[i+1] - (Wide)(int64_t)a[0]*(int64_t)a[d-i-1];
        /* Each of two products has error at most 2*maximum*error+error^2. */
        error = 4*maximum*error + 2*error*error;
        memcpy(a,next,d*sizeof(Wide));
    }
    return 1;
}

/* We strip exact zeros at 0,1,2,3,4, all strictly in both test disks. */
static int strip(Wide *a, int n) {
    Wide quotient[MAX_DEG+1];
    for (int r=0; r<=4; ++r) {
        while (n>0) {
            quotient[n-1] = a[n];
            for (int i=n-1; i>0; --i) {
                Wide product;
                if (__builtin_mul_overflow((Wide)r,quotient[i],&product) ||
                    __builtin_add_overflow(a[i],product,quotient+i-1)) return -1;
            }
            Wide value;
            if (__builtin_mul_overflow((Wide)r,quotient[0],&value) ||
                __builtin_add_overflow(a[0],value,&value)) return -1;
            if (value != 0) break;
            memcpy(a,quotient,n*sizeof(Wide));
            --n;
        }
    }
    return n;
}

int disk_batch(const int64_t *input, int n, int count, uint8_t *flags) {
    if (n<1 || n>MAX_DEG || count<0) return 1;
    Wide scales[3][MAX_DEG+1][MAX_DEG+1];
    for (int c=0; c<3; ++c) {
        int num = c == 2 ? 13 : 25;
        int den = c == 1 ? 7 : 6;
        for (int d=0; d<=n; ++d) {
            Wide *s = scales[c][d];
            s[0] = 1;
            for (int i=0; i<d; ++i) s[0] *= den;
            for (int i=1; i<=d; ++i) {
                if (__builtin_mul_overflow(s[i-1]/den,(Wide)num,s+i)) {
                    s[0]=0;
                    break;
                }
            }
        }
    }
    for (int k=0; k<count; ++k, input+=n+1) {
        Wide a[MAX_DEG+1];
        for (int i=0; i<=n; ++i) a[i] = input[i];
        if (a[n] != 1) return 2;
        int d = strip(a,n);
        if (d < 0) { flags[k] = 3; continue; }
        flags[k] = 0;
        /* |z-2| < 13/6 implies both target comparisons. */
        if (scales[2][d][0] && contained(a,d,2,scales[2][d])) continue;
        for (int c=0; c<2; ++c)
            if (!scales[c][d][0] || !contained(a,d,c,scales[c][d])) flags[k] |= 1<<c;
    }
    return 0;
}
