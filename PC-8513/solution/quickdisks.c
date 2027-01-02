/* Cheap exact fixed-point proof before the higher-precision disk filter. */
#define disk_batch disk_batch_slow
#include "disks.c"
#undef disk_batch

#if defined(CHROM_SEVENTEEN)
#define QUICK_LIMIT 17
#elif defined(CHROM_LARGER)
#define QUICK_LIMIT 20
#else
#define QUICK_LIMIT 16
#endif

#ifndef QUICK_CENTER
#define QUICK_CENTER 1
#endif
#if QUICK_CENTER != 1 && QUICK_CENTER != 2
#error "common inner disk requires center 1 or 2"
#endif

static uint64_t abs64(int64_t v) {return v<0 ? -(uint64_t)v : (uint64_t)v;}

static int short_square(const Wide *p,int n) {
    /* With 24-bit centers every root-square sum or error below fits in a
       signed 64-bit integer: n<=20 and the incoming error is < max center. */
    Wide entries[MAX_DEG+1];memcpy(entries,p,(n+1)*sizeof(*p));
    Natural maximum=0;
    for (int i=0;i<=n;++i) if (mag(entries[i])>maximum) maximum=mag(entries[i]);
    int shift=bit_length(maximum)-24;
    if (shift<0) shift=0;
    int64_t a[QUICK_LIMIT+1],next[QUICK_LIMIT+1];
    for (int i=0;i<=n;++i) {
        int64_t v=(int64_t)(mag(entries[i])>>shift);
        a[i]=entries[i]<0 ? -v : v;
    }
    uint64_t error=!!shift;
    for (int pass=0;pass<=6;++pass) {
        uint64_t m=0;
        for (int j=0;j<=n;++j) if (abs64(a[j])>m) m=abs64(a[j]);
        if (error>=m) return 0;
        shift=64-__builtin_clzll(m)-24;
        if (shift>0) {
            for (int i=0;i<=n;++i) {
                int64_t v=(int64_t)(abs64(a[i])>>shift);
                a[i]=a[i]<0 ? -v : v;
            }
            uint64_t tail=(UINT64_C(1)<<shift)-1;
            error=(error>>shift)+!!(error&tail)+1;
            m>>=shift;
            if (error>=m) return 0;
        }
        uint64_t sum=0;
        for (int i=0;i<n;++i) sum+=abs64(a[i]);
        if (abs64(a[n])>sum+(n+1)*error) return 1;
        if (pass==6 || abs64(a[0])>abs64(a[n])+2*error) return 0;
        for (int i=0;i<=n;++i) {
            int64_t value=0;
            int start=2*i>n ? 2*i-n : 0;
            for (int j=start;j<i;++j) {
                int64_t prod=a[j]*a[2*i-j];
                value+=(j&1) ? -prod : prod;
            }
            int64_t square=a[i]*a[i];
            next[i]=2*value+((i&1) ? -square : square);
        }
        error=(n+1)*(2*m*error+error*error);
        memcpy(a,next,(n+1)*sizeof(int64_t));
    }
    return 0;
}

static int fit_simple(const int64_t *input,int n,const Wide factors[QUICK_LIMIT+1][QUICK_LIMIT+1]) {
    int64_t a[QUICK_LIMIT+1],b[QUICK_LIMIT+1];
    int zeros=0;
    while (zeros<n && input[zeros]==0) ++zeros;
    int d=n-zeros;memcpy(a,input+zeros,(d+1)*sizeof(*a));
    for (int r=1;r<=4;++r) while (d) {
        b[d-1]=a[d];
        int64_t t;
        for (int i=d-1;i>0;--i) {
            if (__builtin_mul_overflow(b[i],(int64_t)r,&t) || __builtin_add_overflow(a[i],t,b+i-1)) return 0;
        }
        if (__builtin_mul_overflow(b[0],(int64_t)r,&t) || __builtin_add_overflow(a[0],t,&t)) return 0;
        if (t) break;
        --d;memcpy(a,b,(d+1)*sizeof(*a));
    }
    if (!d) return 1;
    for (int t=0;t<QUICK_CENTER;++t)
        for (int j=d-1;j>=0;--j) for (int i=j;i<d;++i)
            if (__builtin_add_overflow(a[i],a[i+1],a+i)) return 0;
    Wide raw[QUICK_LIMIT+1];
    for (int i=0;i<=d;++i) if (__builtin_mul_overflow((Wide)a[i],factors[d][i],raw+i)) return 0;
    return short_square(raw,d);
}

int disk_batch(const int64_t *input,int n,int count,uint8_t *flags) {
    if (n<=0 || n>QUICK_LIMIT || count<0) return disk_batch_slow(input,n,count,flags);
    Wide factors[QUICK_LIMIT+1][QUICK_LIMIT+1];
    int num=25-6*QUICK_CENTER;
    for (int d=0;d<=n;++d) {
        Wide x=1;for (int j=0;j<d;++j) x*=6;
        for (int j=0;j<=d;++j) {factors[d][j]=x;x=x/6*num;}
    }
    int64_t missed[128*(QUICK_LIMIT+1)];int ids[128],used=0;uint8_t slow[128];
    for (int k=0;k<count;++k) {
        const int64_t *p=input+(n+1)*(size_t)k;
        if (p[n]!=1) return 2;
        if (fit_simple(p,n,factors)) flags[k]=0;
        else {memcpy(missed+used*(n+1),p,(n+1)*sizeof(*p));ids[used++]=k;}
        if (used && (used==128 || k==count-1)) {
            int rc=disk_batch_slow(missed,n,used,slow);if (rc) return rc;
            for (int i=0;i<used;++i) flags[ids[i]]=slow[i];
            used=0;
        }
    }
    return 0;
}
