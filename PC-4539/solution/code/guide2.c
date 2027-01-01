// Guided cloning of the scalar model: event chain (gchain2) and real time (gtime2, gtime3).  Compiled with epm.c included (build.sh guide2).
// Guide  U(sigma) = (X+x0)^{-a} exp(-lam Q),   Q = sum_i q(|sigma_i|/m),   q piecewise linear in t=y/(y+2), y=|sigma|/m, given by 17 numbers (set_q);  lam=0: plain power of X.
//   The one-body part Q is found by adapt_guide.py (function gfeat below): it is chosen such that the local growth factor <w U'/U> depends as little as possible on the configuration.
// Any guide gives the same exact result for M -> infinity; it only changes the size of the finite-population error.
// Proposals of the events: nc>0: nc candidates, site ~ rate, jump from a mixture of Exp(1) and a Cauchy law;  nc<0: |nc| improved candidates (gev3).
#include "epm.c"
#define NT 16      // one-body part of the guide: Q = sum_i q(|sigma_i|/m), m = mean |sigma| + x0/(1.5 N) (invariant under a rescaling of all stresses); q piecewise linear in t=y/(y+2) on NT intervals, coefficients set by set_q (default: zero)
static float QA[NT],QB[NT]; static double QM=0;      // QM>0: fixed scale m=QM instead of the mean |sigma| (used for the active state)
void set_q(const double*q,double m){ QM=m; for(int k=0;k<NT;k++){ QB[k]=(float)((q[k+1]-q[k])*NT); QA[k]=(float)(q[k]-(q[k+1]-q[k])*k); } }      // q[0..NT]: values at t=k/NT
static inline __m512 qone(__m512 y,__m512*sl){ __m512 h=_mm512_set1_ps(2.0f),d=_mm512_div_ps(_mm512_set1_ps(1.0f),_mm512_add_ps(y,h)),t=_mm512_mul_ps(y,d); __m512i k=_mm512_min_epi32(_mm512_cvttps_epi32(_mm512_mul_ps(t,_mm512_set1_ps(NT))),_mm512_set1_epi32(NT-1));
  __m512 B=_mm512_permutexvar_ps(k,_mm512_loadu_ps(QB)); if(sl) *sl=_mm512_mul_ps(_mm512_mul_ps(B,h),_mm512_mul_ps(d,d)); return _mm512_fmadd_ps(B,t,_mm512_permutexvar_ps(k,_mm512_loadu_ps(QA))); }
static inline double mabs(int N,const float*restrict s,double x0){ if(QM>0) return QM; __m512 a=_mm512_setzero_ps(); for(int j=0;j<N;j+=16){ int k=N-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); a=_mm512_add_ps(a,_mm512_abs_ps(_mm512_maskz_loadu_ps(mk,s+j))); } return (_mm512_reduce_add_ps(a)+x0/1.5)/N; }
static inline double Qpot(int N,const float*restrict s,double x0){ double m=mabs(N,s,x0); if(!(m>0)) return 0; __m512 a=_mm512_setzero_ps(),im=_mm512_set1_ps((float)(1/m)); for(int j=0;j<N;j+=16){ int k=N-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); a=_mm512_mask_add_ps(a,mk,a,qone(_mm512_mul_ps(im,_mm512_abs_ps(_mm512_maskz_loadu_ps(mk,s+j))),NULL)); } return _mm512_reduce_add_ps(a); }
static inline double lnU(double X,double a,double x0){ return -a*log(X+x0); }
#define KG 32      // nodes of the z-proposal
#define NU 8       // nodes in u = X/N and in y/(y+4), y=|sigma|/u, of the table of site weights
#define NY 128
typedef struct{ int N,S1,S2,L,npsi,mode,nc,imp; const float*G2; double T,pl,cw; float*cb,*cr; double*cx,*cq,*cg; float*vp,*cp,(*tab)[NY]; double lu0,dlu,p0,sn,sd; } mdl;
// one event with nc candidates; guide (a,x0,lam) fixed; chain weight included if Ep>=0.  returns mean candidate weight, updates s,r,X,Q
static inline double gev0(const mdl*D,float*s,float*r,double*X,double*Q,double a,double x0,double lam,double Ep,rng_t*g){
  int N=D->N; double Xm=*X,Qm=*Q,w0=D->cw*Xm/(1.5*N),tot=0; double*cg=D->cg;
  for(int c=0;c<D->nc;c++){ int i= D->mode==1? pickx(N,r,Xm,D->T,g):(int)(ru(g)*N); int ip=(int)(ru(g)*D->npsi); float so=s[i]; double ao=fabsf(so), sg=so>0?1:-1, G0=D->G2[(size_t)ip*2*N];
    double z0=1-ao-ao/G0,z; if(ru(g)<D->pl) z=z0+w0*tan(M_PI*(ru(g)-0.5)); else z=rexp_(g); double dz=z-z0,pd=z>0?exp(-z):0,qd=D->pl*w0/(M_PI*(w0*w0+dz*dz))+(1-D->pl)*pd;
    cg[c]=0; if(pd<=0) continue; float d=(float)((z+ao-1)*sg); float*t=D->cb+(size_t)c*D->S1; memcpy(t,s,4*N); kick(D->L,D->G2,t,i,ip,d); t[i]=so+(float)G0*d;
    double x=evalX(D->mode,N,t,D->cr+(size_t)c*D->S2,D->T); if(!(x>0)) continue; double q=lam!=0?Qpot(N,t,x0):0; D->cx[c]=x; D->cq[c]=q;
    double w=pd/qd*exp(lnU(x,a,x0)-lnU(Xm,a,x0)-lam*(q-Qm)); if(Ep>=0) w*=(D->mode==1?(N+x/D->T):N)/(Ep+x); cg[c]=w; tot+=w; }
  if(!(tot>0)) return 0; double u=ru(g)*tot; int c=0; while(c<D->nc-1&&u>=cg[c]){u-=cg[c];c++;} while(cg[c]<=0)c--;
  memcpy(s,D->cb+(size_t)c*D->S1,4*N); if(D->mode==1) memcpy(r,D->cr+(size_t)c*D->S2,4*D->S2); *X=D->cx[c]; *Q=D->cq[c]; return tot/D->nc; }
