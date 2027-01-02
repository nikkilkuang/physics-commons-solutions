/* Exact smaller-order and bounded-branch reductions, for simple inputs of
   maximum degree four. Code 0 sends a graph to the full polynomial checker. */
#include <stdint.h>
#include <string.h>

#define LIMIT 20
typedef uint32_t Mask;

static int id(Mask v) { return __builtin_ctz(v); }
static int count(Mask v) { return __builtin_popcount(v); }
static Mask first(Mask v) { return v & -v; }

static int is_clique(Mask set, const Mask *rows) {
    for (Mask r=set; r; r&=r-1) {
        Mask v=first(r);
        if (((set^v) & ~rows[id(v)])!=0) return 0;
    }
    return 1;
}

static int splits(Mask set,const Mask *rows) {
    if (!set) return 0;
    Mask seen=first(set), todo=seen;
    while (todo) {
        Mask v=first(todo);
        Mask next=(rows[id(v)] & set) & ~seen;
        seen|=next;
        todo=(todo^v)|next;
    }
    return seen!=set;
}

static int biclique_component(Mask all,const Mask *rows) {
    for (Mask r=all;r;r&=r-1) {
        Mask ns=rows[id(r)];
        if (count(ns)!=4) continue;
        Mask opp=rows[id(ns)];
        if (count(opp)!=4) continue;
        Mask next=ns&(ns-1);
        while (next && rows[id(next)]==opp) next&=next-1;
        if (!next) return 1;
    }
    return 0;
}

static int reduction(int n, const Mask *rows,int level,int branch) {
    Mask all=(1u<<n)-1;
    int branches=0,reason=0;
    for (int i=0; i<n; ++i) {
        int d=count(rows[i]);
        branches+=d>=3;
        if (d<=1 || (d<=4 && is_clique(rows[i],rows))) { reason=1;break; }
    }
    if (!reason && branches<=branch) reason=2;
    if (!reason && splits(all,rows)) reason=3;
    if (!reason && level>=1) {
        /* For an adjacent pair, a clique neighborhood separates that pair
           from the rest. A disconnected interior of a separator is allowed. */
        for (int i=0; i<n && !reason; ++i) for (Mask r=rows[i]&((1u<<i)-1);r;r&=r-1) {
            Mask pair=(1u<<i)|first(r);
            Mask sep=(rows[i]|rows[id(r)])&~pair;
            if ((pair|sep)!=all && count(sep)<=4 && is_clique(sep,rows)) {reason=4;break;}
        }
    }
    if (!reason && level>=2) {
        for (int i=0;i<n && !reason;++i) {
            Mask vi=1u<<i;
            if (splits(all^vi,rows)) {reason=5;break;}
            for (Mask r=rows[i]&(vi-1);r;r&=r-1) {
                Mask vj=first(r);
                if (splits(all^(vi|vj),rows)) {reason=6;break;}
                Mask lower=(vj-1)&rows[i]&rows[id(vj)];
                for (;lower;lower&=lower-1) {
                    if (splits(all^(vi|vj|first(lower)),rows)) {reason=7;break;}
                }
                if (reason) break;
            }
        }
    }
    return reason && !biclique_component(all,rows) ? reason : 0;
}

int reduction_batch(const unsigned char *data,int n,int total,int level,int branch,
                    unsigned char *reasons,unsigned char *edge_counts) {
    if (n<3 || n>LIMIT || total<0 || level<0 || level>2 || branch<0 || branch>9) return 1;
    int size=(n*(n-1)/2+5)/6+2;
    for (int k=0;k<total;++k,data+=size) {
        if (data[0]!=n+63 || data[size-1]!='\n') return 2;
        Mask rows[LIMIT]={0};
        int m=0,ix=1,bit=32;
        for (int j=1;j<n;++j) for (int i=0;i<j;++i) {
            int w=(int)data[ix]-63;
            if (w<0 || w>63) return 3;
            if (w&bit) { rows[i]|=1u<<j;rows[j]|=1u<<i;++m; }
            bit>>=1;
            if (!bit) {bit=32;++ix;}
        }
        for (int i=0;i<n;++i) if (count(rows[i])>4) return 4;
        reasons[k]=reduction(n,rows,level,branch);edge_counts[k]=m;
    }
    return 0;
}
