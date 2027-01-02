/* Conditional extensions for a proper coloring of a vertex-order frontier.
   The row polynomial of degree r is (-1)^r F(-x), with nonnegative coefficients. */
namespace backward {
struct Move {
    uint16_t current, main, extra[WIDTH];
    uint8_t degree, count;
};

struct Plan {
    uint64_t key;
    Move* moves;
    int length,capacity;
};
static Plan plans[2048];
static uint32_t equal_pairs[WIDTH+1][STATES];
static bool ready;

static void initialize_pairs() {
    if (ready) return;
    for (int w=0;w<=WIDTH;++w) for(int r=0;r<bell[w];++r) {
        int pos=0;
        for (int v=1;v<w;++v) for(int u=0;u<v;++u,++pos)
            if(patterns[w][r].label[v]==patterns[w][r].label[u])
                equal_pairs[w][r]|=uint32_t(1)<<pos;
    }
    ready=true;
}

struct Step {
    uint32_t edges;
    uint8_t width,keep,neighbors,fresh,suffix_edges;
};

static const Plan& schedule(const Step& s) {
    uint64_t key=1+(uint64_t(s.edges)<<21)+(uint64_t(s.width)<<17)
                 +(uint64_t(s.keep)<<9)+(uint64_t(s.neighbors)<<1)+s.fresh;
    uint64_t mix=key*UINT64_C(0x9e3779b97f4a7c15);
    mix=(mix^(mix>>31))*UINT64_C(0xbf58476d1ce4e5b9);
    Plan& p=plans[mix>>(64-11)];
    if(p.key==key)return p;
    p.key=key;
    p.length=0;
    const Projection *maps=projection(s.width,s.keep);
    for(int r=0;r<bell[s.width];++r) {
        if(equal_pairs[s.width][r]&s.edges)continue;
        const Projection& pr=maps[r];
        Mask bad=forbidden[s.width][r][s.neighbors];
        Move move{};
        move.current=r;
        move.main=s.fresh?pr.fresh:pr.base;
        move.degree=size(s.fresh?(bad|pr.surviving_colors):bad);
        if(s.fresh)for(Mask a=pr.surviving_colors&~bad;a;a^=first(a))
            move.extra[move.count++]=pr.old_color[index_of(a)];
        if(p.length==p.capacity) {
            int bigger=p.capacity?2*p.capacity:8;
            Move *storage=(Move*)realloc(p.moves,sizeof(Move)*bigger);
            if(!storage)abort();
            p.moves=storage;
            p.capacity=bigger;
        }
        p.moves[p.length++]=move;
    }
    return p;
}

template<typename T> struct Row { T values[COEFFICIENTS]; };
static Row<uint32_t> small[2][STATES];
static Row<uint64_t> wide[2][STATES];

#ifdef QUARTIC_BACKWARD_OPT
// Number of proper patterns for a forest of w vertices with e edges.
// Beyond a forest, a positive continuation is used for ordering only.
static uint16_t costs[WIDTH+1][29];
static void cost_table() {
    if(costs[0][0])return;
    for(int w=0;w<=WIDTH;++w) {
        costs[w][0]=bell[w];
        for(int e=1;e<=28;++e) {
            int next=e<w ? int(costs[w][e-1])-int(costs[w-1][e-1])
                         : (3*costs[w][e-1]+2)/4;
            costs[w][e]=next>0?next:1;
        }
    }
}

static int induced_size(const Mask *g,Mask sites) {
    int count=0;
    for(Mask s=sites;s;s^=first(s))count+=size(g[index_of(s)]&sites);
    return count/2;
}

static int ordered(const Mask *g,int start,int strategy,int *order,int& cost) {
    Mask remaining=(1u<<ORDER)-1,live=0;
    int peak=0;
    cost=0;
    for(int i=0;i<ORDER;++i) {
        Mask expires[ORDER]={0};
        for(Mask s=live;s;s^=first(s)) {
            Mask near=g[index_of(s)]&remaining;
            if(near && near==first(near))expires[index_of(near)]|=first(s);
        }
        int best=INT_MAX,v=-1,w0=0,e0=0;
        Mask chosen=0;
        for(Mask s=i?remaining:(1u<<start);s;s^=first(s)) {
            int u=index_of(s);
            Mask ahead=g[u]&remaining,saved=live^expires[u];
            Mask next=saved|(ahead?first(s):0);
            int w=size(next);
            if(w>WIDTH)continue;
            int e=induced_size(g,next);
            int local=costs[w][e];
            int h=strategy?112*w+4*local:4096*w;
            int score=h+23*size(ahead)-43*size(g[u]&saved);
            if(score<best){best=score;v=u;chosen=next;w0=w;e0=e;}
        }
        if(v<0)return WIDTH+1;
        order[i]=v;remaining^=1u<<v;live=chosen;
        cost+=costs[w0][e0]*(6+ORDER-i);
        if(w0>peak)peak=w0;
    }
    return peak;
}

static int choose(const Mask *g,int cap,int *order) {
    cost_table();
    int best=INT_MAX,width=WIDTH+1;
    for(int j=0;j<4;++j) {
        int try_order[ORDER],cost=0;
        int w=ordered(g,ORDER-1-(7*j)%ORDER,j&1,try_order,cost);
        if(w<=cap&&cost<best){best=cost;width=w;memcpy(order,try_order,sizeof(try_order));}
    }
    return width;
}
#endif

template<typename From,typename To>
static void advance(const Step& step,int r,const Row<From>* source,Row<To>* dest) {
    const Plan& plan=schedule(step);
    for(int index=0;index<plan.length;++index) {
        const Move& m=plan.moves[index];
        const From *base=source[m.main].values;
        To *out=dest[m.current].values;
        out[0]=To(m.degree)*base[0];
        for(int k=1;k<=r;++k)out[k]=To(base[k-1])+To(m.degree)*base[k];
        out[r+1]=1;
        for(int j=0;j<m.count;++j) {
            const From *a=source[m.extra[j]].values;
            for(int k=0;k<=r;++k)out[k]-=To(a[k]);
        }
    }
}

#ifdef QUARTIC_BACKWARD_SIMD
#ifdef QUARTIC_BACKWARD_WORD64
using VectorWord=uint64_t;
#else
using VectorWord=uint32_t;
#endif
using Eight=VectorWord __attribute__((vector_size(8*sizeof(VectorWord))));
struct alignas(Eight) VectorRow {
    // The first word is always zero. Trailing lanes are outside the active degree.
    VectorWord words[1+8*((COEFFICIENTS+7)/8)];
};
static VectorRow vectors[2][STATES];

static inline Eight read_eight(const VectorWord *p) {
    Eight x;
    memcpy(&x,p,sizeof(x));
    return x;
}

#ifdef QUARTIC_FACTORED_MOVES
#include "quartic_factored_moves.hpp"
#endif
#ifdef QUARTIC_SHORT_SUFFIX
#include "quartic_short_suffix.hpp"
#endif

template<int Chunks>
static void vector_step(const Step& step,int degree,const VectorRow *source,VectorRow *dest) {
#ifdef QUARTIC_FACTORED_MOVES
    const LegalStore& legal=proper_ranks(step);
    const Move *map=color_map(step);
    for(int i=0;i<legal.length;++i) {
        const Move& m=map[legal.indices[i]];
#else
    const Plan& plan=schedule(step);
    for(int i=0;i<plan.length;++i) {
        const Move& m=plan.moves[i];
#endif
        const VectorWord *a=source[m.main].words;
        Eight total[Chunks];
        for(int k=0;k<Chunks;++k)
            total[k]=read_eight(a+8*k)+VectorWord(m.degree)*read_eight(a+8*k+1);
        for(int j=0;j<m.count;++j) {
            const VectorWord *b=source[m.extra[j]].words+1;
            for(int k=0;k<Chunks;++k)total[k]-=read_eight(b+8*k);
        }
        VectorWord *out=dest[m.current].words+1;
        for(int k=0;k<Chunks;++k)memcpy(out+8*k,&total[k],sizeof(Eight));
        out[degree+1]=1;
    }
}
#endif

static int run(const Mask *g,const int *order,int cap,int64_t *out) {
    initialize_pairs();
    int live[WIDTH],b=0,suffix_edges=0;
    Step steps[ORDER];
    for(int v=0;v<ORDER;++v)suffix_edges+=size(g[v]);
    suffix_edges/=2;
    int original_edges=suffix_edges;
    Mask remaining=(1u<<ORDER)-1;
    for(int i=0;i<ORDER;++i) {
        int v=order[i],pos=0;
        remaining^=1u<<v;
        Mask keep=0,neighbors=0,internal=0;
        for(int j=0;j<b;++j) {
            if(g[live[j]]&remaining)keep|=1u<<j;
            if(g[v]&(1u<<live[j]))neighbors|=1u<<j;
            for(int a=0;a<j;++a,++pos)if(g[live[j]]&(1u<<live[a]))internal|=1u<<pos;
        }
        bool fresh=(g[v]&remaining)!=0;
        if(size(keep)+int(fresh)>cap)return 6;
        steps[i]={internal,uint8_t(b),uint8_t(keep),uint8_t(neighbors),uint8_t(fresh),uint8_t(suffix_edges)};
        suffix_edges-=size(neighbors);
        int next=0;
        for(int j=0;j<b;++j)if(keep&(1u<<j))live[next++]=live[j];
        if(fresh)live[next++]=v;
        b=next;
    }
    if(b||suffix_edges)return 7;
    small[ORDER&1][0].values[0]=1;
#if defined(QUARTIC_BACKWARD_MOD32) || defined(QUARTIC_BACKWARD_WORD64)
#ifdef QUARTIC_BACKWARD_SIMD
    static_assert(ORDER<=24,"the vector recurrence has three eight-word chunks");
    vectors[ORDER&1][0].words[1]=1;
#ifdef QUARTIC_SHORT_SUFFIX
    short_rows[ORDER&1][0]=ShortEight{1,0,0,0,0,0,0,0};
#endif
    for(int i=ORDER-1;i>=0;--i) {
        int side=i&1,r=ORDER-i-1;
#ifdef QUARTIC_SHORT_SUFFIX
        if(r<7) {
            short_step(steps[i],short_rows[1-side],short_rows[side]);
            continue;
        }
        if(r==7) {
            widen_short(steps[i],short_rows[1-side],vectors[side]);
            continue;
        }
#endif
        if(r<8)vector_step<1>(steps[i],r,vectors[1-side],vectors[side]);
        else if(r<16)vector_step<2>(steps[i],r,vectors[1-side],vectors[side]);
        else vector_step<3>(steps[i],r,vectors[1-side],vectors[side]);
    }
    const VectorWord *result=vectors[0][0].words+1;
#else
#ifdef QUARTIC_BACKWARD_WORD64
#error QUARTIC_BACKWARD_WORD64 requires QUARTIC_BACKWARD_SIMD
#endif
    for(int i=ORDER-1;i>=0;--i) {
        int side=i&1;
        advance(steps[i],ORDER-i-1,small[1-side],small[side]);
    }
    const uint32_t *result=small[0][0].values;
#endif
#ifdef QUARTIC_BACKWARD_WORD64
    // The final subquartic coefficients are bounded by 2^(2*ORDER).
    for(int k=0;k<=ORDER;++k) {
        if(result[k]>(UINT64_C(1)<<(2*ORDER)))return 8;
        out[k]=((ORDER-k)&1)?-int64_t(result[k]):int64_t(result[k]);
    }
    return 0;
#else
    Mask unvisited=(1u<<ORDER)-1;
    int components=0;
    while(unvisited) {
        Mask queue=first(unvisited);
        ++components;
        unvisited^=queue;
        while(queue) {
            Mask v=first(queue),extra=g[index_of(v)]&unvisited;
            queue=(queue^v)|extra;unvisited^=extra;
        }
    }
    return quartic_lift::lift(original_edges,components,result,out);
#endif
#else
    bool prior_small=true;
    for(int i=ORDER-1;i>=0;--i) {
        const Step& step=steps[i];
        int r=ORDER-i-1,side=i&1;
        const bool narrow=step.suffix_edges<=34;
        if(narrow) {
            if(!prior_small)return 7;
            advance(step,r,small[1-side],small[side]);
        } else if(prior_small)advance(step,r,small[1-side],wide[side]);
        else advance(step,r,wide[1-side],wide[side]);
        prior_small=narrow;
    }
    for(int k=0;k<=ORDER;++k) {
        uint64_t value=prior_small?small[0][0].values[k]:wide[0][0].values[k];
        if(value>(UINT64_C(1)<<(2*ORDER)))return 8;
        out[k]=((ORDER-k)&1)?-int64_t(value):int64_t(value);
    }
    return 0;
#endif
}
}
#ifndef QUARTIC_BAGS
static int evaluate(const Mask *g,const int *order,int cap,int64_t *out) {
    return backward::run(g,order,cap,out);
}
#endif