// ---- Improved proposals (nc<0 in the calls: |nc| candidates).  The guide is unchanged, so are all averages; only the noise of the estimated candidate weights is smaller (by 7-19 at L=8).
// Change of cost by an event with kick d (in units of the sign of sigma_j) at site j:  dX(d) = v(|sigma_j|+G0 d)-v(|sigma_j|) + F d/sqrt(1+(d/(2.2u))^2) + p0 u (sqrt((d/u)^2+.16)-.4),  u=X/N,
//   F = sum_{i!=j} G_i v'(sigma_i) (linear response of all other sites), p0 fitted on the fly.  z is drawn from exp(-z)((X+x0+dX)/(X+x0))^{-a} tabulated on KG nodes, the site with probability ~ rate * (integral of this function at F=0).
static inline __m512 vcost(const mdl*D,__m512 s){ __m512 one=_mm512_set1_ps(1.0f),v=_mm512_sub_ps(one,v32(s)); if(D->mode==0) return v; return _mm512_mul_ps(_mm512_set1_ps((float)D->T),_mm512_sub_ps(RREL(_mm512_set1_ps((float)(1.44269504088896/D->T)),s),one)); }
#ifdef P14
#define PE 0.25
#else
#define PE 1.5
#endif
static inline double vsc(const mdl*D,double y){ y=fabs(y); double v=1-pow(fmax(1-y,0),PE);      // cost of one site, scalar version (proposals only)
#ifdef TWOSIDE
  return D->T*(0.5*(exp(v/D->T)+exp((1-pow(1+y,1.5))/D->T))-1);
#endif
  return D->mode==1? D->T*expm1(v/D->T) : v; }
static inline __m512 log2v(__m512 x){ __m512 e=_mm512_getexp_ps(x),m=_mm512_getmant_ps(x,_MM_MANT_NORM_1_2,_MM_MANT_SIGN_zero),t=_mm512_sub_ps(m,_mm512_set1_ps(1.0f));      // |error| < 2e-3, enough for a proposal
  __m512 p=_mm512_set1_ps(-0.0821343f); p=_mm512_fmadd_ps(p,t,_mm512_set1_ps(0.3218832f)); p=_mm512_fmadd_ps(p,t,_mm512_set1_ps(-0.6774097f)); p=_mm512_fmadd_ps(p,t,_mm512_set1_ps(1.4378011f)); return _mm512_add_ps(e,_mm512_mul_ps(p,t)); }
