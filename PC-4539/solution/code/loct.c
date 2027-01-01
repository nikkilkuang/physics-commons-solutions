// Tensorial model: localised (scale-invariant) limit of the event chain, as loc.c for the scalar model.
// Cost X=1.5 sum|p|, flat density e^{-1} of the release D, new angle uniform; every state is rescaled to X=N after each event.  Guided cloning with X^{-a}; growth factor Lambda(a).
// One-body part of the guide (shape factor, does not change Lambda): exp(-b*0.98*sum|s_i|/(X/N)), |s_i| = modulus of the local stress; 0.98|s_i| = 1.5|s_i| averaged over the director with the two nodes of tens3.c.  b is set by l_setb (default 0).
// Ancestry averages per block of o0=|p_j|/m, o1=D*sgn(p_j)/m (yielding site, before the event), o2=(sum p^2/sum|p|)/m, o3=ln(X'/X); m=mean|p| before the event.
#include "tens.c"
// Factor Phi^{-af} (elastic energy, see tens3.c; start values for the M walkers in phi): homogeneous, so a guide X^{-a}Phi^{-af} gives Lambda(a+2af).  Set by l_setphi (default af=0).
static double LB=0,LAF=0,*LPHI=NULL; void l_setb(double b){ LB=b; } void l_setphi(double af,double*phi){ LAF=phi?af:0; LPHI=phi; }
static inline double modsum(int N,int S,const float*w){ double a=0; for(int j=0;j<N;j++) a+=sqrtf(w[j]*w[j]+w[S+j]*w[S+j]); return a; }
int tloc(int L,const float*G,int M,long nst,int nb,double a,int nc,double pl,double cw,float*W,uint64_t seed,double*lnG,double*obs,long*nres){
  int N=L*L,S=SS(N),SW=5*S,no=4; rng_t g; rseed(&g,seed); double*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  float*cb=aligned_alloc(64,4*(size_t)nc*SW); double*cx=malloc(8*nc),*cg=malloc(8*nc),*ca=malloc(8*nc),*cd=malloc(8*nc); double gxx=G[0],gxy=G[2*L*L],gyy=G[4*L*L];
  memset(obs,0,8*(size_t)M*nb*no); for(int b=0;b<nb;b++)lnG[b]=0; *nres=0; long per=nst/nb; double m0=2.0/3.0,w0=cw*m0;
  for(int m=0;m<M;m++){ float*w=W+(size_t)m*SW; t_refresh(L,w); double x=evalX(2,N,w+4*S,NULL,1.0); float c=(float)(N/x); for(int j=0;j<N;j++){w[j]*=c;w[S+j]*=c;w[4*S+j]*=c;} if(LAF!=0) LPHI[m]*=(double)c*c; }
  for(long st=0;st<per*nb;st++){ int b=(int)(st/per);
    for(int m=0;m<M;m++){ float*w=W+(size_t)m*SW; double tot=0,H0= LB!=0? modsum(N,S,w) : 0;
      for(int c=0;c<nc;c++){ int i=(int)(ru(&g)*N); float so=w[4*S+i]; double nx=w[2*S+i],ny=w[3*S+i],ao=fabsf(so),sg=so>0?1:-1,G0=nx*nx*gxx+2*nx*ny*gxy+ny*ny*gyy;
        double d0=-ao/G0,wi=ru(&g)<pl?w0:6*w0,d=d0+wi*tan(M_PI*(ru(&g)-0.5)),dz=d-d0,q=pl*w0/(M_PI*(w0*w0+dz*dz))+(1-pl)*6*w0/(M_PI*(36*w0*w0+dz*dz));   // d = D*sgn(p_i); d0: n.s=0 afterwards
        float*t=cb+(size_t)c*SW; memcpy(t,w,4*SW); tkick(L,G,t,i,(float)(d*sg*nx),(float)(d*sg*ny));
        double sx=t[i],sy=t[S+i],as=sqrt(sx*sx+sy*sy)+1e-30,wt=w0/as,rho=exp(-2*(wt<20?wt:20)),ph0=atan2(sy,sx),th;
        if(ru(&g)<pl){ double x=2*atan((1-rho)/(1+rho)*tan(M_PI*(ru(&g)-0.5))); th=ph0+0.5*x+(ru(&g)<0.5?0:M_PI);} else th=2*M_PI*ru(&g);
        double qt=pl*(1-rho*rho)/(1+rho*rho-2*rho*cos(2*(th-ph0)))+(1-pl); tset(S,t,i,th);
        double x=evalX(2,N,t+4*S,NULL,1.0); cg[c]=0; if(!(x>0)) continue; double f1=1; if(LAF!=0){ f1=1+d*(d-2*ao)/LPHI[m]; if(!(f1>0)) continue; } cx[c]=x; ca[c]=ao; cd[c]=d; cg[c]=exp(-1.0)/q/qt*(N/x)*exp(-a*log(x/N)-(LAF!=0?LAF*log(f1):0)); if(LB!=0) cg[c]*=exp(-LB*0.98*(modsum(N,S,t)*N/x-H0)); tot+=cg[c]; }
      double u=ru(&g)*tot; int c=0; while(c<nc-1&&u>=cg[c]){u-=cg[c];c++;} while(cg[c]<=0)c--; double s2=0; for(int j=0;j<N;j++)s2+=(double)w[4*S+j]*w[4*S+j];
      double*o=obs+((size_t)m*nb+b)*no; o[0]+=ca[c]/m0; o[1]+=cd[c]/m0; o[2]+=s2/(N*m0)/m0; o[3]+=log(cx[c]/N);
      float f=(float)(N/cx[c]); if(LAF!=0) LPHI[m]=(LPHI[m]+cd[c]*(cd[c]-2*ca[c]))*(N/cx[c])*(N/cx[c]); memcpy(w,cb+(size_t)c*SW,4*SW); for(int j=0;j<N;j++){w[j]*=f;w[S+j]*=f;w[4*S+j]*=f;} if((st+m)%512==0)t_refresh(L,w); lw[m]+=log(tot/nc); }
    double mx=-1e300,Su=0,SQ=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m];
    for(int m=0;m<M;m++){p[m]=exp(lw[m]-mx);Su+=p[m];SQ+=p[m]*p[m];}
    if(Su*Su/SQ<0.6*M||(st+1)%per==0){ lnG[b]+=mx+log(Su/M); (*nres)++;
      double u=ru(&g),c=0; int q=0; for(int m=0;m<M;m++){c+=p[m]*M/Su; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n;} {int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;}}
      int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(W+(size_t)m*SW,W+(size_t)src*SW,4*SW); memcpy(obs+(size_t)m*nb*no,obs+(size_t)src*nb*no,8*(size_t)nb*no); if(LAF!=0) LPHI[m]=LPHI[src]; cnt[src]--; }
      for(int m=0;m<M;m++)lw[m]=0; } }
  free(lw);free(p);free(cnt);free(cb);free(cx);free(cg);free(ca);free(cd); return 0; }
