/* Exact positive recurrence for R_G(x)=(-1)^n P_G(-x). The default
   admits 16 vertices and 32 edges. The larger modes select coefficient
   widths and limits for quartic graphs of order 17 through 20. */
#include <stdint.h>
#include <string.h>

#if defined(CHROM_SEARCH24)
#define LIMIT 24
#define WIDTH 28
#define MAX_EDGES 48
typedef uint64_t Coefficient;
#elif defined(CHROM_SEVENTEEN)
#define LIMIT 17
#define WIDTH 20
#define MAX_EDGES 34
typedef uint32_t Coefficient;
#elif defined(CHROM_LARGER)
#define LIMIT 20
#define WIDTH 24
#define MAX_EDGES 40
typedef uint64_t Coefficient;
#else
#define LIMIT 16
#define WIDTH 20
#define MAX_EDGES 32
typedef uint32_t Coefficient;
#endif
#define MEM_BITS 17

typedef uint32_t Mask;
typedef struct { Coefficient a[WIDTH]; } Poly;
typedef struct { uint64_t key; Poly p; } Memo;
static Memo memo[1<<MEM_BITS];
static Poly small[33868];
static unsigned char known[33868];
static const int offset[]={0,1,2,4,12,76,1100};
#ifdef CHROM_BASE9
#include "base9.h"
#endif

static Mask first(Mask a) {return a & -a;}
static int ix(Mask a) {return __builtin_ctz(a);}
static int size(Mask a) {return __builtin_popcount(a);}

static uint64_t label(Mask active,const Mask *rows) {
    uint64_t key=0;
    unsigned pos=0,count=0;
    for (Mask rest=active;rest;rest&=rest-1) {
        Mask v=first(rest), lower=active & (v-1), row=rows[ix(v)];
#ifdef __BMI2__
        uint64_t packed=__builtin_ia32_pext_si(row,lower);
#else
        uint64_t packed=0;
        for (unsigned i=0;lower;lower&=lower-1,++i) packed |= (uint64_t)!!(row & first(lower))<<i;
#endif
        key |= packed<<pos;
        pos+=count++;
    }
    return key;
}


static void add_poly(Poly *answer,const Poly *term) {
    for (int i=0;i<WIDTH;++i) answer->a[i]+=term->a[i];
}

#ifdef CHROM_FOLD
static Mask path_end(Mask start,Mask next,Mask active,const Mask *rows,Mask *chain) {
    while (!(*chain & next)) {
        Mask ns=rows[ix(next)] & active;
        if (size(ns)!=2) break;
        *chain |= next;
        Mask following=ns^start;start=next;next=following;
    }
    return next;
}

static void merge_pair(Mask u,Mask v,Mask active,const Mask *rows,Mask *modified) {
    memcpy(modified,rows,LIMIT*sizeof(Mask));
    Mask ns=(rows[ix(u)]|rows[ix(v)]) & active & ~(u|v);
    modified[ix(u)]=ns;
    for (Mask r=ns;r;r&=r-1) modified[ix(r)] |= u;
}

/* R multiplies by an explicitly positive binomial factor. The identifying
   term, when present, is added separately. */
static void path_factor(const Poly *p,int length,int cycle,int same,Poly *out) {
    memset(out,0,sizeof(*out));
    uint32_t choose=1;
    for (int j=0;j<=length;++j) {
        int power=cycle?j:j-1;
        if (power>=0) {
            uint32_t weight=choose;
            if (cycle && j<2) --weight;
            if (!cycle && same && j==1) --weight;
            for (int i=0;i+power<=LIMIT;++i) out->a[i+power]+=weight*p->a[i];
        }
        choose=choose*(length-j)/(j+1);
    }
}
#endif

#ifdef CHROM_RANK
/* Estimate the number of nonzero contractions using the neighbor pairs
   and triples. Reordering the pivot does not change the recurrence. */
static Mask ranked(Mask active,const Mask *rows,int *degree,Mask initial) {
    int best=100000;
    Mask choice=initial;
    for (Mask r=active;r;r&=r-1) {
        Mask u=first(r), ns=rows[ix(u)]&active;
        int d=size(ns);
        if (d>4 || d>*degree+1) continue;
        int pairs=0,trips=0,neighbor_load=0;
        for (Mask v=ns;v;v&=v-1) {
            Mask low=first(v), future=(v^low)&~rows[ix(low)];
            pairs+=size(future);
            for (Mask w=future;w;w&=w-1)
                trips+=size((w^first(w))&~rows[ix(w)]);
            neighbor_load+=size(rows[ix(low)]&active);
        }
        int score=32*pairs+12*trips+neighbor_load+d;
        if (score<best) {best=score;choice=u;}
    }
    *degree=size(rows[ix(choice)]&active);
    return choice;
}
#endif