static float TAU[KG]; static int tau_ok=0; static void tau_init(void){ if(tau_ok) return; double A=asinh(600.0); for(int k=0;k<KG;k++) TAU[k]=(float)(0.1*sinh(A*(2.0*k/(KG-1)-1))); tau_ok=1; }
// nodes z[k] (clipped at 0) and masses of the intervals; returns the total mass
static inline double zgrid(const mdl*D,double ao,double G0,double F,double X,double x0,double a,float*restrict z,float*restrict mass){
  double u=X/D->N,us=u>0.25?0.25:u,d0=-ao/G0; float t[KG]; __m512 vu=_mm512_set1_ps((float)(1.0/u)); float v0=_mm512_cvtss_f32(vcost(D,_mm512_set1_ps((float)ao)));      // us: scale of the node spacing
  double lx=1.0/(X+x0);
  for(int k=0;k<KG;k+=16){ __m512 d=_mm512_fmadd_ps(_mm512_set1_ps((float)us),_mm512_loadu_ps(TAU+k),_mm512_set1_ps((float)d0)); __m512 zz=_mm512_add_ps(d,_mm512_set1_ps((float)(1-ao)));
    __m512 xi=_mm512_mul_ps(d,vu),x2=_mm512_mul_ps(xi,xi); __m512 S=_mm512_mul_ps(_mm512_set1_ps((float)(D->p0*u)),_mm512_sub_ps(_mm512_sqrt_ps(_mm512_add_ps(x2,_mm512_set1_ps(0.16f))),_mm512_set1_ps(0.4f)));
    __m512 lin=_mm512_mul_ps(_mm512_mul_ps(_mm512_set1_ps((float)F),d),_mm512_rsqrt14_ps(_mm512_fmadd_ps(x2,_mm512_set1_ps((float)(1/4.84)),_mm512_set1_ps(1.0f))));
    __m512 dx=_mm512_add_ps(_mm512_add_ps(S,lin),_mm512_sub_ps(vcost(D,_mm512_fmadd_ps(_mm512_set1_ps((float)G0),d,_mm512_set1_ps((float)ao))),_mm512_set1_ps(v0)));
    __m512 q=_mm512_max_ps(_mm512_fmadd_ps(dx,_mm512_set1_ps((float)lx),_mm512_set1_ps(1.0f)),_mm512_set1_ps(0.05f)); __m512 zc=_mm512_max_ps(zz,_mm512_setzero_ps());
    __m512 lt=_mm512_fnmadd_ps(_mm512_set1_ps((float)a),log2v(q),_mm512_mul_ps(zc,_mm512_set1_ps(-1.44269504f))); lt=_mm512_min_ps(lt,_mm512_set1_ps(100.0f)); _mm512_storeu_ps(z+k,zc); _mm512_storeu_ps(t+k,exp2v(_mm512_max_ps(lt,_mm512_set1_ps(-120.0f)))); }
  double tot=0; for(int k=0;k<KG-1;k++){ float m=0.5f*(t[k]+t[k+1])*(z[k+1]-z[k]); mass[k]=m; tot+=m; } return tot; }
// table of the site weights for the present range of u; called once per block
static void prep(mdl*D,double a,double x0,int M,const double*X,const double*lw){ if(!D->imp) return; double lo=1e300,hi=0; for(int m=0;m<M;m++){ if(lw&&lw[m]<-1e299) continue; if(X[m]<lo)lo=X[m]; if(X[m]>hi)hi=X[m]; } if(!(hi>0)) return; lo/=D->N; hi/=D->N; if(D->sd>0){ double p=D->sn/D->sd; p=p<0?0:p>20?20:p; D->p0=0.5*D->p0+0.5*p; D->sn=D->sd=0; }
  D->lu0=log(lo); D->dlu=(log(hi)-log(lo))/(NU-1); if(D->dlu<1e-6) D->dlu=1e-6; float z[KG],ms[KG];
  for(int k=0;k<NU;k++){ double u=exp(D->lu0+k*D->dlu); for(int i=0;i<NY;i++){ double q=(i+0.5)/NY,y=4*q/(1-q),ao=y*u; D->tab[k][i]=(float)zgrid(D,ao,-0.9,0.0,u*D->N,x0,a,z,ms); } } }
