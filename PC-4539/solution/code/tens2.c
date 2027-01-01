// Real-time guided cloning of the tensorial model with the regularised guide U=(X+x0)^{-a} (tensorial counterpart of guide2.c:gtime2; includes tens.c).
#include "tens.c"
// tg: block boundaries (nb+1 entries) or NULL for uniform blocks, as in guide2.c:gtime3
int t_gtime3(int L,const float*G,double T,double s,double tobs,int nb,const double*tg,int M,const double*av,const double*x0v,int nc,double pl,double cw,float*W,uint64_t seed,double*lnZ,int64_t*K,double*lwf,double*Xf){
  int N=L*L,S=SS(N),SW=5*S,S2=2*N+64; rng_t g; rseed(&g,seed); long nev=0;
  float*r=aligned_alloc(64,4*(size_t)M*S2); double*X=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  float*cb=aligned_alloc(64,4*(size_t)nc*SW),*cr=aligned_alloc(64,4*(size_t)nc*S2); double*cx=malloc(8*nc),*cg=malloc(8*nc); double gxx=G[0],gxy=G[2*L*L],gyy=G[4*L*L];
  for(int m=0;m<M;m++){ t_refresh(L,W+(size_t)m*SW); X[m]=evalX(1,N,W+(size_t)m*SW+4*S,r+(size_t)m*S2,T); K[m]=0; lw[m]=-av[0]*log(X[m]+x0v[0]); }
  double cum=0,Su,SQ,mx;
  for(int b=0;b<nb;b++){ double a=av[b],x0=x0v[b],dt= tg? tg[b+1]-tg[b] : tobs/nb;
    for(int m=0;m<M;m++){ if(lw[m]<-1e299) continue; float*w=W+(size_t)m*SW; double t=0;
      while(1){ double Xm=X[m]; t+=rexp_(&g)/(Xm/T); if(t>=dt) break; double w0=cw*Xm/(1.5*N),tot=0;
        for(int c=0;c<nc;c++){ int i=pickx(N,r+(size_t)m*S2,Xm,T,&g); float so=w[4*S+i]; double nx=w[2*S+i],ny=w[3*S+i],ao=fabsf(so),sg=so>0?1:-1,G0=nx*nx*gxx+2*nx*ny*gxy+ny*ny*gyy;
          double z0=1-ao-ao/G0,z; if(ru(&g)<pl) z=z0+w0*tan(M_PI*(ru(&g)-0.5)); else z=rexp_(&g); double dz=z-z0,q=pl*w0/(M_PI*(w0*w0+dz*dz))+(1-pl)*(z>0?exp(-z):0),pd=z>0?exp(-z):0;
          cg[c]=0; if(pd<=0) continue; double d=(z+ao-1)*sg; float*u=cb+(size_t)c*SW; memcpy(u,w,4*SW); tkick(L,G,u,i,(float)(d*nx),(float)(d*ny));
          double sx=u[i],sy=u[S+i],as=sqrt(sx*sx+sy*sy)+1e-30,wt=w0/as,rho=exp(-2*(wt<20?wt:20)),ph0=atan2(sy,sx),th;
          if(ru(&g)<pl){ double x=2*atan((1-rho)/(1+rho)*tan(M_PI*(ru(&g)-0.5))); th=ph0+0.5*x+(ru(&g)<0.5?0:M_PI);} else th=2*M_PI*ru(&g);
          double qt=pl*(1-rho*rho)/(1+rho*rho-2*rho*cos(2*(th-ph0)))+(1-pl); tset(S,u,i,th);
          double x=evalX(1,N,u+4*S,cr+(size_t)c*S2,T); if(!(x>0)) continue; cx[c]=x; cg[c]=pd/q/qt*exp(-a*log((x+x0)/(Xm+x0))); tot+=cg[c]; }
        if(tot<=0){ lw[m]=-1e300; break; }
        double v=ru(&g)*tot; int c=0; while(c<nc-1&&v>=cg[c]){v-=cg[c];c++;} while(cg[c]<=0)c--; memcpy(w,cb+(size_t)c*SW,4*SW); memcpy(r+(size_t)m*S2,cr+(size_t)c*S2,4*S2); X[m]=cx[c]; K[m]++;
        lw[m]+=-s+log((N+Xm/T)/(Xm/T)*(tot/nc)); if((++nev)%512==0){ double xo=X[m]; t_refresh(L,w); X[m]=evalX(1,N,w+4*S,r+(size_t)m*S2,T); lw[m]-=a*log((X[m]+x0)/(xo+x0)); } }
      if(lw[m]>-1e299) lw[m]-=av[b+1]*log(X[m]+x0v[b+1])-a*log(X[m]+x0); }
    mx=-1e300,Su=0,SQ=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return 1;
    for(int m=0;m<M;m++){ p[m]=lw[m]>-1e299?exp(lw[m]-mx):0; Su+=p[m]; SQ+=p[m]*p[m]; }
    if(Su*Su/SQ<0.6*M&&b<nb-1){ cum+=mx+log(Su/M); double u=ru(&g),c=0; int q=0; for(int m=0;m<M;m++){ c+=p[m]*M/Su; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n; } {int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;}}
      int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(W+(size_t)m*SW,W+(size_t)src*SW,4*SW); memcpy(r+(size_t)m*S2,r+(size_t)src*S2,4*S2); X[m]=X[src]; K[m]=K[src]; cnt[src]--; }
      for(int m=0;m<M;m++) lw[m]=0; } }
  double lm=mx+log(Su/M); *lnZ=cum+lm; for(int m=0;m<M;m++){ Xf[m]=X[m]; lwf[m]=lw[m]>-1e299?lw[m]-lm:-1e300; }
  free(r);free(X);free(lw);free(p);free(cnt);free(cb);free(cr);free(cx);free(cg); return 0; }
int t_gtime2(int L,const float*G,double T,double s,double tobs,int nb,int M,const double*av,const double*x0v,int nc,double pl,double cw,float*W,uint64_t seed,double*lnZ,int64_t*K,double*lwf,double*Xf){
  return t_gtime3(L,G,T,s,tobs,nb,NULL,M,av,x0v,nc,pl,cw,W,seed,lnZ,K,lwf,Xf); }
