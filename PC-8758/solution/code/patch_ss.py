# one-off patch of rsos.c: add the single-step (hypercubic stacking) model as MM=0, 1 bit per site
p='./src/rsos.c'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("#if MM==1\n#define NP 2\n#else\n#define NP 3\n#endif","#if MM==0\n#define NP 1\n#elif MM==1\n#define NP 2\n#else\n#define NP 3\n#endif")
rep("// Heights are stored modulo 4","// MM=0 selects the single-step model: |h_i-h_j|=1 for all neighbours, a local minimum grows by 2 (1 bit per site, h=2a+parity mod 4).\n// Heights are stored modulo 4")
rep("// ---------- update kernel ----------\n#if MM==1","""// ---------- update kernel ----------
#if MM==0
INL void vsite(V*own,const V*opp,const V*const*nb,long i,V x0,RNG*r,V flip){ // ok = AND_j (b_j ^ a ^ flip), flip=~0 on the even sublattice
  V a=own[i],t=_mm512_xor_si512(a,flip); V ok=_mm512_xor_si512(x0,t); ok=_mm512_ternarylogic_epi64(ok,opp[i],t,0x60);
#pragma unroll
  for(int j=0;j<NB;j++)ok=_mm512_ternarylogic_epi64(ok,nb[j][i],t,0x60); // ok & (b^t)
  V rn;RND(*r,rn); own[i]=_mm512_ternarylogic_epi64(a,ok,rn,0x78); // a ^ (ok&rn)
}
#elif MM==1""")
rep("#if NP==2\n#define XV(k) opp[2*(k)],opp[2*(k)+1]","#if NP==1\n  V flip=_mm512_set1_epi64(c==0?-1:0);\n#define XV(k) opp[k]\n#define XW(k,dr) lperm(opp[k],0,dr)\n#define RA r,flip\n#elif NP==2\n#define XV(k) opp[2*(k)],opp[2*(k)+1]")
rep("  if(o==0){ vsite(own,opp,nb,0,XW(n1-1,-1),r); for(long i=1;i<n1;i++)vsite(own,opp,nb,i,XV(i-1),r);}\n  else { for(long i=0;i<n1-1;i++)vsite(own,opp,nb,i,XV(i+1),r); vsite(own,opp,nb,n1-1,XW(0,1),r);}",
"#ifndef RA\n#define RA r\n#endif\n  if(o==0){ vsite(own,opp,nb,0,XW(n1-1,-1),RA); for(long i=1;i<n1;i++)vsite(own,opp,nb,i,XV(i-1),RA);}\n  else { for(long i=0;i<n1-1;i++)vsite(own,opp,nb,i,XV(i+1),RA); vsite(own,opp,nb,n1-1,XW(0,1),RA);}")
# decode step: for NP==1 the parity of the 'from' site is encoded in which array the pointer belongs to
rep("INL void decode_step(U8*u,const V*from,const V*to){ // u += h(to)-h(from)\n#if NP==2","INL void decode_step(U8*u,const V*from,const V*to,int pf){ // u += h(to)-h(from); pf = parity of the from site\n#if NP==1\n  uint64_t up[8]; _mm512_storeu_si512(up,_mm512_ternarylogic_epi64(from[0],to[0],_mm512_set1_epi64(pf?0:-1),0x96)); const V m1=_mm512_set1_epi8(-1),two=_mm512_set1_epi8(2);\n  for(int k=0;k<8;k++){V w=_mm512_add_epi8(u->v[k],m1);u->v[k]=_mm512_mask_add_epi8(w,_cvtu64_mask64(up[k]),w,two);} // +1 if up else -1\n#elif NP==2")
import re
# add parity arguments to the callers
rep("if(x2)decode_step(&rs,sitep(row-str[1],0,par^1),sitep(row,0,par));","if(x2)decode_step(&rs,sitep(row-str[1],0,par^1),sitep(row,0,par),par^1);")
rep("if(x1)decode_step(&u,sitep(row,x1-1,par),sitep(row,x1,par));","if(x1)decode_step(&u,sitep(row,x1-1,par),sitep(row,x1,par),(x1-1+par)&1);")
rep("decode_step(&c,sitep(row,l[0]-1,par),sitep(row,0,par));","decode_step(&c,sitep(row,l[0]-1,par),sitep(row,0,par),(l[0]-1+par)&1);")
rep("decode_step(&h,sitep(rw,0,pr),sitep(rw+str[j],0,pr^1));","decode_step(&h,sitep(rw,0,pr),sitep(rw+str[j],0,pr^1),pr);")
rep("for(int x=1;x<l[0];x++)decode_step(&u,sitep(0,x-1,0),sitep(0,x,0));","for(int x=1;x<l[0];x++)decode_step(&u,sitep(0,x-1,0),sitep(0,x,0),(x-1)&1);")
rep("decode_step(&u,sitep(0,l[0]-1,0),to);","decode_step(&u,sitep(0,l[0]-1,0),to,(l[0]-1)&1);")
rep("for(int x=1;x<l[j];x++)decode_step(&u,sitep((x-1)*str[j],0,(x-1)&1),sitep(x*str[j],0,x&1));","for(int x=1;x<l[j];x++)decode_step(&u,sitep((x-1)*str[j],0,(x-1)&1),sitep(x*str[j],0,x&1),(x-1)&1);")
rep("decode_step(&u,sitep((l[j]-1)*str[j],0,(l[j]-1)&1),to);","decode_step(&u,sitep((l[j]-1)*str[j],0,(l[j]-1)&1),to,(l[j]-1)&1);")
rep("decode_step(&u,sitep((z-1)*str[D-1],0,(z-1)&1),sitep(z*str[D-1],0,z&1));","decode_step(&u,sitep((z-1)*str[D-1],0,(z-1)&1),sitep(z*str[D-1],0,z&1),(z-1)&1);")
rep("if((rl[k]>>6)==w&&((d>>(rl[k]&63))&1))Habs[k]++;","if((rl[k]>>6)==w&&((d>>(rl[k]&63))&1))Habs[k]+=(MM==0)?2:1;")
open(p,'w').write(s); print('ok')