static inline double gev3(mdl*D,float*s,float*r,double*X,double*Q,double a,double x0,double lam,double Ep,rng_t*g){
  int N=D->N,nc=D->nc,L=D->L; double Xm=*X,Qm=*Q,u=Xm/N,tot=0,ae=a+(Ep>=0?1:0),SR= D->mode==1? N+Xm/D->T : N; float*vp=D->vp,*cp=D->cp; double*cg=D->cg;
  int ku=(int)((log(u)-D->lu0)/D->dlu+0.5); ku=ku<0?0:ku>=NU?NU-1:ku; const float*tb=D->tab[ku]; __m512 one=_mm512_set1_ps(1.0f),iu=_mm512_set1_ps((float)(1/u)),four=_mm512_set1_ps(4.0f),ny=_mm512_set1_ps((float)NY); double mw=0; __m512 am=_mm512_setzero_ps();
  __m512 ll=_mm512_set1_ps((float)(lam*1.44269504)),ms_=_mm512_set1_ps(0.0f),lx=ms_,Bq=_mm512_setzero_ps(); double msc=1; if(lam!=0){ msc=mabs(N,s,x0); ms_=_mm512_set1_ps((float)(1/msc)); lx=_mm512_set1_ps((float)(lam*(Xm+x0)/ae/msc)); }      // one-body part: d ln U = -(ae/X) sum_j [ v'_j + lam (X/ae) (q'(y_j)-B/N)/m ] d|sigma_j|, B = sum_i q'(y_i) y_i
  for(int j=0;j<N;j+=16){ int k=N-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); __m512 v=_mm512_maskz_loadu_ps(mk,s+j),ab=_mm512_abs_ps(v),y=_mm512_mul_ps(ab,iu); __m512 R= D->mode==1? _mm512_add_ps(one,_mm512_maskz_loadu_ps(mk,r+j)) : one;
    __m512i ix=_mm512_min_epi32(_mm512_cvttps_epi32(_mm512_mul_ps(ny,_mm512_div_ps(y,_mm512_add_ps(y,four)))),_mm512_set1_epi32(NY-1)); __m512 w=_mm512_mul_ps(R,_mm512_i32gather_ps(ix,tb,4));
    __m512 qs=_mm512_setzero_ps(); if(lam!=0) { __m512 y1=_mm512_mul_ps(ms_,ab); w=_mm512_mul_ps(w,exp2v(_mm512_mul_ps(ll,qone(y1,&qs)))); Bq=_mm512_mask3_fmadd_ps(y1,qs,Bq,mk); }
    __m512 sq=_mm512_sqrt_ps(_mm512_max_ps(_mm512_sub_ps(one,ab),_mm512_setzero_ps())); __m512 dv=_mm512_mul_ps(_mm512_mul_ps(_mm512_set1_ps(1.5f),sq),R);
#ifdef P14
    dv=_mm512_mul_ps(_mm512_div_ps(_mm512_set1_ps(0.25f),_mm512_mul_ps(_mm512_max_ps(sq,_mm512_set1_ps(.2f)),_mm512_sqrt_ps(_mm512_max_ps(sq,_mm512_set1_ps(.2f))))),R);      // (1/4)(1-|s|)^(-3/4) R, cut off near yield
#endif
#ifdef TWOSIDE
    { __m512 cb=_mm512_set1_ps((float)(1.44269504088896/D->T)),hp=_mm512_sqrt_ps(_mm512_add_ps(one,ab)); dv=_mm512_mul_ps(_mm512_set1_ps(0.75f),_mm512_sub_ps(_mm512_mul_ps(sq,exp2v(_mm512_mul_ps(cb,_mm512_sub_ps(one,v32(v))))),_mm512_mul_ps(hp,exp2v(_mm512_mul_ps(cb,_mm512_sub_ps(one,vfar(v))))))); }
#endif
#ifdef RW
    dv=_mm512_mul_ps(dv,_mm512_div_ps(ab,_mm512_sqrt_ps(_mm512_fmadd_ps(ab,ab,_mm512_set1_ps(RW*RW)))));      // derivative of the rounded |sigma| (approximate: a proposal only)
#endif
    if(lam!=0) dv=_mm512_fmadd_ps(lx,qs,dv); dv=_mm512_castsi512_ps(_mm512_xor_si512(_mm512_castps_si512(dv),_mm512_and_si512(_mm512_castps_si512(v),_mm512_set1_epi32(0x80000000))));
    _mm512_mask_storeu_ps(vp+j,mk,dv); _mm512_mask_storeu_ps(cp+j,mk,w); am=_mm512_mask_add_ps(am,mk,am,w); }
  if(lam!=0&&QM<=0){ __m512 kp=_mm512_mul_ps(lx,_mm512_set1_ps(-_mm512_reduce_add_ps(Bq)/N)); __m512i sb=_mm512_set1_epi32(0x80000000); for(int j=0;j<N;j+=16){ int k=N-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); __m512 v=_mm512_maskz_loadu_ps(mk,s+j); _mm512_mask_storeu_ps(vp+j,mk,_mm512_add_ps(_mm512_maskz_loadu_ps(mk,vp+j),_mm512_castsi512_ps(_mm512_xor_si512(_mm512_castps_si512(kp),_mm512_and_si512(_mm512_castps_si512(v),sb))))); } }
  mw=_mm512_reduce_add_ps(am); double mix=0.05*mw/SR,P=1.05*mw; int pa[64],pb[64]; for(int c=0;c<nc;c++){ pa[c]=pb[c]=c; } for(int c=nc-1;c>0;c--){ int q=(int)(ru(g)*(c+1)),t=pa[c]; pa[c]=pa[q]; pa[q]=t; q=(int)(ru(g)*(c+1)); t=pb[c]; pb[c]=pb[q]; pb[q]=t; }
  double cum=0; int i=-1; double pi=0; float z[KG],ms[KG];
  for(int c=0;c<nc;c++){ double th=(c+ru(g))/nc*P; while(i<N-1&&cum<=th){ i++; pi=cp[i]+mix*(D->mode==1?1+r[i]:1); cum+=pi; }
    double Ri= D->mode==1? 1+r[i] : 1; int ip=(int)((pa[c]+ru(g))/nc*D->npsi); if(ip>=D->npsi) ip=D->npsi-1; float so=s[i]; double ao=fabsf(so),sg=so>0?1:-1;
#ifdef TWOSIDE   // direction of the event: towards the far yield point with probability r_far/(r_near+r_far)
    if(ru(g)<1/(1+exp((pow(1+ao,1.5)-pow(fmax(1-ao,0),1.5))/D->T))){ sg=-sg; ao=-ao; }
#endif
    const float*K=D->G2+(size_t)ip*2*L*L; double G0=K[0];
    int ixx=i/L,iy=i%L; __m512 f=_mm512_setzero_ps(); float fs=0; for(int jx=0;jx<L;jx++){ int row=jx-ixx; if(row<0)row+=L; const float*gg=K+(size_t)row*2*L+L-iy,*vv=vp+(size_t)jx*L; for(int jy=0;jy<L;jy+=16){ int k=L-jy; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); f=_mm512_mask3_fmadd_ps(_mm512_maskz_loadu_ps(mk,gg+jy),_mm512_maskz_loadu_ps(mk,vv+jy),f,mk); } }
    fs=_mm512_reduce_add_ps(f); double F=(fs-G0*vp[i])*sg; double mt=zgrid(D,ao,G0,F,Xm,x0,ae,z,ms); double U=(pb[c]+ru(g))/nc,zz; const double ep= mt>1e-30? 0.05 : 1.0;
    if(U<ep) zz=-log(U/ep); else { double q=(U-ep)/(1-ep)*mt; int k=0; while(k<KG-2&&q>=ms[k]){ q-=ms[k]; k++; } while(k>0&&!(ms[k]>0)) k--; double fr=ms[k]>0?q/ms[k]:0.5; fr=fr<0?0:fr>1?1:fr; zz=z[k]+fr*(z[k+1]-z[k]); }
    double qd=ep*exp(-zz); if(ep<1){ int k=0; if(zz>=z[0]&&zz<z[KG-1]){ int l=0,h=KG-1; while(h-l>1){ int m=(l+h)/2; if(z[m]<=zz) l=m; else h=m; } k=l; if(z[k+1]>z[k]) qd+=(1-ep)*ms[k]/(mt*(z[k+1]-z[k])); } }
    cg[c]=0; double dd=zz+ao-1; float d=(float)(dd*sg); float*t=D->cb+(size_t)c*D->S1; memcpy(t,s,4*N); kick(L,D->G2,t,i,ip,d); t[i]=so+(float)G0*d;
    double x=evalX(D->mode,N,t,D->cr+(size_t)c*D->S2,D->T); if(!(x>0)) continue; double q=lam!=0?Qpot(N,t,x0):0; D->cx[c]=x; D->cq[c]=q;
    double w=Ri/SR*P/pi*exp(-zz)/qd*exp(lnU(x,a,x0)-lnU(Xm,a,x0)-lam*(q-Qm)); if(Ep>=0) w*=(D->mode==1?(N+x/D->T):N)/(Ep+x); cg[c]=w; tot+=w;
    if(c==0){ double xi=fabs(dd)/u,ph=u*(sqrt(xi*xi+0.16)-0.4),se,s1=ao+G0*dd; se=x-Xm-(vsc(D,s1)-vsc(D,ao))-F*dd/sqrt(1+xi*xi/4.84); double ww=w>10?10:w; D->sn+=ww*se*ph; D->sd+=ww*ph*ph; } }
  if(!(tot>0)) return 0; double v=ru(g)*tot; int c=0; while(c<nc-1&&v>=cg[c]){v-=cg[c];c++;} while(cg[c]<=0)c--;
  memcpy(s,D->cb+(size_t)c*D->S1,4*N); if(D->mode==1) memcpy(r,D->cr+(size_t)c*D->S2,4*D->S2); *X=D->cx[c]; *Q=D->cq[c]; return tot/nc; }
