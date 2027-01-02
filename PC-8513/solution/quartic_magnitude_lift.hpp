/* Reconstruct chromatic coefficients from their signed magnitudes modulo 2^32. */
namespace quartic_lift {
using Signed=__int128;
static int lift(int m,int components,const uint32_t *mag,int64_t *out) {
    const uint64_t base=UINT64_C(1)<<32;
    if(m>38)return 6;
    Signed rest[2]={0,0};
    if(m>34) {
        uint64_t upper=1;
        for(int i=0;i<ORDER;++i)upper*=i<components?4:3;
        if(upper>=base)return 6;
        for(int j=0;j<2;++j) {
            int q=3+j;
            Signed provisional=0;
            for(int i=ORDER;i>=0;--i) {
                Signed x=mag[i];
                provisional=q*provisional+(((ORDER-i)&1)?-x:x);
            }
            Signed actual=uint32_t(provisional);
            rest[j]=(actual-provisional)/Signed(base);
        }
    }
    for(int i=0;i<=ORDER;++i) {
        int sign=((ORDER-i)&1)?-1:1;
        unsigned t=0;
        if(rest[0]||rest[1]) {
            for(;t<12;++t) {
                Signed signed_digit=sign*int(t);
                if((rest[0]-signed_digit)%3==0 && (rest[1]-signed_digit)%4==0) {
                    rest[0]=(rest[0]-signed_digit)/3;
                    rest[1]=(rest[1]-signed_digit)/4;
                    break;
                }
            }
            if(t>=12)return 8;
        }
        out[i]=sign*int64_t(uint64_t(mag[i])+base*t);
    }
    return rest[0]||rest[1]?8:0;
}

}
