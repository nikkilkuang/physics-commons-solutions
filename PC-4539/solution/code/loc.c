// Localised (scale-invariant) limit of the event chain: cost X=1.5 sum|sigma|, flat kick density e^{-1}, every state rescaled to X=N after each event.
// Guided cloning with X^{-a}; growth factor Lambda(a).  Ancestry averages per block of  o0=|sigma_j|/m, o1=delta*sgn(sigma_j)/m (yielding site, before the event), o2=(sum sigma^2/sum|sigma|)/m, o3=ln(X'/X); m=mean|sigma| before the event.
#include "epm.c"
int gloc(int L,int npsi,const float*G2,int M,long nst,int nb,double a,int nc,double pl,double cw,float*sig,uint64_t seed,double*lnG,double*obs,long*nres){
  int N=L*L; int S1=((N+15)/16)*16; rng_t g; rseed(&g,seed); int no=4; double*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  float*cb=aligned_alloc(64,4*(size_t)nc*S1); double*cx=malloc(8*nc),*cg=malloc(8*nc),*ca=malloc(8*nc),*cd=malloc(8*nc);
  memset(obs,0,8*(size_t)M*nb*no); for(int b=0;b<nb;b++)lnG[b]=0; *nres=0; long per=nst/nb; double m0=2.0/3.0, w0=cw*m0;
  for(int m=0;m<M;m++){ float*s=sig+(size_t)m*N; double x=evalX(2,N,s,NULL,1.0); float c=(float)(N/x); for(int j=0;j<N;j++)s[j]*=c; }
  for(long st=0;st<per*nb;st++){ int b=(int)(st/per);
    for(int m=0;m<M;m++){ float*s=sig+(size_t)m*N; double tot=0;
      for(int c=0;c<nc;c++){ int i=(int)(ru(&g)*N); int ip=(int)(ru(&g)*npsi); float so=s[i]; double ao=fabsf(so), sg=so>0?1:-1, G0=G2[(size_t)ip*2*L*L];
        double d0=-ao/G0, d; double wi=ru(&g)<pl?w0:6*w0; d=d0+wi*tan(M_PI*(ru(&g)-0.5)); double dz=d-d0;                       // d = delta*sgn(sigma_i); d0: zero stress afterwards
        double q=pl*w0/(M_PI*(w0*w0+dz*dz))+(1-pl)*6*w0/(M_PI*(36*w0*w0+dz*dz)); float dd=(float)(d*sg); float*t=cb+(size_t)c*S1; memcpy(t,s,4*N); kick(L,G2,t,i,ip,dd); t[i]=so+(float)G0*dd;
        double x=evalX(2,N,t,NULL,1.0); cg[c]=0; if(!(x>0)) continue; cx[c]=x; ca[c]=ao; cd[c]=d; cg[c]=exp(-1.0)/q*(N/x)*exp(-a*log(x/N)); tot+=cg[c]; }
      double u=ru(&g)*tot; int c=0; while(c<nc-1&&u>=cg[c]){u-=cg[c];c++;} while(cg[c]<=0)c--; double s2=0; for(int j=0;j<N;j++)s2+=(double)s[j]*s[j];
      double*o=obs+((size_t)m*nb+b)*no; o[0]+=ca[c]/m0; o[1]+=cd[c]/m0; o[2]+=s2/(N*m0)/m0; o[3]+=log(cx[c]/N);
      float f=(float)(N/cx[c]); float*t=cb+(size_t)c*S1; for(int j=0;j<N;j++)s[j]=t[j]*f; lw[m]+=log(tot/nc); }
    double mx=-1e300,S=0,SS=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m];
    for(int m=0;m<M;m++){p[m]=exp(lw[m]-mx);S+=p[m];SS+=p[m]*p[m];}
    if(S*S/SS<0.6*M || (st+1)%per==0){ lnG[b]+=mx+log(S/M); (*nres)++;
      double u=ru(&g),c=0; int q=0; for(int m=0;m<M;m++){c+=p[m]*M/S; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n;} {int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;}}
      int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(sig+(size_t)m*N,sig+(size_t)src*N,4*N); memcpy(obs+(size_t)m*nb*no,obs+(size_t)src*nb*no,8*(size_t)nb*no); cnt[src]--; }
      for(int m=0;m<M;m++)lw[m]=0; }
  }
  free(lw);free(p);free(cnt);free(cb);free(cx);free(cg);free(ca);free(cd); return 0;
}