static mdl mk(int L,int npsi,const float*G2,int mode,double T,int nc,double pl,double cw){ mdl D; D.N=L*L; D.S1=((D.N+15)/16)*16; D.S2=2*D.N+64; D.L=L; D.npsi=npsi; D.G2=G2; D.mode=mode; D.T=T; D.imp=nc<0; if(nc<0) nc=-nc; D.nc=nc; D.pl=pl; D.cw=cw; D.p0=0.5; D.sn=D.sd=0; D.vp=aligned_alloc(64,4*(size_t)D.S1+64); D.cp=aligned_alloc(64,4*(size_t)D.S1+64); D.tab=malloc(sizeof(float)*NU*NY); tau_init();
  D.cb=aligned_alloc(64,4*(size_t)nc*D.S1); D.cr=aligned_alloc(64,4*(size_t)nc*D.S2); D.cx=malloc(8*nc); D.cq=malloc(8*nc); D.cg=malloc(8*nc); return D; }
static void fr(mdl*D){ free(D->cb);free(D->cr);free(D->cx);free(D->cq);free(D->cg);free(D->vp);free(D->cp);free(D->tab); }
static inline double gev(mdl*D,float*s,float*r,double*X,double*Q,double a,double x0,double lam,double Ep,rng_t*g){ return D->imp? gev3(D,s,r,X,Q,a,x0,lam,Ep,g) : gev0(D,s,r,X,Q,a,x0,lam,Ep,g); }
static double wmean(int M,const double*lw,double*p,double*ess,double*sum){ double mx=-1e300,S=0,SS=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return -1e300;
  for(int m=0;m<M;m++){p[m]=lw[m]>-1e299?exp(lw[m]-mx):0;S+=p[m];SS+=p[m]*p[m];} *ess=S*S/SS; *sum=S; return mx+log(S/M); }
