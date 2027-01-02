/* Optional polynomial bases for small labeled graphs. The tables are generated
   by atlas_build.c. Records carry an explicit vertex permutation and class id. */
#include "atlas_file.h"

#define ATLAS_ID_BITS 20
#define ATLAS_ID_MASK ((1u<<ATLAS_ID_BITS)-1)

static const uint64_t *atlas7, *atlas8, *atlas9;
static const uint32_t *atlas10;
static const int32_t *poly7, *poly8, *poly9, *poly10;

int chrom_atlas_load(const char *directory,int level) {
    if (level!=9 && level!=10) return 1;
    atlas7=map_atlas_file(directory,"direct7.bin",(1u<<21)*sizeof(uint64_t));
    atlas8=map_atlas_file(directory,"link8.bin",1044u*128*sizeof(uint64_t));
    atlas9=map_atlas_file(directory,"link9.bin",12346u*256*sizeof(uint64_t));
    poly7=map_atlas_file(directory,"poly7.bin",1044u*8*sizeof(int32_t));
    poly8=map_atlas_file(directory,"poly8.bin",12346u*9*sizeof(int32_t));
    poly9=map_atlas_file(directory,"poly9.bin",274668u*10*sizeof(int32_t));
    if (!atlas7 || !atlas8 || !atlas9 || !poly7 || !poly8 || !poly9) return 2;
    if (level==10) {
        atlas10=map_atlas_file(directory,"link10.bin",274668ull*512*sizeof(uint32_t));
        poly10=map_atlas_file(directory,"poly10.bin",0);
        if (!atlas10 || !poly10) return 3;
    }
    return 0;
}

static unsigned reorder_bits(unsigned mask,uint64_t permutation) {
    unsigned result=0;
    for (;mask;mask&=mask-1) {
        int pos=__builtin_ctz(mask);
        result |= 1u<<((permutation>>(4*pos))&15);
    }
    return result;
}

static const int32_t *atlas_polynomial(uint64_t key,int n) {
    uint64_t a=atlas7[key&((1u<<21)-1)];
    unsigned id=a&ATLAS_ID_MASK;
    if (n==7) return poly7+id*8;
    unsigned mask=(key>>21)&127;
    uint64_t b=atlas8[id*128+reorder_bits(mask,a>>ATLAS_ID_BITS)];
    id=b&ATLAS_ID_MASK;
    if (n==8) return poly8+id*9;
    mask=(key>>28)&255;
    mask=(mask&128)|reorder_bits(mask&127,a>>ATLAS_ID_BITS);
    uint64_t c=atlas9[id*256+reorder_bits(mask,b>>ATLAS_ID_BITS)];
    id=c&ATLAS_ID_MASK;
    if (n==9) return poly9+id*10;
    mask=(key>>36)&511;
    mask=(mask&384)|reorder_bits(mask&127,a>>ATLAS_ID_BITS);
    mask=(mask&256)|reorder_bits(mask&255,b>>ATLAS_ID_BITS);
    id=atlas10[id*512+reorder_bits(mask,c>>ATLAS_ID_BITS)];
    return poly10+id*11;
}
