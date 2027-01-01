# derive dp.c (zero-temperature directed polymer, 8-bit energies) from rsos.c: shared geometry / DFT / output code, new kernel + measurement
s=open('./src/rsos_template_for_dp.c').read()
def cut(a,b,new,src):
    i=src.index(a); j=src.index(b,i); return src[:i]+new+src[j:]
s=s[s.index("#define _GNU_SOURCE"):]
s='''// dp.c - zero-temperature directed polymer E(x,t+1) = min_{y nn x} E(y,t) + eps(x,t+1) on a periodic L^D transverse lattice.
// Sites of parity t live at time t: one time step updates one sublattice from the other; one "sweep" = 2 time steps.
// 8-bit energies relative to a running global offset (range checked every step); 64 byte lanes = virtual nodes x replicas.
// Generated from rsos.c by mkdp.py (geometry, DFT and output code are shared).
'''+s
s=s.replace("#ifndef MM\n#define MM 1\n#endif\n#if MM==1\n#define NP 2\n#else\n#define NP 3\n#endif\n","#define NP 1\n#define MM 0\n#define LN 64\n")
# lanes: 6 bits; group A = bits 0-3 (vpshufb), group B = bits 4-5 (128-bit lanes)
s=s.replace("if(tot>9)die(\"too many lanes\"); R=1<<(9-tot);","if(tot>6)die(\"too many lanes\"); R=1<<(6-tot);")
s=s.replace("int eR=9-tot, topfree=9-eR; // usable lane bits 0..topfree-1","int eR=6-tot, topfree=6-eR;").replace("int capA=topfree<6?topfree:6, capB=topfree-capA; // group A bits [0,capA), group B bits [6,6+capB)","int capA=topfree<4?topfree:4, capB=topfree-capA;")
s=s.replace("int pa=0,pb=6;","int pa=0,pb=4;")
s=cut("  for(int j=0;j<D;j++){ if(s[j]==1){ptype[j]=0;continue;}","// ---------- rng",'''  for(int j=0;j<D;j++){ if(s[j]==1){ptype[j]=0;continue;}
    if(q[j]<4){ptype[j]=1; int8_t P[64],Mi[64]; for(int b=0;b<64;b++){int bb=b&15,n=(bb>>q[j])&(s[j]-1),base=bb&~((s[j]-1)<<q[j]); P[b]=base|(((n+1)&(s[j]-1))<<q[j]); Mi[b]=base|(((n+s[j]-1)&(s[j]-1))<<q[j]);} ixP[j]=_mm512_loadu_si512(P);ixM[j]=_mm512_loadu_si512(Mi);}
    else {ptype[j]=2; int64_t P[8],Mi[8]; int qq=q[j]-3; for(int w=0;w<8;w++){int n=(w>>qq)&(s[j]-1); int base=w&~((s[j]-1)<<qq); P[w]=base|(((n+1)&(s[j]-1))<<qq); Mi[w]=base|(((n+s[j]-1)&(s[j]-1))<<qq);} ixP[j]=_mm512_loadu_si512(P);ixM[j]=_mm512_loadu_si512(Mi);} }
}
''',s)
s=cut("  if(ptype[j]==1){\n    if(dir>0) return","  return _mm512_permutexvar","  if(ptype[j]==1) return _mm512_shuffle_epi8(v,dir>0?ixP[j]:ixM[j]);\n",s)
# kernel
s=cut("#if MM==1\n#define NBR","typedef struct{RNG r;",'''static V nT1,nT2,subv; static int cshift; // noise eps = T1[low nibble]+T2[high nibble]; cshift: global offset subtracted this step
typedef struct{V mn,mx;} EX;
INL void vsite(V*own,const V*opp,const V*const*nb,long i,V x0,RNG*r,V sub,EX*ex){
  V m=_mm512_min_epu8(x0,opp[i]);
#pragma unroll
  for(int j=0;j<NB;j++)m=_mm512_min_epu8(m,nb[j][i]);
  V rn;RND(*r,rn); const V f=_mm512_set1_epi8(15);
  V e=_mm512_add_epi8(_mm512_shuffle_epi8(nT1,_mm512_and_si512(rn,f)),_mm512_shuffle_epi8(nT2,_mm512_and_si512(_mm512_srli_epi16(rn,4),f)));
  m=_mm512_adds_epu8(m,e); m=_mm512_subs_epu8(m,sub); ex->mn=_mm512_min_epu8(ex->mn,m); ex->mx=_mm512_max_epu8(ex->mx,m); own[i]=m;
}
''',s)
s=s.replace("typedef struct{RNG r; V*tmp; int id; long x4a,x4b; double *dummy; } TH;","typedef struct{RNG r; EX ex; V*tmp; int id; long x4a,x4b; double *dummy; } TH;")
s=s.replace("INL void do_row(TH*t,RNG*r,int c,long row,const int*x,int o){","INL void do_row(TH*t,RNG*r,int c,long row,const int*x,int o,V sub,EX*ex){")
s=cut("#if NP==2\n#define XV(k)","  if(o==0){ vsite","#define XV(k) opp[k]\n#define XW(k,dr) lperm(opp[k],0,dr)\n",s)
s=cut("  if(o==0){ vsite","// one half sweep",'''  if(o==0){ vsite(own,opp,nb,0,XW(n1-1,-1),r,sub,ex); for(long i=1;i<n1;i++)vsite(own,opp,nb,i,XV(i-1),r,sub,ex);}
  else { for(long i=0;i<n1-1;i++)vsite(own,opp,nb,i,XV(i+1),r,sub,ex); vsite(own,opp,nb,n1-1,XW(0,1),r,sub,ex);}
}
''',s)
s=s.replace("RNG r=t->r; int lo[D]","RNG r=t->r; EX ex={_mm512_set1_epi8((char)255),_mm512_setzero_si512()}; V sub=subv; int lo[D]")
s=s.replace("do_row(t,&r,c,row,x,(c+par)&1);","do_row(t,&r,c,row,x,(c+par)&1,sub,&ex);").replace("  t->r=r;\n}","  t->r=r; t->ex=ex;\n}")
s=cut("static uint64_t pv[NP][8];","// ---------- measurement",'''static long long Eoff[64]; static int*rl; static void ref_update(void){} static int gmin,gmax; static int cs[64];
static void step_end(void){ // serial: check the 8-bit range of every replica, choose its offset for the next step
  V a=th[0].ex.mn,b=th[0].ex.mx; for(int k=1;k<T;k++){a=_mm512_min_epu8(a,th[k].ex.mn);b=_mm512_max_epu8(b,th[k].ex.mx);} uint8_t x[64],y[64],sb[64];_mm512_storeu_si512(x,a);_mm512_storeu_si512(y,b); int g=64/R; gmin=255;gmax=0;
  for(int k=0;k<R;k++){ int mn=255,mx=0;for(int i=k*g;i<(k+1)*g;i++){if(x[i]<mn)mn=x[i];if(y[i]>mx)mx=y[i];}
    if(mn<=0||mx>=255)die("8-bit range exceeded"); Eoff[k]+=cs[k]; if(mn<gmin)gmin=mn; if(mx>gmax)gmax=mx; int c=(mn+mx)/2-120; int nmx=mx+nmaxe; if(c<0)c=0; if(c>mn-1)c=mn-1; if(nmx-c>=255)die("8-bit range too small"); cs[k]=c; for(int i=k*g;i<(k+1)*g;i++)sb[i]=c; }
  subv=_mm512_loadu_si512(sb); }
''',s)
s=s.replace("static V nT1,nT2,subv; static int cshift;","static V nT1,nT2,subv; static int nmaxe;")
s=s.replace("static uint64_t pv","").replace("memset(pv,0,sizeof(pv)); ","for(int k=0;k<64;k++){Eoff[k]=0;cs[k]=0;}subv=_mm512_setzero_si512();for(int c=0;c<2;c++)for(long i=0;i<(long)(nrow*n1);i++)A[c][i]=_mm512_set1_epi8(60); ")
# measurement
s=cut("typedef struct{V v[8];} U8;","// ---------- partial DFT",'''INL const V* sitep(long row,int x1,int par){return A[(x1+par)&1]+(row*n1+(x1>>1));}
typedef struct{int za,zb; int64_t hist[64][256]; } MJ; static int check_closure=0; static long closure_errors=0; static int shiftv[64];
static void meas_slices(MJ*m){ // sublattice 1 is the active one after a full sweep
  memset(m->hist,0,sizeof(m->hist)); int nb1=mb[0]; int16_t*r16=aligned_alloc(64,(size_t)nb1*128); const V c128=_mm512_set1_epi16(128); int g=64/R; static __thread uint32_t H[4][256];
  for(int z=m->za;z<m->zb;z++){ int x[D]; memset(x,0,sizeof(x)); x[D-1]=z;
    for(;;){ long row=0;int par=0;for(int j=1;j<D;j++){row+=x[j]*str[j];par+=x[j];} par&=1; long bb=0,bm=nb1; for(int j=1;j<D;j++){bb+=bm*(x[j]/bs);bm*=mb[j];} memset(r16,0,(size_t)nb1*128);
      for(int x2=0;x2<l[1];x2++,row+=str[1],par^=1){ const V*w=A[1]+row*n1; int o=(1+par)&1;
        for(int i=0;i<n1;i++){ V v=w[i]; int x1=2*i+o; V*acc=(V*)(r16+(long)(x1/bs)*64); acc[0]=_mm512_add_epi16(acc[0],_mm512_sub_epi16(_mm512_cvtepu8_epi16(_mm512_castsi512_si256(v)),c128)); acc[1]=_mm512_add_epi16(acc[1],_mm512_sub_epi16(_mm512_cvtepu8_epi16(_mm512_extracti64x4_epi64(v,1)),c128)); }
        const uint8_t*p=(const uint8_t*)w; long nn=(long)n1*64;
        if(R==1){ memset(H,0,sizeof(H)); for(long i=0;i<nn;i+=4){H[0][p[i]]++;H[1][p[i+1]]++;H[2][p[i+2]]++;H[3][p[i+3]]++;} for(int e=0;e<256;e++)m->hist[0][e]+=(int64_t)H[0][e]+H[1][e]+H[2][e]+H[3][e]; }
        else for(long i=0;i<nn;i++)m->hist[(i&63)/g][p[i]]++;
        if((x2+1)%bs==0){ long b0=bb+nb1*(long)(x2/bs); for(int b=0;b<nb1;b++){int32_t*dst=BA+(b0+b)*64;const int16_t*sr=r16+(long)b*64; for(int i=0;i<64;i++)dst[i]+=sr[i];} memset(r16,0,(size_t)nb1*128);} }
      int j=2; for(;j<D-1;j++){ if(x[j]+1<l[j])break; x[j]=0; } if(j>=D-1)break; x[j]++; } }
  free(r16);
}
static MJ*mj; static void meas_prepare(void){memset(BA,0,(size_t)mbtot*64*4);}
''',s)
s=cut("  int64_t S2[256]={0}","  double Vd=pow","  int nn=64/R;",s) if False else s
i=s.index("static void meas_finish("); j=s.index("    int c=0; o[c++]=t;",i)
s=s[:i]+'''static void meas_finish(long t,FILE*fo,int nav){
  int nn=64/R; double Vd=pow(L,D)/2; long nbl=1;for(int j=0;j<D;j++)nbl*=M; double ibv=2*pow(bs,-D); double*o=malloc(ncol*sizeof(double)); float*C1=malloc(nbl*4),*C2=malloc(nbl*4);
  for(int k=0;k<R;k++){ double s1=0,e2=0,e3=0,e4=0; double hh[256]; for(int e=0;e<256;e++){hh[e]=0;for(int q_=0;q_<T;q_++)if(mj[q_].zb>mj[q_].za)hh[e]+=mj[q_].hist[k][e]; double u=e-128.0; s1+=hh[e]*u;e2+=hh[e]*u*u;e3+=hh[e]*u*u*u;e4+=hh[e]*u*u*u*u;} double cn=0;for(int e=0;e<256;e++)cn+=hh[e]; if(cn!=Vd)die("count"); double m1=s1/Vd; e2/=Vd;e3/=Vd;e4/=Vd;
    if(bs>1){ for(long b=0;b<mbtot;b++){const int32_t*w=BA+b*64;float*dst=Bf+goff[b];for(int c=0;c<nn;c++){int lane=c|rl[k];dst[gbase[lane]]=(float)(w[lane]*ibv-m1);}} }
    else { for(long b=0;b<mbtot;b++){long r=b;int p=0;for(int j=0;j<D;j++){p+=r%mb[j];r/=mb[j];} const int32_t*w=BA+b*64;float*dst=Bf+goff[b];for(int c=0;c<nn;c++){int lane=c|rl[k];dst[gbase[lane]]=(p&1)?(float)(2*(w[lane]-m1)):0.f;}} }
'''+s[j:]
s=s.replace("o[c++]=(double)Habs[k]+m1+shiftv[k];","o[c++]=(double)Eoff[k]+m1+128;")
s=s.replace("half(t,0); if(T>1)pthread_barrier_wait(&bar); half(t,1); if(T>1)pthread_barrier_wait(&bar); if(t->id==0)ref_update(); }","for(int c=0;c<2;c++){ half(t,c); if(T>1)pthread_barrier_wait(&bar); if(t->id==0)step_end(); if(T>1)pthread_barrier_wait(&bar);} }")
s=s.replace("BA=aligned_alloc(64,(size_t)mbtot*512*4); zstart=aligned_alloc(64,sizeof(U8)*l[D-1]);","BA=aligned_alloc(64,(size_t)mbtot*64*4);").replace("rl[k]=k*(512/R);","rl[k]=k*(64/R);").replace("gbase=malloc(512*sizeof(long))","gbase=malloc(64*sizeof(long))").replace("for(int a=0;a<512;a++){long g=0;","for(int a=0;a<64;a++){long g=0;")
s=s.replace("int node_=-1; ","int node_=-1,noise=1; ").replace('else if(!strcmp(a,"-check"))','else if(!strcmp(a,"-noise"))noise=atoi(v),i++; else if(!strcmp(a,"-check"))')
s=s.replace("  nrow=1;for(int j=0;j<D;j++){if(L%s[j])",'''  {int8_t a[64],b[64];int m1_=0,m2_=0; for(int i=0;i<16;i++){int x=0,y=0; switch(noise){case 0:x=i;break;case 1:x=i;y=(i&1)*16;break;case 2:x=i;y=(i&3)*16;break;case 3:x=i;y=i;break;case 4:x=i&7;y=0;break;case 5:x=(i>0);y=0;break;case 6:{static const int e1[16]={0,0,0,0,0,0,0,0,1,1,1,1,2,2,3,4};x=e1[i];y=0;break;} default:die("noise");} if(x>m1_)m1_=x;if(y>m2_)m2_=y; for(int k=0;k<4;k++){a[16*k+i]=x;b[16*k+i]=y;}} nT1=_mm512_loadu_si512(a);nT2=_mm512_loadu_si512(b);nmaxe=m1_+m2_;}
  nrow=1;for(int j=0;j<D;j++){if(L%s[j])''')
s=s.replace('"rsos D=%d MM=%d L=%d','"dp D=%d noise=%d L=%d').replace("%d cols=t,h,w2,w3,w4\",D,MM,L","%d cols=t,h,w2,w3,w4\",D,noise,L").replace('"D=%d m=%d L=%d R=%d','"DP D=%d noise=%d L=%d R=%d').replace("closure_errors=%ld\\n\",D,MM,L","range=[%d,%d]\\n\",D,noise,L").replace("tm/done,closure_errors);","tm/done,gmin,gmax);")
open('./src/dp.c','w').write(s)