static void sysres(int M,const double*p,double S,int*cnt,rng_t*g){ double u=ru(g),c=0; int q=0; for(int m=0;m<M;m++){c+=p[m]*M/S; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n;} int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;} }
// event chain (as epm.c:gchain, without windows).  obs per walker and block: N/(Ep+X), X/N, mean|sigma|, mean sigma^2, plus per block (lwv): mean over walkers of the variance of the local log-weight
int gchain2(int L,int npsi,const float*G2,int mode,double T,double Ep,int M,long nst,int nb,double a,double x0,double lam,int nc,double pl,double cw,float*sig,uint64_t seed,double*lnG,double*obs,double*xfinal,double*lwv){
  mdl D=mk(L,npsi,G2,mode,T,nc,pl,cw); int N=D.N,no=4; rng_t g; rseed(&g,seed); float*r= mode==1? aligned_alloc(64,sizeof(float)*(size_t)M*D.S2):NULL; double*X=malloc(8*M),*Q=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  for(int m=0;m<M;m++){ X[m]=evalX(mode,N,sig+(size_t)m*N,r?r+(size_t)m*D.S2:NULL,T); Q[m]=lam!=0?Qpot(N,sig+(size_t)m*N,x0):0; }
  memset(obs,0,8*(size_t)M*nb*no); for(int b=0;b<nb;b++)lnG[b]=lwv[b]=0; long per=nst/nb;
  for(long st=0;st<per*nb;st++){ int b=(int)(st/per); double v1=0,v2=0; int nv=0; if(st%8==0) prep(&D,a+1,x0,M,X,lw);
    for(int m=0;m<M;m++){ float*s=sig+(size_t)m*N; double f=gev(&D,s,r?r+(size_t)m*D.S2:NULL,&X[m],&Q[m],a,x0,lam,Ep,&g); if(f<=0){lw[m]=-1e300;continue;} double l=log(f); lw[m]+=l; v1+=l; v2+=l*l; nv++;
      double*o=obs+((size_t)m*nb+b)*no; o[0]+=N/(Ep+X[m]); o[1]+=X[m]/N; if(st%16==0){double a1=0,a2=0; for(int j=0;j<N;j++){a1+=fabsf(s[j]);a2+=s[j]*s[j];} o[2]+=16*a1/N;o[3]+=16*a2/N;} }
    if(nv>1) lwv[b]+=(v2/nv-v1*v1/nv/nv)/per;
    double ess,S,lm=wmean(M,lw,p,&ess,&S); if(lm<=-1e299) return 1;
    if(ess<0.6*M||(st+1)%per==0){ lnG[b]+=lm; sysres(M,p,S,cnt,&g); int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(sig+(size_t)m*N,sig+(size_t)src*N,4*N); memcpy(obs+(size_t)m*nb*no,obs+(size_t)src*nb*no,8*(size_t)nb*no);
        if(r)memcpy(r+(size_t)m*D.S2,r+(size_t)src*D.S2,4*D.S2); X[m]=X[src]; Q[m]=Q[src]; cnt[src]--; } for(int m=0;m<M;m++)lw[m]=0; } }
  for(int m=0;m<M;m++)xfinal[m]=X[m]/N; free(r);free(X);free(Q);free(lw);free(p);free(cnt);fr(&D); return 0; }
