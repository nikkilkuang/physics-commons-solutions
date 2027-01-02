/* Vertex elimination with proper color partitions on small separators.
   The physical polynomial is recovered from residues using P(3) and P(4). */
namespace quartic_bags {
using backward::Row;
struct Bag {
    Mask sep,neighbors;
    int vertices[WIDTH],children[ORDER],count,subtree,width;
    backward::Step geometry;
};
static Row<uint32_t> values[ORDER][STATES];

static int choose(const Mask *g,int cap,int *order) {
    Mask live=(1u<<ORDER)-1,fill[ORDER];
    memcpy(fill,g,sizeof(fill));
    int peak=0;
    for(int i=0;i<ORDER;++i) {
        int chosen=-1,best=INT_MAX;
        for(Mask h=live;h;h^=first(h)) {
            int v=index_of(h);
            Mask near=fill[v]&live;
            int d=size(near),bound=24*d;
            if(bound>=best)continue;
            int missing=0;
            for(Mask a=near;a;a^=first(a))
                missing+=size(near&~(fill[index_of(a)]|first(a)));
            int weight=bound+missing;
            if(weight<best){best=weight;chosen=v;}
        }
        order[i]=chosen;
        Mask vbit=1u<<chosen,near=fill[chosen]&(live^vbit);
        int width=size(near);
        if(width>cap)return width;
        if(width>peak)peak=width;
        for(Mask s=near;s;s^=first(s))fill[index_of(s)]|=near&~first(s);
        live^=vbit;
    }
    return peak;
}

static void multiply(uint32_t *product,int left,const uint32_t *factor,int right) {
    if(!left){memcpy(product,factor,(right+1)*sizeof(*product));return;}
    if(right==1) {
        product[left+1]=product[left];
        for(int i=left;i>0;--i)product[i]=factor[0]*product[i]+product[i-1];
        product[0]*=factor[0];
        return;
    }
    uint32_t joined[COEFFICIENTS]={0};
    for(int i=0;i<=left;++i)
        for(int j=0;j<=right;++j)joined[i+j]+=product[i]*factor[j];
    memcpy(product,joined,(left+right+1)*sizeof(*product));
}

static bool prepare(const Mask *g,const int *order,int cap,Bag *bags,int& m) {
    int position[ORDER];
    Mask actual[ORDER]={0},fill[ORDER];
    for(int i=0;i<ORDER;++i)position[order[i]]=i;
    for(int i=0;i<ORDER;++i)for(Mask h=g[order[i]];h;h^=first(h))
        actual[i]|=1u<<position[index_of(h)];
    memcpy(fill,actual,sizeof(fill));
    m=0;
    for(int v=0;v<ORDER;++v) {
        Bag& b=bags[v];++b.subtree;
        Mask after=~((2u<<v)-1u),near=b.sep=fill[v]&after;
        b.width=size(near);if(b.width>cap)return false;
        b.neighbors=actual[v]&after;
        m+=size(b.neighbors);
        int used=0;
        for(int i=ORDER-1;i>v;--i)if(near&(1u<<i))b.vertices[used++]=i;
        Mask internal=0,bad=0;
        for(int j=0,k=0;j<used;++j) {
            if(b.neighbors&(1u<<b.vertices[j]))bad|=1u<<j;
            for(int a=0;a<j;++a,++k)
                if(actual[b.vertices[a]]&(1u<<b.vertices[j]))internal|=1u<<k;
        }
        b.geometry={internal,uint8_t(used),0,uint8_t(bad),1,0};
        if(near) {
            int parent=index_of(near);
            bags[parent].children[bags[parent].count++]=v;
            bags[parent].subtree+=b.subtree;
            for(Mask h=near;h;h^=first(h))fill[index_of(h)]|=near&~first(h);
        }
    }
    return true;
}

static Mask keep_for(const Bag& b,const Bag& child,int v) {
    Mask needed=child.sep^(1u<<v),keep=0;
    for(int j=0;j<b.width;++j)
        if(needed&(1u<<b.vertices[j]))keep|=1u<<j;
    return keep;
}

static void combine_children(Bag *bags,int v) {
    Bag& b=bags[v];
    const Projection* maps[ORDER];
    for(int j=0;j<b.count;++j)
        maps[j]=projection(b.width,keep_for(b,bags[b.children[j]],v));
    const auto& legal=backward::schedule(b.geometry); // keep=0 lists all proper ranks
    for(int idx=0;idx<legal.length;++idx) {
        int r=legal.moves[idx].current;
        Mask retained=0,bad=forbidden[b.width][r][b.geometry.neighbors];
        uint32_t product[COEFFICIENTS];
        int used=0;
        for(int j=0;j<b.count;++j) {
            int id=b.children[j];
            const auto& pr=maps[j][r];
            retained|=pr.surviving_colors;
            multiply(product,used,values[id][pr.fresh].values,bags[id].subtree);
            used+=bags[id].subtree;
        }
        uint32_t *dst=values[v][r].values;
        uint32_t multiplier=size(retained|bad);
        dst[0]=multiplier*product[0];
        for(int k=1;k<=used;++k)dst[k]=product[k-1]+multiplier*product[k];
        dst[used+1]=1;
        for(Mask s=retained&~bad;s;s^=first(s)) {
            int color=index_of(s);
            used=0;
            for(int j=0;j<b.count;++j) {
                int id=b.children[j],rr=maps[j][r].old_color[color];
                multiply(product,used,values[id][rr].values,bags[id].subtree);
                used+=bags[id].subtree;
            }
            for(int k=0;k<=used;++k)dst[k]-=product[k];
        }
    }
}

static int run(const Mask *g,const int *order,int cap,int64_t *out) {
    backward::initialize_pairs();
    Bag bags[ORDER]={};
    int m=0,components=0,total=0;
    if(!prepare(g,order,cap,bags,m))return 6;
    uint32_t result[COEFFICIENTS]={1};
    for(int v=0;v<ORDER;++v) {
        Bag& b=bags[v];
        if(!b.count) {
            const auto& legal=backward::schedule(b.geometry);
            for(int j=0;j<legal.length;++j) {
                const auto& mv=legal.moves[j];
                uint32_t *row=values[v][mv.current].values;
                row[0]=mv.degree;row[1]=1;
            }
        } else if(b.count==1) {
            int id=b.children[0];
            b.geometry.keep=keep_for(b,bags[id],v);
            backward::advance(b.geometry,bags[id].subtree,values[id],values[v]);
        } else combine_children(bags,v);
        if(!b.sep) {
            ++components;
            multiply(result,total,values[v][0].values,b.subtree);
            total+=b.subtree;
        }
    }
    if(total!=ORDER)return 7;
    return quartic_lift::lift(m,components,result,out);
}
}
API int quartic_bag_lift(int m,int components,const uint32_t *mag,int64_t *out) {
    return quartic_lift::lift(m,components,mag,out);
}
static int evaluate(const Mask *g,const int *order,int cap,int64_t *out) {
    return quartic_bags::run(g,order,cap,out);
}
