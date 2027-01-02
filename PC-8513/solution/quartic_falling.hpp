/* Included by quartic_frontier.c in its C++ falling-factorial build. Each
   state counts partitions of the visited sites, by the number of color
   classes that currently have no vertex on the frontier. */
template<typename T> struct ColorCounts {
    T values[COEFFICIENTS+2]; // One extra slot at each end.
    uint32_t stamp;
};
static ColorCounts<uint32_t> small_counts[2][STATES];
static ColorCounts<uint64_t> large_counts[2][STATES];

template<typename T>
static T *output_row(ColorCounts<T> *plane,int rank,int slots,int *ranks,int *count) {
    ColorCounts<T>& entry=plane[rank];
    if(entry.stamp!=generation){
        entry.stamp=generation;
        memset(entry.values,0,(slots+2)*sizeof(T));
        ranks[(*count)++]=rank;
    }
    return entry.values+1;
}

template<typename From,typename To>
static int move_counts(int b,int w,Mask keep,Mask neighbors,bool fresh,
                       int level,int active,const int *ranks,int *next_ranks,
                       const ColorCounts<From> *source,ColorCounts<To> *out){
    int next_count=0,slots=level-b+1,next_slots=level+2-w;
    const Projection *maps=projection(b,keep);
    for(int j=0;j<active;++j){
        int rank=ranks[j],classes=patterns[b][rank].classes;
        Mask bad=forbidden[b][rank][neighbors];
        const Projection& pr=maps[rank];
        const From *src=source[rank].values+1;
        int retained=size(pr.surviving_colors),shift=classes-retained-int(fresh);
        int bias=classes-size(fresh ? bad|pr.surviving_colors : bad);
        int target=fresh?pr.fresh:pr.base;
        To *dst=output_row(out,target,next_slots,next_ranks,&next_count)+shift;
        // A -1 shift occurs only when every old class survives. Its
        // constant multiplier is zero; dst[0] is then the extra left slot.
        dst[0]+=To(bias)*src[0];
        for(int t=1;t<slots;++t)dst[t]+=To(src[t-1])+To(bias+t)*src[t];
        dst[slots]+=src[slots-1];
        if(fresh)for(Mask a=pr.surviving_colors&~bad;a;a^=first(a)){
            dst=output_row(out,pr.old_color[index_of(a)],next_slots,next_ranks,&next_count)
                +classes-retained;
            for(int t=0;t<slots;++t)dst[t]+=src[t];
        }
    }
    return next_count;
}

static int evaluate(const Mask *g,const int *order,int cap,int64_t *out){
    static_assert(ORDER>=17&&ORDER<=20,"coefficient width argument uses these orders");
    if(generation>UINT32_MAX-ORDER){
        memset(small_counts,0,sizeof(small_counts));
        memset(large_counts,0,sizeof(large_counts));
        generation=0;
    }
    int ranks[2][STATES],live[WIDTH],b=0,active=1;
    Mask remaining=(1u<<ORDER)-1;
    small_counts[0][0].values[1]=1;
    ranks[0][0]=0;
    for(int i=0;i<ORDER;++i){
        int v=order[i],side=i&1;
        remaining^=1u<<v;
        Mask keep=0,neighbors=0;
        bool fresh=bool(g[v]&remaining);
        for(int j=0;j<b;++j){
            if(g[live[j]]&remaining)keep|=1u<<j;
            if(g[v]&(1u<<live[j]))neighbors|=1u<<j;
        }
        int w=size(keep)+int(fresh);
        if(w>cap)return 6;
        ++generation;
        if(i<16){
            active=move_counts(b,w,keep,neighbors,fresh,i,active,ranks[side],ranks[1-side],
                               small_counts[side],small_counts[1-side]);
        }else if(i==16){
            active=move_counts(b,w,keep,neighbors,fresh,i,active,ranks[side],ranks[1-side],
                               small_counts[side],large_counts[1-side]);
        }else{
            active=move_counts(b,w,keep,neighbors,fresh,i,active,ranks[side],ranks[1-side],
                               large_counts[side],large_counts[1-side]);
        }
        int length=0;
        for(int j=0;j<b;++j)if((keep>>j)&1u)live[length++]=live[j];
        if(fresh)live[length++]=v;
        b=length;
    }
    if(b||active!=1||ranks[ORDER&1][0]!=0)return 7;
    const uint64_t *falling=large_counts[ORDER&1][0].values+1;
    uint64_t monomial[COEFFICIENTS]={falling[ORDER]};
    int degree=0;
    for(int j=ORDER-1;j>=0;--j){
        monomial[degree+1]=monomial[degree];
        for(int k=degree;k>0;--k)monomial[k]=monomial[k-1]-uint64_t(j)*monomial[k];
        monomial[0]=falling[j]-uint64_t(j)*monomial[0];
        ++degree;
    }
    for(int i=0;i<=ORDER;++i){
        bool neg=(ORDER-i)&1;
        uint64_t mag=neg ? 0-monomial[i] : monomial[i];
        if(mag>(UINT64_C(1)<<(2*ORDER)))return 8;
        out[i]=neg ? -int64_t(mag) : int64_t(mag);
    }
    return 0;
}
