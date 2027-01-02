/* Construct small-graph lookup tables by exhaustive adjoining of one vertex.
   Every stored canonical key is formed by explicitly permuting the input.
   Run the program in an empty, writable atlas directory. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "nauty.h"

#define NMAX 9
#define ID_BITS 20
#define ID_MASK ((1u<<ID_BITS)-1)
typedef uint64_t Code;

typedef struct {
    Code *keys;
    uint32_t *slots;
    size_t count, capacity, table_size;
} Catalog;

static Code *links[NMAX+1];

static void fail(const char *s) { fprintf(stderr,"%s\n",s); exit(2); }

static void save(const char *name,const void *data,size_t size,size_t count) {
    FILE *f=fopen(name,"wb");
    if (!f || fwrite(data,size,count,f)!=count || fclose(f)) fail("table write failed");
}

static size_t hash_code(Code x) {
    x ^= x>>30; x*=UINT64_C(0xbf58476d1ce4e5b9);
    x ^= x>>27; x*=UINT64_C(0x94d049bb133111eb);
    return (size_t)(x^(x>>31));
}

static void grow_table(Catalog *c) {
    c->table_size=c->table_size ? 2*c->table_size : 64;
    free(c->slots);
    c->slots=calloc(c->table_size,sizeof(uint32_t));
    if (!c->slots) fail("table allocation failed");
    for (size_t i=0; i<c->count; ++i) {
        size_t j=hash_code(c->keys[i]) & (c->table_size-1);
        while (c->slots[j]) j=(j+1) & (c->table_size-1);
        c->slots[j]=i+1;
    }
}

static uint32_t intern(Catalog *c,Code key) {
    if (2*c->count >= c->table_size) grow_table(c);
    size_t j=hash_code(key) & (c->table_size-1);
    while (c->slots[j]) {
        uint32_t id=c->slots[j]-1;
        if (c->keys[id]==key) return id;
        j=(j+1)&(c->table_size-1);
    }
    if (c->count==c->capacity) {
        c->capacity=c->capacity ? 2*c->capacity : 64;
        c->keys=realloc(c->keys,c->capacity*sizeof(Code));
        if (!c->keys) fail("catalog allocation failed");
    }
    if (c->count>ID_MASK) fail("class index too large");
    uint32_t id=c->count++;
    c->keys[id]=key;
    c->slots[j]=id+1;
    return id;
}

static int pairbit(int i,int j) {
    int lo=i<j?i:j, hi=i<j?j:i;
    return hi*(hi-1)/2+lo;
}

static Code permute_graph(Code input,int n,Code *new_key) {
    graph g[NMAX],cg[NMAX];
    int lab[NMAX],ptn[NMAX],orbits[NMAX];
    static DEFAULTOPTIONS_GRAPH(opts);
    statsblk stats;
    opts.getcanon=TRUE;
    EMPTYGRAPH(g,1,n);
    for (int j=1;j<n;++j) for (int i=0;i<j;++i)
        if ((input>>pairbit(i,j))&1) ADDONEEDGE(g,i,j,1);
    densenauty(g,lab,ptn,orbits,&opts,&stats,1,n,cg);
    int map[NMAX],used=0;
    Code permutation=0;
    for (int i=0;i<n;++i) {
        if (lab[i]<0 || lab[i]>=n || (used&(1<<lab[i]))) fail("invalid permutation");
        used|=1<<lab[i];
        map[lab[i]]=i;
        permutation|=(Code)i<<(4*lab[i]);
    }
    *new_key=0;
    for (int j=1;j<n;++j) for (int i=0;i<j;++i)
        if ((input>>pairbit(i,j))&1) *new_key|=(Code)1<<pairbit(map[i],map[j]);
    return permutation;
}

static void count_partitions(int n,const unsigned *rows,int vertex,int k,
                             unsigned *color,int32_t *counts) {
    if (vertex==n) { ++counts[k];return; }
    for (int j=0;j<k;++j) {
        if (color[j]&rows[vertex]) continue;
        color[j]|=1u<<vertex;
        count_partitions(n,rows,vertex+1,k,color,counts);
        color[j]^=1u<<vertex;
    }
    color[k]=1u<<vertex;
    count_partitions(n,rows,vertex+1,k+1,color,counts);
    color[k]=0;
}

static void coloring_poly(Code key,int n,int32_t *p) {
    unsigned rows[NMAX]={0},colors[NMAX]={0};
    int32_t counts[NMAX+1]={0};
    for (int j=1;j<n;++j) for (int i=0;i<j;++i)
        if ((key>>pairbit(i,j))&1) { rows[i]|=1u<<j;rows[j]|=1u<<i; }
    count_partitions(n,rows,0,0,colors,counts);
    int64_t falling[NMAX+2]={1},result[NMAX+1]={0};
    for (int k=0;k<=n;++k) {
        for (int i=0;i<=k;++i) result[i]+=counts[k]*falling[i];
        for (int i=k+1;i>0;--i) falling[i]=falling[i-1]-k*falling[i];
        falling[0]*=-k;
    }
    for (int i=0;i<=n;++i) {
        if (result[i]<INT32_MIN || result[i]>INT32_MAX) fail("atlas coefficient range");
        p[i]=result[i];
    }
}

static unsigned permute_mask(unsigned mask,Code p) {
    unsigned result=0;
    while (mask) {
        int i=__builtin_ctz(mask);
        result |= 1u << ((p>>(4*i))&15);
        mask &= mask-1;
    }
    return result;
}

static Code lookup_direct7(Code graph_key) {
    unsigned id=0;Code map=0;
    for (int n=1;n<=7;++n) {
        unsigned mask=(graph_key>>((n-1)*(n-2)/2))&((1u<<(n-1))-1);
        mask=permute_mask(mask,map);
        Code link=links[n][((size_t)id<<(n-1))+mask], next=0;
        Code perm=link>>ID_BITS;
        for (int i=0;i<n;++i) {
            int j=(i==n-1) ? i : (int)((map>>(4*i))&15);
            next|=((perm>>(4*j))&15)<<(4*i);
        }
        map=next;id=link&ID_MASK;
    }
    return (map<<ID_BITS)|id;
}

int main(void) {
    Catalog previous={0};intern(&previous,0);
    for (int n=1;n<=NMAX;++n) {
        Catalog next={0};
        size_t width=(size_t)1<<(n-1), total=previous.count*width;
        links[n]=malloc(total*sizeof(Code));
        if (!links[n]) fail("link allocation failed");
        for (size_t i=0;i<previous.count;++i) for (size_t mask=0;mask<width;++mask) {
            Code input=previous.keys[i]|((Code)mask<<((n-1)*(n-2)/2));
            Code canonical,perm=permute_graph(input,n,&canonical);
            uint32_t id=intern(&next,canonical);
            links[n][i*width+mask]=(perm<<ID_BITS)|id;
        }
        if (n>=7) {
            char name[40];
            int32_t *polys=malloc((n+1)*next.count*sizeof(int32_t));
            if (!polys) fail("polynomial allocation failed");
            for (size_t i=0;i<next.count;++i) coloring_poly(next.keys[i],n,polys+i*(n+1));
            snprintf(name,sizeof(name),"poly%d.bin",n);
            save(name,polys,(n+1)*sizeof(int32_t),next.count);
            free(polys);
            if (n==7) {
                Code *direct=malloc((1u<<21)*sizeof(Code));
                if (!direct) fail("direct map allocation failed");
                for (Code key=0;key<(1u<<21);++key) direct[key]=lookup_direct7(key);
                save("direct7.bin",direct,sizeof(Code),1u<<21);free(direct);
            } else {
                snprintf(name,sizeof(name),"link%d.bin",n);
                save(name,links[n],sizeof(Code),total);
            }
            snprintf(name,sizeof(name),"keys%d.bin",n);
            save(name,next.keys,sizeof(Code),next.count);
        }
        printf("%d %zu %zu\n",n,next.count,total);fflush(stdout);
        free(previous.keys);free(previous.slots);previous=next;
    }
    return 0;
}
