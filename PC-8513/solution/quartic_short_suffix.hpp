/* Conditional polynomials on at most seven remaining subquartic vertices.
   A coefficient of index r-j is at most binom(r,j)4^j. */
using ShortEight = uint16_t __attribute__((vector_size(16)));
static ShortEight short_rows[2][STATES];
static inline ShortEight shift_short(ShortEight a) {
    const ShortEight zeros{};
    return __builtin_shufflevector(zeros,a,0,8,9,10,11,12,13,14);
}

static void short_step(const Step& step,const ShortEight *source,ShortEight *target) {
    const LegalStore& legal=proper_ranks(step);
    const Move *map=color_map(step);
    for(int i=0;i<legal.length;++i) {
        const Move& m=map[legal.indices[i]];
        ShortEight base=source[m.main];
        ShortEight value=shift_short(base)+uint16_t(m.degree)*base;
        for(int j=0;j<m.count;++j)value-=source[m.extra[j]];
        target[m.current]=value;
    }
}

static void widen_short(const Step& step,const ShortEight *source,VectorRow *target) {
    const LegalStore& legal=proper_ranks(step);
    const Move *map=color_map(step);
    for(int i=0;i<legal.length;++i) {
        const Move& m=map[legal.indices[i]];
        const Eight base=__builtin_convertvector(source[m.main],Eight);
        const Eight zeros{};
        Eight value=__builtin_shufflevector(zeros,base,0,8,9,10,11,12,13,14)
                    +VectorWord(m.degree)*base;
        for(int j=0;j<m.count;++j)value-=__builtin_convertvector(source[m.extra[j]],Eight);
        VectorWord *out=target[m.current].words+1;
        memcpy(out,&value,sizeof(value));
        out[8]=1;
    }
}