// real time (unit 1/r0; finite T), as epm.c:gtime: guide parameters av,x0v,lv have nb+1 entries; av=lv=0 at both ends gives plain averages of exp(-sK).  Resampling only if the effective number of walkers is below 0.6 M.
// lnZ: ln E[e^{-sK}]+N r0 t; K: events of the final walkers; lwf: their log-weights (mean weight 1); Kh[b*M+m]: K history along the ancestry
// tg (nb+1 entries, tg[0]=0, tg[nb]=tobs): block boundaries, i.e. the times at which walkers are compared and resampled; NULL: uniform
int gtime3(int L,int npsi,const float*G2,double T,double s,double tobs,int nb,const double*tg,int M,const double*av,const double*x0v,const double*lv,int nc,double pl,double cw,float*sig,uint64_t seed,double*lnZ,int64_t*K,double*lwf,double*Xf,int32_t*Kh){
  mdl D=mk(L,npsi,G2,1,T,nc,pl,cw); int N=D.N; rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,sizeof(float)*(size_t)M*D.S2); double*X=malloc(8*M),*Q=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  for(int m=0;m<M;m++){ X[m]=evalX(1,N,sig+(size_t)m*N,r+(size_t)m*D.S2,T); Q[m]=lv[0]!=0?Qpot(N,sig+(size_t)m*N,x0v[0]):0; K[m]=0; lw[m]=lnU(X[m],av[0],x0v[0])-lv[0]*Q[m]; }
  double cum=0,ess,S;
  for(int b=0;b<nb;b++){ double dt= tg? tg[b+1]-tg[b] : tobs/nb; prep(&D,av[b],x0v[b],M,X,lw);
    for(int m=0;m<M;m++){ if(lw[m]<-1e299) continue; float*sg=sig+(size_t)m*N,*rr=r+(size_t)m*D.S2; double t=0;
      while(1){ double Xm=X[m]; t+=rexp_(&g)/(Xm/T); if(t>=dt) break; double f=gev(&D,sg,rr,&X[m],&Q[m],av[b],x0v[b],lv[b],-1,&g); if(f<=0){ lw[m]=-1e300; break; } K[m]++; lw[m]+=-s+log((N+Xm/T)/(Xm/T)*f); }
      if(lw[m]>-1e299){ double q1=lv[b+1]!=0?Qpot(N,sg,x0v[b+1]):0; lw[m]-=lnU(X[m],av[b],x0v[b])+lv[b+1]*q1-lv[b]*Q[m]; Q[m]=q1; lw[m]+=lnU(X[m],av[b+1],x0v[b+1]); }
      if(Kh) Kh[(size_t)b*M+m]=(int32_t)K[m]; }
    double lm=wmean(M,lw,p,&ess,&S); if(lm<=-1e299) return 1;
    if(ess<0.6*M&&b<nb-1){ cum+=lm; sysres(M,p,S,cnt,&g); int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(sig+(size_t)m*N,sig+(size_t)src*N,4*N); memcpy(r+(size_t)m*D.S2,r+(size_t)src*D.S2,4*D.S2); X[m]=X[src]; Q[m]=Q[src]; K[m]=K[src];
        if(Kh) for(int q=0;q<=b;q++) Kh[(size_t)q*M+m]=Kh[(size_t)q*M+src]; cnt[src]--; } for(int m=0;m<M;m++)lw[m]=0; } }
  double lm=wmean(M,lw,p,&ess,&S); *lnZ=cum+lm; for(int m=0;m<M;m++){ Xf[m]=X[m]; lwf[m]=lw[m]>-1e299?lw[m]-lm:-1e300; } free(r);free(X);free(Q);free(lw);free(p);free(cnt);fr(&D); return 0; }