static void chrom(Mask active,const Mask *rows,int n,Poly *out) {
    if (n==0) {memset(out,0,sizeof(*out));out->a[0]=1;return;}
    int small_id=-1;
    uint64_t key=0;
    Memo *slot=0;
    if (n<=11) {
        key=label(active,rows);
#ifdef CHROM_BASE9
        if (n>=7 && n<=9) { base9_polynomial(key,n,out);return; }
#endif
        if (n<=6) {
            small_id=offset[n]+(int)key;
            if (known[small_id]) {*out=small[small_id];return;}
        } else {
            key |= UINT64_C(1)<<(n*(n-1)/2);
            slot=&memo[(key*UINT64_C(11400714819323198485))>>(64-MEM_BITS)];
            if (slot->key==key) {*out=slot->p;return;}
        }
    }
    Mask vertex=first(active);
    int d=size(rows[ix(vertex)] & active);
    for (Mask rest=active^vertex;rest && d;rest&=rest-1) {
        Mask v=first(rest);int t=size(rows[ix(v)] & active);
        if (t<d) {vertex=v;d=t;}
    }
#ifdef CHROM_RANK
    if (n>=12 && d>=3) vertex=ranked(active,rows,&d,vertex);
#endif
    Mask sub=active^vertex;
    Poly term;
#ifdef CHROM_FOLD
    if (d==2) {
        Mask neighbors=rows[ix(vertex)]&active;
        Mask a=first(neighbors),b=neighbors^a,chain=vertex;
        Mask u=path_end(vertex,a,active,rows,&chain);
        if (u==vertex) {
            int length=size(chain);chrom(active^chain,rows,n-length,&term);
            path_factor(&term,length,1,0,out);goto save;
        }
        Mask v=path_end(vertex,b,active,rows,&chain);
        int k=size(chain);Mask base=active^chain;
        chrom(base,rows,n-k,&term);
        if (k==1) {
            out->a[0]=2*term.a[0];
            for (int i=1;i<WIDTH;++i) out->a[i]=term.a[i-1]+2*term.a[i];
        } else path_factor(&term,k+1,0,u==v,out);
        if (u!=v && !(rows[ix(u)]&v)) {
            Mask modified[LIMIT];merge_pair(u,v,base,rows,modified);
            chrom(base^v,modified,n-k-1,&term);add_poly(out,&term);
        }
        goto save;
    }
#endif
    chrom(sub,rows,n-1,&term);
    out->a[0]=d*term.a[0];
    for (int i=1;i<WIDTH;++i) out->a[i]=term.a[i-1]+d*term.a[i];
    Mask neigh=rows[ix(vertex)] & active;
    for (Mask group=neigh;group;group=(group-1)&neigh) {
        Mask rep=first(group);
        if (group==rep) continue;
        Mask united=0;
        for (Mask rest=group;rest;rest&=rest-1) united |= rows[ix(rest)];
        if (united & group) continue;
        Mask next=(sub & ~group) | rep;
        Mask modified[LIMIT];memcpy(modified,rows,sizeof(modified));
        united &= next;
        modified[ix(rep)]=united;
        for (Mask rest=united;rest;rest&=rest-1) modified[ix(rest)] |= rep;
        chrom(next,modified,n-size(group),&term);
        add_poly(out,&term);
    }
#ifdef CHROM_FOLD
save:
#endif
    if (small_id>=0) {small[small_id]=*out;known[small_id]=1;}
    if (slot) {slot->p=*out;slot->key=key;}
}

/* For j>=0, [x^(n-j)]R_G <= binom(m,j). Deletion-contraction proves
   this inductively by Pascal's identity. Simplifying edges after contraction
   only reduces m. Thus all entries and the positive intermediate sums fit
   below 2^30 at 32 edges and below 2^38 at 40 edges. Trivial higher entries are zero. */
int chrom_batch(const unsigned char *data,int n,int count,int64_t *out) {
#ifdef CHROM_BASE9
    if (!base9_ids) return 6;
#endif
    if (n<1 || n>LIMIT || count<0) return 1;
    int stride=(n*(n-1)/2+5)/6+2;
    for (int k=0;k<count;++k,data+=stride,out+=n+1) {
        if (data[0]!=n+63 || data[stride-1]!='\n') return 2;
        Mask rows[LIMIT]={0};int m=0,pos=0;
        for (int j=1;j<n;++j) for (int i=0;i<j;++i,++pos) {
            int w=(int)data[1+pos/6]-63;
            if (w<0 || w>63) return 3;
            if ((w<<(pos%6)) & 32) {rows[i] |= 1u<<j;rows[j] |= 1u<<i;++m;}
        }
        if (m>MAX_EDGES) return 4;
        Poly p;chrom((1u<<n)-1,rows,n,&p);
        for (int i=0;i<=n;++i) out[i]=((n-i)&1)?-(int64_t)p.a[i]:p.a[i];
        if (out[n]!=1 || out[n-1]!=-m) return 5;
    }
    return 0;
}
