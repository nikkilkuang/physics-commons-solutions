// Tensorial elastoplastic model (arXiv:2305.00219, App. A.2).  Walker layout: sx|sy|nx|ny|p (each S=ceil16(N) floats), n=(-sin th,cos th), p=n.s, x=1-|p|.
// Event at i: D=(z-x)sgn(p) n, z~Exp(1); s_j += G_{ji} D for all j (G_00<0 on site); then th_i is redrawn uniformly.
#include "epm.c"
#define SS(N) ((((N)+15)/16)*16)
static inline void tkick(int L,const float*restrict G,float*restrict w,int i,float dx,float dy){ // G: xx,xy,yy tables, each L x 2L
  int N=L*L,S=SS(N),ix=i/L,iy=i%L; float*restrict sx=w,*restrict sy=w+S,*restrict nx=w+2*S,*restrict ny=w+3*S,*restrict p=w+4*S;
  for(int jx=0;jx<L;jx++){ int row=jx-ix; if(row<0)row+=L; const float*restrict a=G+(size_t)row*2*L+L-iy,*restrict b=a+2*L*L,*restrict c=b+2*L*L; int o=jx*L;
    #pragma clang loop vectorize(enable) interleave(enable)
    for(int jy=0;jy<L;jy++){ float u=a[jy]*dx+b[jy]*dy, v=b[jy]*dx+c[jy]*dy; sx[o+jy]+=u; sy[o+jy]+=v; p[o+jy]+=nx[o+jy]*u+ny[o+jy]*v; } }
}
static inline void tset(int S,float*w,int i,double th){ w[2*S+i]=(float)-sin(th); w[3*S+i]=(float)cos(th); w[4*S+i]=w[2*S+i]*w[i]+w[3*S+i]*w[S+i]; }
void t_refresh(int L,float*w){ int N=L*L,S=SS(N); for(int i=0;i<N;i++) w[4*S+i]=w[2*S+i]*w[i]+w[3*S+i]*w[S+i]; }
static inline void tevent(int L,const float*G,float*w,int i,rng_t*g){ int S=SS(L*L); float p=w[4*S+i],sg=p>0?1:-1; float d=((float)rexp_(g)+fabsf(p)-1.0f)*sg; tkick(L,G,w,i,d*w[2*S+i],d*w[3*S+i]); tset(S,w,i,2*M_PI*ru(g)); }
long t_pers(int L,const float*G,double T,float*w,uint64_t seed,int nt,const double*tg,double*pers){
  int N=L*L,S=SS(N); rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,4*(2*N+64)); char*q=malloc(N); memset(q,1,N); int np=N; double t=0,b=1.0/T; long nev=0; int k=0; double R=rates(N,w+4*S,r,b);
  while(k<nt){ double dt=rexp_(&g)/R; while(k<nt&&t+dt>tg[k]){pers[k]=(double)np/N;k++;} t+=dt; if(k>=nt)break; int i=pick(N,r,R,&g); if(q[i]){q[i]=0;np--;} tevent(L,G,w,i,&g); nev++; if(nev%4096==0)t_refresh(L,w); R=rates(N,w+4*S,r,b);} free(r);free(q);return nev; }
double t_ev(int L,const float*G,double T,float*w,uint64_t seed,long nev){
  int N=L*L,S=SS(N); rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,4*(2*N+64)); double t=0,b=1.0/T,R=rates(N,w+4*S,r,b);
  for(long n=0;n<nev;n++){ t+=rexp_(&g)/R; int i=pick(N,r,R,&g); tevent(L,G,w,i,&g); if(n%4096==0)t_refresh(L,w); R=rates(N,w+4*S,r,b);} free(r); return t; }
void t_K(int L,const float*G,double T,float*w,uint64_t seed,double tw,long nw,int32_t*K){
  int N=L*L,S=SS(N); rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,4*(2*N+64)); double b=1.0/T,R=rates(N,w+4*S,r,b),t=0,te=tw; long m=0,nev=0; int32_t c=0;
  while(m<nw){ double dt=rexp_(&g)/R; while(m<nw&&t+dt>te){K[m++]=c;c=0;te+=tw;} t+=dt; if(m>=nw)break; int i=pick(N,r,R,&g); tevent(L,G,w,i,&g); c++; if(++nev%4096==0)t_refresh(L,w); R=rates(N,w+4*S,r,b);} free(r); }
