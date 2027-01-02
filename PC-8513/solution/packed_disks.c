/* Exact positive certificates for batches of degree <=16 polynomials.
   Every graph not certified by the narrower arithmetic uses the original
   128-bit calculation, including its common-factor and fallback handling. */
#define disk_batch disk_batch_reference
#include "disks.c"
#undef disk_batch

typedef int64_t I;
typedef I Lane __attribute__((vector_size(64)));
#define LANES 8
#ifdef PACKED_QUARTIC_NINETEEN
#define ORDER 19
#define INPUT_BOUND INT64_C(137438953472)
#define QUOTIENT_BOUND INT64_C(4398046511104)
#else
#define ORDER 16
#define INPUT_BOUND INT64_C(4294967296)
#define QUOTIENT_BOUND INT64_C(68719476736)
#endif
#ifdef PACKED_SPLIT_PRODUCT
#define WIDTH 50
#else
#define WIDTH 28
#endif

static Lane lane_max(Lane a,Lane b) {Lane m=(a>b);return (a&m)|(b&~m);}
static Lane lane_abs(Lane a) {Lane m=a>>63;return (a^m)-m;}
static Lane constant(I x) {return (Lane){x,x,x,x,x,x,x,x};}

#ifdef PACKED_SPLIT_PRODUCT
/* With B=2^25, this is floor(hx*ly+hy*lx)/B plus hx*hy.
   Its distance from the exact product xy/B^2 is strictly less than two. */
static Lane split_product(Lane x,Lane y) {
    const Lane mask=constant((INT64_C(1)<<25)-1);
    Lane hx=x>>25,hy=y>>25;
    Lane cross=hx*(y&mask)+hy*(x&mask);
    return hx*hy+(cross>>25);
}
#endif

/* Q=P/(q(q-1)). The division and every input bound are checked explicitly.
   If |P_j|<=2^32 then |Q_j|<=16*2^32. The translation sum at center 2
   has absolute coefficient sum at most (3^(15)-1)/2 times this bound. */
static int quotient(const I *p,int n,I *q,int *degree) {
    if(n<2||p[0]||p[n]!=1)return 0;
    for(int j=0;j<=n;j++)if(p[j]<-INPUT_BOUND||p[j]>INPUT_BOUND)return 0;
    I s=0;
    for(int j=n;j>=2;j--) {s+=p[j];q[j-2]=s;}
    if(p[1]+s!=0)return 0;
    int d=n-2;
    for(int root=2;root<=3;root++)while(d>0) {
        I trial[ORDER+1],summand,value;
        int fits=1;
        trial[d-1]=q[d];
        for(int j=d-1;j>0;j--) {
            if(__builtin_mul_overflow(trial[j],(I)root,&summand)||
               __builtin_add_overflow(q[j],summand,trial+j-1)||
               trial[j-1]<-QUOTIENT_BOUND||trial[j-1]>QUOTIENT_BOUND) {fits=0;break;}
        }
        if(!fits||__builtin_mul_overflow(trial[0],(I)root,&summand)||
           __builtin_add_overflow(q[0],summand,&value)||value)break;
        memcpy(q,trial,d*sizeof(I));--d;
    }
    *degree=d;return 1;
}

static void binomials(I translate[4][ORDER+1][ORDER+1],Wide powers[4][ORDER+1],int n) {
    for(int c=0;c<4;c++) {
        const int center=c==3?1:c;
        for(int i=0;i<=n;i++) {
            translate[c][i][i]=1;
            for(int j=i-1;j>=0;j--)
                translate[c][i][j]=translate[c][i][j+1]*center*(j+1)/(i-j);
        }
        const int num=c==3?19:c==2?13:25,den=c==1?7:6;
        powers[c][0]=1;
        for(int j=0;j<n;j++)powers[c][0]*=den;
        for(int j=1;j<=n;j++)powers[c][j]=powers[c][j-1]/den*num;
    }
}

