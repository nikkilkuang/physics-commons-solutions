/* Optional positive-polynomial base case for seven to nine active vertices. */
#include "atlas_file.h"
static const uint64_t *base7_links, *base8_links;
static const uint32_t *base9_ids;
static const int32_t *base_polys[10];
static unsigned char base_subset[4096][16];

int chrom_base9_load(const char *directory) {
    if (base9_ids) return 0;
    base7_links=map_atlas_file(directory,"base7.bin",(1u<<21)*sizeof(uint64_t));
    base8_links=map_atlas_file(directory,"base8.bin",1044u*128*sizeof(uint64_t));
    base_polys[7]=map_atlas_file(directory,"poly7.bin",1044u*8*sizeof(int32_t));
    base_polys[8]=map_atlas_file(directory,"poly8.bin",12346u*9*sizeof(int32_t));
    base_polys[9]=map_atlas_file(directory,"poly9.bin",274668u*10*sizeof(int32_t));
    if (!base7_links || !base8_links || !base_polys[7] || !base_polys[8] || !base_polys[9]) return 1;
    for (unsigned order=0;order<4096;order++) for (unsigned m=1;m<16;m++) {
        unsigned i=__builtin_ctz(m);
        base_subset[order][m]=base_subset[order][m&(m-1)]|(1u<<((order>>(3*i))&7));
    }
    base9_ids=map_atlas_file(directory,"base9.bin",12346u*256*sizeof(uint32_t));
    return base9_ids ? 0 : 1;
}

static unsigned base_map(uint64_t link,unsigned mask) {
    return base_subset[(link>>14)&4095][mask&15] | base_subset[(link>>26)&4095][(mask>>4)&15];
}

static void base9_polynomial(uint64_t key,int n,Poly *out) {
    uint64_t seven=base7_links[key&((1u<<21)-1)];
    unsigned id=seven&16383;
    if (n>=8) {
        uint64_t eight=base8_links[128*id+base_map(seven,(key>>21)&127)];
        id=eight&16383;
        if (n==9) {
            unsigned neighbors=base_map(eight,base_map(seven,(key>>28)&255));
            id=base9_ids[256*id+neighbors];
        }
    }
    const int32_t *p=base_polys[n]+(n+1)*id;
    memset(out,0,sizeof(*out));
    for (int i=0;i<=n;i++) out->a[i]=((n-i)&1)?-p[i]:p[i];
}