// guided event-chain cloning, as epm.c:gchain; mode 0: T=infinity, 1: finite T. Candidate = (site, z, new angle)
int t_gchain(int L,const float*G,int mode,double T,double Ep,int M,long nst,int nb,double a,int nc,double pl,double cw,double lo,double hi,float*W,uint64_t seed,double*lnG,double*obs,double*xfinal,long*nres){ // lo<X/N<hi: window (hard walls)
  int N=L*L,S=SS(N),SW=5*S,S2=2*N+64,no=4; rng_t g; rseed(&g,seed);
  float*r= mode==1? aligned_alloc(64,4*(size_t)M*S2):NULL; double*X=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  float*cb=aligned_alloc(64,4*(size_t)nc*SW),*cr=aligned_alloc(64,4*(size_t)nc*S2); double*cx=malloc(8*nc),*cg=malloc(8*nc); double gxx=G[0],gxy=G[2*L*L],gyy=G[4*L*L];
  for(int m=0;m<M;m++){ t_refresh(L,W+(size_t)m*SW); X[m]=evalX(mode,N,W+(size_t)m*SW+4*S,r?r+(size_t)m*S2:NULL,T); }
  memset(obs,0,8*(size_t)M*nb*no); for(int b=0;b<nb;b++)lnG[b]=0; *nres=0; long per=nst/nb;
  for(long st=0;st<per*nb;st++){ int b=(int)(st/per);
    for(int m=0;m<M;m++){ float*w=W+(size_t)m*SW; double Xm=X[m], w0=cw*Xm/(1.5*N), tot=0;
      for(int c=0;c<nc;c++){ int i= mode==1? pickx(N,r+(size_t)m*S2,Xm,T,&g):(int)(ru(&g)*N); float so=w[4*S+i]; double nx=w[2*S+i],ny=w[3*S+i],ao=fabsf(so),sg=so>0?1:-1,G0=nx*nx*gxx+2*nx*ny*gxy+ny*ny*gyy;
        double z0=1-ao-ao/G0,z; if(ru(&g)<pl) z=z0+w0*tan(M_PI*(ru(&g)-0.5)); else z=rexp_(&g); double dz=z-z0,q=pl*w0/(M_PI*(w0*w0+dz*dz))+(1-pl)*(z>0?exp(-z):0),pd=z>0?exp(-z):0;
        cg[c]=0; if(pd<=0) continue; double d=(z+ao-1)*sg; float*t=cb+(size_t)c*SW; memcpy(t,w,4*SW); tkick(L,G,t,i,(float)(d*nx),(float)(d*ny));
        double sx=t[i],sy=t[S+i],as=sqrt(sx*sx+sy*sy)+1e-30,wt=w0/as,rho=exp(-2*(wt<20?wt:20)),ph0=atan2(sx,-sy)+M_PI/2; // n(th).s=-sin th sx+cos th sy=0 at tan th=sy/sx
        ph0=atan2(sy,sx); double th; if(ru(&g)<pl){ double x=2*atan((1-rho)/(1+rho)*tan(M_PI*(ru(&g)-0.5))); th=ph0+0.5*x+(ru(&g)<0.5?0:M_PI);} else th=2*M_PI*ru(&g);
        double qt=pl*(1-rho*rho)/(1+rho*rho-2*rho*cos(2*(th-ph0)))+(1-pl); tset(S,t,i,th);
        double x=evalX(mode,N,t+4*S,cr+(size_t)c*S2,T); if(!(x>0)||x<lo*N||x>hi*N) continue; cx[c]=x; double ww=(mode==1?(N+x/T):N)/(Ep+x); cg[c]=pd/q/qt*ww*exp(-a*log(x/Xm)); tot+=cg[c]; }
      if(tot<=0){lw[m]=-1e300; continue;}
      double u=ru(&g)*tot; int c=0; while(c<nc-1&&u>=cg[c]){u-=cg[c];c++;} while(cg[c]<=0)c--; memcpy(w,cb+(size_t)c*SW,4*SW); if(mode==1)memcpy(r+(size_t)m*S2,cr+(size_t)c*S2,4*S2); X[m]=cx[c]; lw[m]+=log(tot/nc);
      double*o=obs+((size_t)m*nb+b)*no; o[0]+=N/(Ep+X[m]); o[1]+=X[m]/N; if(st%16==0){double a1=0,a2=0; for(int j=0;j<N;j++){a1+=fabsf(w[4*S+j]);a2+=sqrtf(w[j]*w[j]+w[S+j]*w[S+j]);} o[2]+=16*a1/N;o[3]+=16*a2/N;}
      if((st+m)%512==0){ t_refresh(L,w); X[m]=evalX(mode,N,w+4*S,r?r+(size_t)m*S2:NULL,T);} }
    double mx=-1e300,Su=0,SQ=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return 1;
    for(int m=0;m<M;m++){p[m]=lw[m]>-1e299?exp(lw[m]-mx):0;Su+=p[m];SQ+=p[m]*p[m];}
    if(Su*Su/SQ<0.6*M||(st+1)%per==0){ lnG[b]+=mx+log(Su/M); (*nres)++;
      double u=ru(&g),c=0; int q=0; for(int m=0;m<M;m++){c+=p[m]*M/Su; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n;} {int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;}}
      int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(W+(size_t)m*SW,W+(size_t)src*SW,4*SW); memcpy(obs+(size_t)m*nb*no,obs+(size_t)src*nb*no,8*(size_t)nb*no); if(mode==1)memcpy(r+(size_t)m*S2,r+(size_t)src*S2,4*S2); X[m]=X[src]; cnt[src]--; }
      for(int m=0;m<M;m++)lw[m]=0; } }
  for(int m=0;m<M;m++)xfinal[m]=X[m]/N;
  free(r);free(X);free(lw);free(p);free(cnt);free(cb);free(cr);free(cx);free(cg); return 0; }
