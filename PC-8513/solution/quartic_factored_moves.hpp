/* The transition of a fixed partition depends on the retained positions, the
   newly forbidden positions and the presence of the new vertex. Internal
   edges only remove improper partitions. The two caches key these inputs
   separately. A collision always overwrites a fully checked key. */
constexpr int map_slots = 1024;
constexpr int legal_slots = 1024;
struct MapStore { uint32_t key; Move* rows; int capacity; };
struct LegalStore { uint64_t key; uint16_t *indices; int capacity,length; };
static MapStore mapping[WIDTH+1][map_slots];
static LegalStore allowed[WIDTH+1][legal_slots];

static inline uint32_t bucket(uint32_t x,int bits) {
    x=(x^(x>>16))*UINT32_C(0x7feb352d);
    x=(x^(x>>15))*UINT32_C(0x846ca68b);
    return (x^(x>>16))>>(32-bits);
}
static inline void fill_move(Move& m,int r,const Step& s,const Projection *maps) {
    const Projection& pr=maps[r];
    unsigned bad=forbidden[s.width][r][s.neighbors];
    m.current=r;
    m.main=s.fresh?pr.fresh:pr.base;
    m.degree=size(s.fresh?(bad|pr.surviving_colors):bad);
    m.count=0;
    if(s.fresh)for(unsigned a=pr.surviving_colors&~bad;a;a^=first(a))m.extra[m.count++]=pr.old_color[index_of(a)];
}
static Move* color_map(const Step& s) {
    uint32_t key=1+(uint32_t(s.keep)<<9)+(uint32_t(s.neighbors)<<1)+s.fresh;
    int bits=s.width>=8?5:s.width==7?8:10;
    MapStore& store=mapping[s.width][bucket(key,bits)];
    const int count=bell[s.width];
    if(store.key==key)return store.rows;
    if(store.capacity<count) {
        Move* ptr=(Move*)realloc(store.rows,sizeof(Move)*count);
        if(!ptr)abort();
        store.rows=ptr;
        store.capacity=count;
    }
    store.key=key;
    const Projection *maps=projection(s.width,s.keep);
    for(int r=0;r<count;++r)fill_move(store.rows[r],r,s,maps);
    return store.rows;
}
static const LegalStore& proper_ranks(const Step& s) {
    uint32_t key=s.edges+1;
    LegalStore& p=allowed[s.width][bucket(key,10)];
    if(p.key==key)return p;
    const int count=bell[s.width];
    if(p.capacity<count) {
        uint16_t* ptr=(uint16_t*)realloc(p.indices,sizeof(uint16_t)*count);
        if(!ptr)abort();
        p.indices=ptr;
        p.capacity=count;
    }
    p.key=key;
    int used=0;
    for(int r=0;r<count;++r) {
        p.indices[used]=r;
        used+=!(equal_pairs[s.width][r]&s.edges);
    }
    p.length=used;
    return p;
}
