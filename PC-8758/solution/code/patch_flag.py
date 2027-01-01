# one-off: optional extra plane (compile with -DFLG=b): two-state waiting time. A slow site (flag=1) is attempted only in every Q-th sweep (option -Q), fast sites in every sweep;
# at each growth event the flag is redrawn, slow with probability 2^-b. Without FLG the generated code is unchanged.
import re
s=open('./src/rsos.c').read()
def rep(a,b,n=1):
    global s; assert a in s,a; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
rep('''#if MM==0
#define NP 1
#elif MM==1
#define NP 2
#else
#define NP 3
#endif''','''#if MM==0
#define NH 1
#elif MM==1
#define NH 2
#else
#define NH 3
#endif
#ifdef FLG
#define NP (NH+1) // height planes + flag plane
#else
#define NP NH
#endif''')
# kernels
i=s.index('// ---------- update kernel ----------'); j=s.index('typedef struct{RNG r; V*tmp; int id;'); k=s[i:j]
k=k.replace('''long i,V x0,RNG*r,V flip){''','''long i,V x0,RNG*r,V flip EPAR){''').replace('V a=own[i],t=','V a=own[NP*i],t=').replace('opp[i],t,0x60)','opp[NP*i],t,0x60)').replace('nb[j][i],t,0x60)','nb[j][NP*i],t,0x60)')
k=k.replace('V rn;RNDP(*r,rn); own[i]=_mm512_ternarylogic_epi64(a,ok,rn,0x78); // a ^ (ok&rn)','V rn;RNDP(*r,rn); FGATE(rn,own[NP*i+1]); V gr=_mm512_and_si512(ok,rn); own[NP*i]=_mm512_xor_si512(a,gr); FNEW(gr,own[NP*i+1]);')
k=k.replace('long i,V x0,V x1,RNG*r){','long i,V x0,V x1,RNG*r EPAR){').replace('own[2*i+1]','own[NP*i+1]').replace('own[2*i]','own[NP*i]').replace('opp[2*i+1]','opp[NP*i+1]').replace('opp[2*i]','opp[NP*i]').replace('nb[j][2*i+1]','nb[j][NP*i+1]').replace('nb[j][2*i]','nb[j][NP*i]')
k=k.replace('V rn;RNDP(*r,rn); V gr=_mm512_andnot_si512(bl,rn);','V rn;RNDP(*r,rn); FGATE(rn,own[NP*i+2]); V gr=_mm512_andnot_si512(bl,rn); FNEW(gr,own[NP*i+2]);')
k=k.replace('long i,V x0,V x1,V x2,RNG*r){','long i,V x0,V x1,V x2,RNG*r EPAR){'); k=re.sub(r'\[3\*i(\+\d)?\]',lambda m:'[NP*i'+(m.group(1) or '')+']',k)
k=k.replace('V rn;RNDP(*r,rn); V g=_mm512_and_si512(ok,rn);','V rn;RNDP(*r,rn); FGATE(rn,own[NP*i+3]); V g=_mm512_and_si512(ok,rn); FNEW(g,own[NP*i+3]);')
defs='''#ifdef FLG
#define EPAR ,V en
#define FGATE(rn,f) rn=_mm512_ternarylogic_epi64(rn,f,en,0xB0) // rn & (~f | en)
#if FLG==1
#define FDRAW(x) RND(*r,x)
#elif FLG==2
#define FDRAW(x) do{V _u;RND(*r,x);RND(*r,_u);x=_mm512_and_si512(x,_u);}while(0)
#else
#define FDRAW(x) do{V _u,_w;RND(*r,x);RND(*r,_u);RND(*r,_w);x=_mm512_ternarylogic_epi64(x,_u,_w,0x80);}while(0)
#endif
#define FNEW(gr,f) do{V _f;FDRAW(_f);f=_mm512_ternarylogic_epi64(gr,_f,f,0xCA);}while(0) // gr ? new : old
#else
#define EPAR
#define FGATE(rn,f)
#define FNEW(gr,f)
#endif
'''
s=s[:i]+defs+k+s[j:]
rep('long x4a,x4b; double *dummy; } TH;','long x4a,x4b; int en; double *dummy; } TH;')
# argument macros
rep('''#if NP==1
  V flip=_mm512_set1_epi64(c==0?-1:0);
#define XV(k) opp[k]
#define XW(k,dr) lperm(opp[k],0,dr)
#define RA r,flip
#elif NP==2
#define XV(k) opp[2*(k)],opp[2*(k)+1]
#define XW(k,dr) lperm(opp[2*(k)],0,dr),lperm(opp[2*(k)+1],0,dr)
#else
#define XV(k) opp[3*(k)],opp[3*(k)+1],opp[3*(k)+2]
#define XW(k,dr) lperm(opp[3*(k)],0,dr),lperm(opp[3*(k)+1],0,dr),lperm(opp[3*(k)+2],0,dr)
#endif
#ifndef RA
#define RA r
#endif''','''#ifdef FLG
  const V en=_mm512_set1_epi64(t->en?-1:0);
#define EARG ,en
#else
#define EARG
#endif
#if NH==1
  V flip=_mm512_set1_epi64(c==0?-1:0);
#define XV(k) opp[NP*(k)]
#define XW(k,dr) lperm(opp[NP*(k)],0,dr)
#define RA r,flip EARG
#elif NH==2
#define XV(k) opp[NP*(k)],opp[NP*(k)+1]
#define XW(k,dr) lperm(opp[NP*(k)],0,dr),lperm(opp[NP*(k)+1],0,dr)
#else
#define XV(k) opp[NP*(k)],opp[NP*(k)+1],opp[NP*(k)+2]
#define XW(k,dr) lperm(opp[NP*(k)],0,dr),lperm(opp[NP*(k)+1],0,dr),lperm(opp[NP*(k)+2],0,dr)
#endif
#ifndef RA
#define RA r EARG
#endif''')
rep('''#if NP==1
  V flip=_mm512_set1_epi64(c==0?-1:0);
#endif
  for(int y=xa''','''#ifdef FLG
  const V en=_mm512_set1_epi64(t->en?-1:0);
#endif
#if NH==1
  V flip=_mm512_set1_epi64(c==0?-1:0);
#endif
  for(int y=xa''')
