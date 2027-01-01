# one-off: dpq.c gets a noise-smoothing option (argument 12): SM=1 sums the noise over the 2^D corners of a unit cell, SM=2 applies that twice
s=open('./src/dpq.c').read()
a='static void pass(const int16_t*restrict a'; assert a in s
s=s.replace(a,'''static int SM=0; static int16_t*H1,*H2;
static void smooth(void){ // H1 <- prod_j (1+T_j) H1
  for(long o=0;o<N;o+=L){int16_t*r=H1+o,f=r[0];for(int i=0;i<L-1;i++)r[i]=(int16_t)(r[i]+r[i+1]);r[L-1]=(int16_t)(r[L-1]+f);}
  long st=L;for(int j=1;j<D;j++){long blk=st*L;for(long o=0;o<N;o+=blk){memcpy(H2,H1+o,st*2);for(int x=0;x<L;x++){int16_t*restrict r=H1+o+x*st;const int16_t*restrict p=(x<L-1)?r+st:H2;for(long i=0;i<st;i++)r[i]=(int16_t)(r[i]+p[i]);}}st*=L;} }
'''+a,1)
s=s.replace('minplus(E,F,kap); noise_add(F,E);','minplus(E,F,kap); if(!SM)noise_add(F,E); else {memset(H1,0,N*2);noise_add(H1,H1);for(int q=0;q<SM;q++)smooth();for(long i=0;i<N;i++)E[i]=(int16_t)(F[i]+H1[i]);}',1)
s=s.replace('n2max=c>11?atoi(v[11]):8;','n2max=c>11?atoi(v[11]):8;SM=c>12?atoi(v[12]):0;',1).replace('memset(F,0,N*2);orb();','memset(F,0,N*2);H1=aligned_alloc(64,N*2+64);H2=aligned_alloc(64,N*2+64);orb();',1).replace('MM=q%d_%d_%d L','MM=q%d_%d_%d_%d L',1).replace('D,kap,NT,NN,L,L','D,kap,NT,NN,SM,L,L',1)
open('./src/dpq.c','w').write(s)
t=open('./src/scanq.py').read()
t=t.replace("for k,t,n in S:\n    for L in Ls:\n        fn=f'{W}data/scan{D}/q{k}_{t}_{n}_L{L}.bin'","for k,t,n,sm in S:\n    for L in Ls:\n        fn=f'{W}data/scan{D}/q{k}_{t}_{n}_{sm}_L{L}.bin'").replace("{fn} 2 8',fn","{fn} 2 8 {sm}',fn").replace("for k,t,n in S:\n    R={}","for k,t,n,sm in S:\n    R={}").replace("q{k}_{t}_{n}_L{L}.bin')","q{k}_{t}_{n}_{sm}_L{L}.bin')").replace("noise={t} N={n:3d} '","noise={t} N={n:3d} sm={sm} '")
open('./src/scanq.py','w').write(t)