// tau_alpha: time at which half of the sites have yielded at least once (nor successive origins); stops there. evmax = event budget per origin (then tau=-t)
void t_tau(int L,const float*G,double T,float*w,uint64_t seed,int nor,long evmax,double*tau){
  int N=L*L,S=SS(N); rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,4*(2*N+64)); char*q=malloc(N); double b=1.0/T,R=rates(N,w+4*S,r,b);
  for(int o=0;o<nor;o++){ memset(q,1,N); int np=N; double t=0; long n=0; while(2*np>N&&n<evmax){ t+=rexp_(&g)/R; int i=pick(N,r,R,&g); if(q[i]){q[i]=0;np--;} tevent(L,G,w,i,&g); if(++n%4096==0)t_refresh(L,w); R=rates(N,w+4*S,r,b);} tau[o]=2*np>N?-t:t; }
  free(r);free(q); }
// guided cloning in real time (unit 1/r0), as epm.c:gtime: guide U=X^{-a}, a=av[b] in slice b, av[0]=av[nb]=0; returns cumulative ln E[e^{-sK}]+N r0 t, final K and X
int t_gtime(int L,const float*G,double T,double s,double tobs,int nb,int M,const double*av,int nc,double pl,double cw,float*W,uint64_t seed,double*lnZ,int64_t*K,double*Xf){
  int N=L*L,S=SS(N),SW=5*S,S2=2*N+64; rng_t g; rseed(&g,seed); double dt=tobs/nb; long nev=0;
  float*r=aligned_alloc(64,4*(size_t)M*S2); double*X=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  float*cb=aligned_alloc(64,4*(size_t)nc*SW),*cr=aligned_alloc(64,4*(size_t)nc*S2); double*cx=malloc(8*nc),*cg=malloc(8*nc); double gxx=G[0],gxy=G[2*L*L],gyy=G[4*L*L];
  for(int m=0;m<M;m++){ t_refresh(L,W+(size_t)m*SW); X[m]=evalX(1,N,W+(size_t)m*SW+4*S,r+(size_t)m*S2,T); K[m]=0; lw[m]=-av[0]*log(X[m]); }
  double cum=0;
  for(int b=0;b<nb;b++){ double a=av[b];
    for(int m=0;m<M;m++){ float*w=W+(size_t)m*SW; double t=0;
      while(1){ double Xm=X[m]; t+=rexp_(&g)/(Xm/T); if(t>=dt) break; double w0=cw*Xm/(1.5*N),tot=0;
        for(int c=0;c<nc;c++){ int i=pickx(N,r+(size_t)m*S2,Xm,T,&g); float so=w[4*S+i]; double nx=w[2*S+i],ny=w[3*S+i],ao=fabsf(so),sg=so>0?1:-1,G0=nx*nx*gxx+2*nx*ny*gxy+ny*ny*gyy;
          double z0=1-ao-ao/G0,z; if(ru(&g)<pl) z=z0+w0*tan(M_PI*(ru(&g)-0.5)); else z=rexp_(&g); double dz=z-z0,q=pl*w0/(M_PI*(w0*w0+dz*dz))+(1-pl)*(z>0?exp(-z):0),pd=z>0?exp(-z):0;
          cg[c]=0; if(pd<=0) continue; double d=(z+ao-1)*sg; float*u=cb+(size_t)c*SW; memcpy(u,w,4*SW); tkick(L,G,u,i,(float)(d*nx),(float)(d*ny));
          double sx=u[i],sy=u[S+i],as=sqrt(sx*sx+sy*sy)+1e-30,wt=w0/as,rho=exp(-2*(wt<20?wt:20)),ph0=atan2(sy,sx),th;
          if(ru(&g)<pl){ double x=2*atan((1-rho)/(1+rho)*tan(M_PI*(ru(&g)-0.5))); th=ph0+0.5*x+(ru(&g)<0.5?0:M_PI);} else th=2*M_PI*ru(&g);
          double qt=pl*(1-rho*rho)/(1+rho*rho-2*rho*cos(2*(th-ph0)))+(1-pl); tset(S,u,i,th);
          double x=evalX(1,N,u+4*S,cr+(size_t)c*S2,T); if(!(x>0)) continue; cx[c]=x; cg[c]=pd/q/qt*exp(-a*log(x/Xm)); tot+=cg[c]; }
        if(tot<=0){ lw[m]=-1e300; break; }
        double v=ru(&g)*tot; int c=0; while(c<nc-1&&v>=cg[c]){v-=cg[c];c++;} while(cg[c]<=0)c--; memcpy(w,cb+(size_t)c*SW,4*SW); memcpy(r+(size_t)m*S2,cr+(size_t)c*S2,4*S2); X[m]=cx[c]; K[m]++;
        lw[m]+=-s+log((N+Xm/T)/(Xm/T)*(tot/nc)); if((++nev)%512==0){ t_refresh(L,w); X[m]=evalX(1,N,w+4*S,r+(size_t)m*S2,T);} }
      if(lw[m]>-1e299) lw[m]-=(av[b+1]-a)*log(X[m]); }
    double mx=-1e300,Su=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return 1;
    for(int m=0;m<M;m++){ p[m]=lw[m]>-1e299?exp(lw[m]-mx):0; Su+=p[m]; } cum+=mx+log(Su/M); lnZ[b]=cum;
    double u=ru(&g),c=0; int q=0; for(int m=0;m<M;m++){ c+=p[m]*M/Su; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n; } {int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;}}
    int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(W+(size_t)m*SW,W+(size_t)src*SW,4*SW); memcpy(r+(size_t)m*S2,r+(size_t)src*S2,4*S2); X[m]=X[src]; K[m]=K[src]; cnt[src]--; }
    for(int m=0;m<M;m++) lw[m]=0; }
  for(int m=0;m<M;m++)Xf[m]=X[m];
  free(r);free(X);free(lw);free(p);free(cnt);free(cb);free(cr);free(cx);free(cg); return 0; }