rep('for(int w=0;w<8;w++){uint64_t d=0;for(int p=0;p<NP;p++)d|=cur[p][w]^pv[p][w];','for(int w=0;w<8;w++){uint64_t d=0;for(int p=0;p<NH;p++)d|=cur[p][w]^pv[p][w];')
i=s.index('INL void decode_step('); j=s.index('INL const V* sitep('); k=s[i:j].replace('#if NP==1','#if NH==1').replace('#elif NP==2','#elif NH==2'); s=s[:i]+k+s[j:]
rep('''#ifdef HASHRNG
#define SETSTEP(u) hk_step=(u)
#else
#define SETSTEP(u) (void)(u)
#endif''','''static int QF=8; // slow sites are attempted in sweeps with index = 0 mod QF
#ifdef HASHRNG
#define SETSTEP(u) do{hk_step=(u);t->en=(((u)>>1)%QF)==0;}while(0)
#else
#define SETSTEP(u) do{t->en=(((u)>>1)%QF)==0;}while(0)
#endif''')
rep('else if(!strcmp(a,"-check"))','else if(!strcmp(a,"-Q"))QF=atoi(v),i++; else if(!strcmp(a,"-check"))')
rep('sprintf(hd,"rsos D=%d MM=%d PM=%d','sprintf(hd,"rsos Q=%d D=%d MM=%d PM=%d'); rep('seed=%llu ncol=%d cols=t,h,w2,w3,w4",D,MM','seed=%llu ncol=%d cols=t,h,w2,w3,w4",QF,D,MM')
# distinct salt for every textual RND call in the hashed debug stream
rep('_mm512_set1_epi64((long long)((hk_step<<40)^((uint64_t)(hk_row*n1+i)<<3)))','_mm512_set1_epi64((long long)(((uint64_t)__COUNTER__<<57)^(hk_step<<36)^((uint64_t)(hk_row*n1+i)<<3)))')
open('./src/rsos.c','w').write(s)