static unsigned filter(I q[LANES][ORDER+1],int d,int c,unsigned live,const int *degrees,
                       I translate[4][ORDER+1][ORDER+1],Wide powers[4][ORDER+1]) {
#ifdef PACKED_QUARTIC_NINETEEN
    /* Center two is unused by the packed comparisons. Translation at centers
       zero and one fits signed 64 bits under the extended quotient bound. */
    if(c==2)return 0;
#endif
    Lane a[ORDER+1],next[ORDER+1],err=constant(0),eligible=constant(0),terms=constant(d+1);
    for(int i=0;i<=d;i++)a[i]=constant(0);
    for(int k=0;k<LANES;k++)if(live&(1u<<k)) {
        Wide scaled[ORDER+1]; Natural maximum=0;
        int offset=d-degrees[k];terms[k]=degrees[k]+1;
        for(int j=0;j<=d;j++) {
            I b=0;
            if(j>=offset)for(int i=j-offset;i<=degrees[k];i++)b+=q[k][i]*translate[c][i][j-offset];
            scaled[j]=(Wide)b*powers[c][j];
            if(mag(scaled[j])>maximum)maximum=mag(scaled[j]);
        }
        int shift=bit_length(maximum)-WIDTH;if(shift<0)shift=0;
        for(int j=0;j<=d;j++) {
            I v=(I)(mag(scaled[j])>>shift);a[j][k]=scaled[j]<0?-v:v;
        }
        err[k]=(shift!=0);eligible[k]=-1;
    }
    unsigned passed=0;
    for(int pass=0;pass<=7;pass++) {
        Lane maximum=lane_abs(a[d]),tail=constant(0);
        for(int j=0;j<d;j++) {Lane z=lane_abs(a[j]);tail+=z;maximum=lane_max(maximum,z);}
        eligible &= (maximum>err);
        /* Do not multiply the potentially large error of an abandoned
           lane by its term count in the dominance test. */
        err &= eligible;
        Lane ok=eligible & (lane_abs(a[d])>tail+terms*err);
        eligible &= ~ok;
        unsigned active=0;
        for(int k=0;k<LANES;k++) {
            if(ok[k])passed|=1u<<k;
            if(eligible[k])active|=1u<<k;
        }
        if(!active||pass==7)break;
        /* Inactive lanes still go through the arithmetic. Zeroing their error
           keeps every product within the same proven bound as an active lane. */
        err &= eligible;
        Lane biggest=constant(0);
        for(int i=0;i<=d;i++) {
            Lane sum=constant(0);
            int first=2*i>d?2*i-d:0;
            for(int j=first;j<i;j++) {
#ifdef PACKED_SPLIT_PRODUCT
                Lane v=split_product(a[j],a[2*i-j]);
#else
                Lane v=a[j]*a[2*i-j];
#endif
                sum=(j&1)?sum-v:sum+v;
            }
#ifdef PACKED_SPLIT_PRODUCT
            Lane diag=split_product(a[i],a[i]);
#else
            Lane diag=a[i]*a[i];
#endif
            next[i]=2*sum+((i&1)?-diag:diag);
            biggest=lane_max(biggest,lane_abs(next[i]));
        }
#ifdef PACKED_SPLIT_PRODUCT
        Lane newerr=terms*(3*err+constant(2));
        eligible &= biggest>newerr;
        newerr &= eligible;
        Lane down=constant(0),up=constant(0);
        for(int k=0;k<LANES;k++)if(biggest[k]) {
            int length=64-__builtin_clzll((uint64_t)biggest[k]);
            if(length>WIDTH)down[k]=length-WIDTH;
            else up[k]=WIDTH-length;
        }
        Lane one=constant(1),mask=(one<<down)-one;
        err=((newerr>>down)+(((newerr&mask)!=0)&one)+((down!=0)&one))<<up;
        for(int j=0;j<=d;j++) {
            Lane sign=next[j]>>63;
            a[j]=((((lane_abs(next[j])>>down)<<up)^sign)-sign);
        }
#else
        Lane newerr=terms*(2*maximum*err+err*err),shift=constant(0);
        for(int k=0;k<LANES;k++)if(biggest[k]) {
            int bits=64-__builtin_clzll((uint64_t)biggest[k]);
            shift[k]=bits>WIDTH?bits-WIDTH:0;
        }
        Lane one=constant(1),mask=(one<<shift)-one;
        err=(newerr>>shift)+(((newerr&mask)!=0)&one)+((shift!=0)&one);
        for(int j=0;j<=d;j++) {
            Lane sign=next[j]>>63;
            a[j]=((lane_abs(next[j])>>shift)^sign)-sign;
        }
#endif
    }
    return passed;
}

/* mode=0 tries the common interior disk only. mode=1 also tries the two
   separate disks for all lanes that remain. The output is a sufficient
   proof of both strict comparisons or a request for the reference checker. */
int packed_first_pass(const int64_t *p,int n,int count,int mode,uint8_t *accepted) {
    if(n<2||n>ORDER||count<0||(mode!=0&&mode!=1))return 1;
    I translate[4][ORDER+1][ORDER+1]={0};Wide scales[4][ORDER+1];
    int d=n-2;binomials(translate,scales,d);
    for(int start=0;start<count;start+=LANES) {
        I q[LANES][ORDER+1];int degrees[LANES];unsigned valid=0;
        int size=count-start>=LANES?LANES:count-start;
        for(int k=0;k<size;k++)if(quotient(p+(size_t)(start+k)*(n+1),n,q[k],degrees+k))valid|=1u<<k;
        unsigned ok=filter(q,d,3,valid,degrees,translate,scales);
        if(mode&&ok!=valid) {
            unsigned a=filter(q,d,0,valid&~ok,degrees,translate,scales);
            if(a)ok|=filter(q,d,1,a,degrees,translate,scales);
        }
        for(int k=0;k<size;k++)accepted[start+k]=(ok>>k)&1;
    }
    return 0;
}

int disk_batch(const int64_t *input,int n,int count,uint8_t *flags) {
    if(n<2||n>ORDER||count<=0)return disk_batch_reference(input,n,count,flags);
    uint8_t *acc=malloc((size_t)count);
    if(!acc)return disk_batch_reference(input,n,count,flags);
    int status=packed_first_pass(input,n,count,1,acc),left=0;
    if(status){free(acc);return disk_batch_reference(input,n,count,flags);}
    for(int i=0;i<count;i++)left+=!acc[i];
    if(!left){memset(flags,0,count);free(acc);return 0;}
    I *selected=malloc((size_t)(n+1)*left*sizeof(I));uint8_t *fb=malloc((size_t)left);
    if(!selected||!fb){free(selected);free(fb);free(acc);return disk_batch_reference(input,n,count,flags);}
    int j=0;
    for(int i=0;i<count;i++)if(!acc[i]) {
        memcpy(selected+(size_t)j*(n+1),input+(size_t)i*(n+1),(n+1)*sizeof(I));j++;
    }
    status=disk_batch_reference(selected,n,left,fb);
    if(!status) {
        j=0;for(int i=0;i<count;i++)flags[i]=acc[i]?0:fb[j++];
    }
    free(acc);free(fb);free(selected);return status;
}
