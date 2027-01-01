# one-off: add a two-dimensional skewed tile pass (options -tw W -th H) to rsos.c
s=open('./src/rsos.c').read()
new='''
// ---------- run of rows along x_2 with precomputed neighbour pointers, and skewed 2D tiles in (x_{D-1},x_D) ----------
static int TW=0,THK=1;
INL void do_run(TH*t,RNG*r,int c,long row0,const int*x,int xa,int xb,int o0){
  const long w=(long)n1*NP; const long q0=row0+xa,m=(long)(xb-xa)*w; V*own=A[c]+q0*w; const V*opp=A[1-c]+q0*w; const V*nb[NB]; V*tp=t->tmp+2*w;
  for(int j=2;j<D;j++){
    if(x[j]+1<l[j]) nb[2*(j-1)]=A[1-c]+(q0+str[j])*w; else {const V*sr=A[1-c]+(q0-(l[j]-1)*str[j])*w; if(ptype[j]==0)nb[2*(j-1)]=sr; else{for(long i=0;i<m;i++)tp[i]=lperm(sr[i],j,1);nb[2*(j-1)]=tp;tp+=m;}}
    if(x[j]>0) nb[2*(j-1)+1]=A[1-c]+(q0-str[j])*w; else {const V*sr=A[1-c]+(q0+(l[j]-1)*str[j])*w; if(ptype[j]==0)nb[2*(j-1)+1]=sr; else{for(long i=0;i<m;i++)tp[i]=lperm(sr[i],j,-1);nb[2*(j-1)+1]=tp;tp+=m;}}
  }
#if NP==1
  V flip=_mm512_set1_epi64(c==0?-1:0);
#endif
  for(int y=xa;y<xb;y++){
#ifdef HASHRNG
    hk_row=row0+y;
#endif
    if(y+1<l[1])nb[0]=opp+w; else {const V*sr=opp-(l[1]-1)*w; if(ptype[1]==0)nb[0]=sr; else{V*b=t->tmp;for(long i=0;i<w;i++)b[i]=lperm(sr[i],1,1);nb[0]=b;}}
    if(y>0)nb[1]=opp-w; else {const V*sr=opp+(l[1]-1)*w; if(ptype[1]==0)nb[1]=sr; else{V*b=t->tmp+w;for(long i=0;i<w;i++)b[i]=lperm(sr[i],1,-1);nb[1]=b;}}
    if(((o0+y)&1)==0){ vsite(own,opp,nb,0,XW(n1-1,-1),RA); for(long i=1;i<n1;i++)vsite(own,opp,nb,i,XV(i-1),RA);}
    else { for(long i=0;i<n1-1;i++)vsite(own,opp,nb,i,XV(i+1),RA); vsite(own,opp,nb,n1-1,XW(0,1),RA);}
    own+=w;opp+=w; for(int j=2;j<NB;j++)nb[j]+=w;
  }
}
static void ref_update(void);
static void rect(TH*t,int c,int y0,int y1,int z0,int z1){ // all sites of sublattice c with y0<=x_{D-1}<=y1, z0<=x_D<=z1 (periodic, inclusive); rows shared evenly by the threads
  if(y1<y0||z1<z0)return; const int ny=y1-y0+1,nz=z1-z0+1; long nin=1; for(int j=2;j<D-2;j++)nin*=l[j];
  const long n=nin*ny*nz*l[1]; long k=n*t->id/T; const long e=n*(t->id+1)/T; if(k>=e)return; RNG r=t->r; int x[D]; x[0]=x[1]=0;
  long run=k/l[1]; int xa=(int)(k%l[1]); long in=run%nin,cell=run/nin; int iy=(int)(cell%ny),iz=(int)(cell/ny); {long q_=in;for(int j=2;j<D-2;j++){x[j]=(int)(q_%l[j]);q_/=l[j];}}
  for(;;){
    int y=(y0+iy)%l[D-2],z=(z0+iz)%l[D-1]; if(y<0)y+=l[D-2]; if(z<0)z+=l[D-1]; x[D-2]=y;x[D-1]=z; const long base=y*str[D-2]+z*str[D-1];
    for(;;){ long row=base;int par=y+z; for(int j=2;j<D-2;j++){row+=x[j]*str[j];par+=x[j];}
      int xb=l[1]; if(xb-xa>e-k)xb=xa+(int)(e-k); do_run(t,&r,c,row,x,xa,xb,(c+par)&1); if(row==0&&c==0&&xa==0)ref_update();
      k+=xb-xa; xa=0; if(k>=e){t->r=r;return;}
      int j=2;for(;j<D-2;j++){if(++x[j]<l[j])break;x[j]=0;} if(j==D-2)break; }
    if(++iy==ny){iy=0;iz++;}
  }
}
'''
a='// one half sweep of sublattice c for the part of the lattice owned by thread t.'; assert a in s; s=s.replace(a,new+a,1)
s=s.replace('static uint64_t pv[NP][8]; static long long Habs[512]; static int *rl;','static uint64_t pv[NP][8]; static long long Habs[512]; static int *rl;',1)
p2='''static int nreg(int Z,int W){int k=Z/W; if(k<1)k=1; return k+1;}
static void reg(int k,int nt,int u,int Z,int W,int*lo,int*hi){ // k<nt: skewed tile of the shrinking main part, k==nt: the growing seam
  if(k==nt){*lo=Z-u;*hi=Z-1+u;return;} int a=k*W-u,b=(k==nt-1)?Z-1-u:(k+1)*W-1-u; if(a<u)a=u; if(b>Z-1-u)b=Z-1-u; *lo=a;*hi=b; }
static void pass2(TH*t,int tb,long h0){ int Y=l[D-2],Z=l[D-1],ry=nreg(Y,TW),rz=nreg(Z,THK);
  for(int ky=0;ky<ry;ky++)for(int kz=0;kz<rz;kz++)for(int u=0;u<tb;u++){int a,b,c,d;reg(ky,ry-1,u,Y,TW,&a,&b);reg(kz,rz-1,u,Z,THK,&c,&d); if(b<a||d<c)continue; SETSTEP(h0+u); rect(t,u&1,a,b,c,d); sbar();}
}
'''
a='static void sweeps(TH*t,long n){'; assert a in s; s=s.replace(a,p2+a,1)
a='{pass(t,TB,h);h+=TB;}'; assert a in s; s=s.replace(a,'{if(TW)pass2(t,TB,h);else pass(t,TB,h);h+=TB;}',1)
a='else if(!strcmp(a,"-check"))'; assert a in s; s=s.replace(a,'else if(!strcmp(a,"-tw"))TW=atoi(v),i++; else if(!strcmp(a,"-th"))THK=atoi(v),i++; '+a,1)
a='if(s[D-1]!=1)die("tb needs s_D=1");'; assert a in s; s=s.replace(a,'if(s[D-1]!=1&&!TW)die("tb needs s_D=1"); if(TW&&2*TB>l[D-2])die("tb too large for x_{D-1}");',1)
a='th[k].tmp=aligned_alloc(64,(size_t)(NB+2)*n1*NP*64+64);'; assert a in s; s=s.replace(a,'th[k].tmp=aligned_alloc(64,(size_t)(NB+4)*n1*NP*64*l[1]+64);',1)
a='if(T>l[jp])die("too many threads");'; assert a in s; s=s.replace(a,'if(T>l[jp]&&!TW)die("too many threads");',1)
open('./src/rsos.c','w').write(s)
