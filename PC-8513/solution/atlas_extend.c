/* Final atlas level. Fix a nine-vertex parent and form all 512 neighborhoods
   by an exact subset zeta transform of its independent-set contraction terms. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "small_atlas.h"

typedef int32_t Polynomial[11];
static Polynomial *pool;
static uint32_t *slots;
static size_t n_polys, capacity, n_slots;
static const unsigned offsets[]={0,1,2,4,12,76,1100};
static int32_t tiny[33868][7];

static void fail(const char *s) { fprintf(stderr,"%s\n",s);exit(2); }

static uint64_t hash_poly(const int32_t *p) {
    uint64_t x=UINT64_C(1469598103934665603);
    for (int i=1;i<=9;++i) { x^=(uint32_t)p[i];x*=UINT64_C(1099511628211); }
    return x^(x>>31);
}

static void enlarge(void) {
    n_slots=n_slots ? 2*n_slots : 1024;
    free(slots);slots=calloc(n_slots,sizeof(uint32_t));
    if (!slots) fail("polynomial index allocation");
    for (size_t i=0;i<n_polys;++i) {
        size_t h=hash_poly(pool[i]) & (n_slots-1);
        while (slots[h]) h=(h+1)&(n_slots-1);
        slots[h]=i+1;
    }
}

static uint32_t intern_poly(const int32_t *p) {
    if (2*n_polys>=n_slots) enlarge();
    size_t h=hash_poly(p)&(n_slots-1);
    while (slots[h]) {
        uint32_t i=slots[h]-1;
        if (!memcmp(p,pool[i],sizeof(Polynomial))) return i;
        h=(h+1)&(n_slots-1);
    }
    if (n_polys==capacity) {
        capacity=capacity ? 2*capacity : 1024;
        pool=realloc(pool,capacity*sizeof(Polynomial));
        if (!pool) fail("polynomial pool allocation");
    }
    if (n_polys>=UINT32_MAX) fail("polynomial id overflow");
    uint32_t i=n_polys++;
    memcpy(pool[i],p,sizeof(Polynomial));slots[h]=i+1;
    return i;
}

static void visit(int n,const unsigned *rows,int v,int k,unsigned *block,int32_t *counts) {
    if (v==n) {++counts[k];return;}
    for (int i=0;i<k;++i) if (!(block[i]&rows[v])) {
        block[i]|=1u<<v;visit(n,rows,v+1,k,block,counts);block[i]^=1u<<v;
    }
    block[k]=1u<<v;visit(n,rows,v+1,k+1,block,counts);block[k]=0;
}

static void rows_of(uint64_t key,int n,unsigned *rows) {
    memset(rows,0,n*sizeof(unsigned));
    for (int j=1;j<n;++j) for (int i=0;i<j;++i)
        if ((key>>(j*(j-1)/2+i))&1) {rows[j]|=1u<<i;rows[i]|=1u<<j;}
}

static const int32_t *tiny_poly(uint64_t key,int n) {
    int32_t *p=tiny[offsets[n]+key];
    if (p[n]) return p;
    unsigned rows[6],block[6]={0};
    int32_t counts[7]={0},fall[8]={1};
    rows_of(key,n,rows);visit(n,rows,0,0,block,counts);
    for (int k=0;k<=n;++k) {
        for (int i=0;i<=k;++i) p[i]+=fall[i]*counts[k];
        for (int i=k+1;i>0;--i) fall[i]=fall[i-1]-k*fall[i];
        fall[0]*=-k;
    }
    return p;
}

static uint64_t quotient_key(const unsigned *rows,unsigned set,unsigned neighbors) {
    unsigned rep=set & -set;
    unsigned keep=511u & ~(set^rep);
    uint64_t key=0;
    int off=0,nprev=0;
    for (unsigned active=keep;active;active&=active-1) {
        unsigned v=active & -active;
        unsigned row= v==rep ? neighbors : rows[__builtin_ctz(v)];
        if (row&set) row|=rep;
        unsigned low=keep & (v-1);
#ifdef __BMI2__
        uint64_t part=__builtin_ia32_pext_di(row,low);
#else
        uint64_t part=0;
        for (int k=0;low;++k,low&=low-1) part|=(uint64_t)!!(row&(low&-low))<<k;
#endif
        key|=part<<off;off+=nprev++;
    }
    return key;
}

int main(void) {
    if (chrom_atlas_load(".",9)) fail("build levels through nine first");
    const uint64_t *keys=map_atlas_file(".","keys9.bin",274668u*sizeof(uint64_t));
    if (!keys) fail("nine-vertex adjacency file missing");
    FILE *file=fopen("link10.tmp","wb");
    if (!file) fail("open link file");
    for (unsigned h=0;h<274668;++h) {
        Polynomial values[512]={0};
        unsigned rows[9];
        rows_of(keys[h],9,rows);
        const int32_t *parent=poly9+10*h;
        memcpy(values[0]+1,parent,10*sizeof(int32_t));
        for (unsigned s=1;s<512;++s) {
            unsigned nset=__builtin_popcount(s), n=10-nset;
            const int32_t *p=parent;
            if (nset>1) {
                unsigned neighbors=0;
                for (unsigned a=s;a;a&=a-1) neighbors|=rows[__builtin_ctz(a)];
                if (neighbors&s) continue;
                uint64_t key=quotient_key(rows,s,neighbors);
                p=n>=7 ? atlas_polynomial(key,n) : tiny_poly(key,n);
            }
            for (unsigned i=0;i<=n;++i) values[s][i]=(nset&1) ? -p[i] : p[i];
        }
        for (unsigned bit=1;bit<512;bit<<=1) {
            for (unsigned base=0;base<512;base+=bit*2)
                for (unsigned off=0;off<bit;++off)
                    for (int j=0;j<11;++j)
                        values[base+bit+off][j]+=values[base+off][j];
        }
        uint32_t indices[512];
        for (unsigned s=0;s<512;++s) {
            if (values[s][0]!=0 || values[s][10]!=1 ||
                values[s][9]!=-__builtin_popcountll(keys[h])-__builtin_popcount(s)) fail("leading coefficient mismatch");
            indices[s]=intern_poly(values[s]);
        }
        if (fwrite(indices,sizeof(uint32_t),512,file)!=512) fail("write link block");
        if (h%25000==0) {printf("%u %zu\n",h,n_polys);fflush(stdout);}
    }
    if (fclose(file) || rename("link10.tmp","link10.bin")) fail("finish link file");
    FILE *pfile=fopen("poly10.bin","wb");
    if (!pfile || fwrite(pool,sizeof(Polynomial),n_polys,pfile)!=n_polys || fclose(pfile)) fail("write polynomials");
    printf("finished %zu distinct polynomials\n",n_polys);
    return 0;
}