int gtime2(int L,int npsi,const float*G2,double T,double s,double tobs,int nb,int M,const double*av,const double*x0v,const double*lv,int nc,double pl,double cw,float*sig,uint64_t seed,double*lnZ,int64_t*K,double*lwf,double*Xf,int32_t*Kh){
  return gtime3(L,npsi,G2,T,s,tobs,nb,NULL,M,av,x0v,lv,nc,pl,cw,sig,seed,lnZ,K,lwf,Xf,Kh); }

// Adaptive choice of the one-body part: for given configurations the local growth ln<w U'/U> and the weighted mean change of the hat functions b_k(t), k=0..NT (nodes t=k/NT, t=y/(y+2), y=|sigma|/m), under the present guide.  A change dq of the coefficients changes the local growth by -lam sum_k dq_k db_k.
int gfeat(int L,int npsi,const float*G2,int mode,double T,double Ep,int M,double a,double x0,double lam,int nc,int rep,const float*sig,uint64_t seed,double*lg,double*D){
  mdl Q=mk(L,npsi,G2,mode,T,nc,.5,2.0); int N=Q.N; rng_t g; rseed(&g,seed); double*X=malloc(8*M),*lw=calloc(M,8); float*s=aligned_alloc(64,4*(size_t)Q.S1),*r=aligned_alloc(64,4*(size_t)Q.S2),*r0=aligned_alloc(64,4*(size_t)Q.S2); double f0[NT+1],f1[NT+1];
  for(int m=0;m<M;m++) X[m]=evalX(mode,N,sig+(size_t)m*N,mode==1?r0:NULL,T); prep(&Q,a+1,x0,M,X,lw);
  for(int m=0;m<M;m++){ const float*s0=sig+(size_t)m*N; double*d=D+(size_t)m*(NT+1); evalX(mode,N,s0,mode==1?r0:NULL,T); double q0=lam!=0?Qpot(N,s0,x0):0,W=0;
    #define HATS(f,u) { double mm=mabs(N,u,x0); for(int k=0;k<=NT;k++) f[k]=0; for(int i=0;i<N;i++){ double c=fabsf(u[i])/mm,t=c/(c+2.0)*NT; int k=(int)t; if(k>NT-1)k=NT-1; t-=k; f[k]+=1-t; f[k+1]+=t; } }
    HATS(f0,s0); for(int k=0;k<=NT;k++) d[k]=0;
    for(int t=0;t<rep;t++){ memcpy(s,s0,4*N); if(mode==1)memcpy(r,r0,4*Q.S2); double x=X[m],q=q0,w=gev(&Q,s,mode==1?r:NULL,&x,&q,a,x0,lam,Ep,&g); if(!(w>0)) continue; HATS(f1,s); W+=w; for(int k=0;k<=NT;k++) d[k]+=w*(f1[k]-f0[k]); }
    lg[m]=log(W/rep); for(int k=0;k<=NT;k++) d[k]/=W; }
  free(X);free(lw);free(s);free(r);free(r0);fr(&Q); return 0; }
