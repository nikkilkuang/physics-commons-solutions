// Tensorial model: improved event proposals (counterpart of guide2.c:gev3) for the event chain (t_gchain3) and for real time (t_gtime5; with the complete guide t_gtime6).  Guide U=(X+x0)^{-a} exp(-b H) with a one-body part H (see evalH; event chain only); all averages are unchanged, only the noise and the finite-population bias are smaller.
// Change of cost by an event with kick d (sign of p_i) at site i:  dX = [cost of site i after its new angle] - v(p_i) + F d/sqrt(1+(d/2.2u)^2) + p0 u (sqrt((d/u)^2+.16)-.4),  u=X/N,
//   F = linear response of all other sites, p0 fitted on the fly.  The site is drawn with probability ~ rate * tab(|p_i|/u,|c_i|/u) (c_i: component of the stress perpendicular to the director; tab: integral over z and the new angle at F=0),
//   z from the density integrated over the new angle (KG nodes), the new angle from its density at this z (NTH nodes).
#include "tens.c"
#define KG 32
#define NU 8
#define NYA 64
#define NYC 32
#define NTH 16
typedef struct{ int N,S,SW,S2,L,mode,nc; const float*G; double T,gxx,gxy,gyy; float*cb,*cr,*hx,*hy,*cp; double*cx,*cg; float*tab; double lu0,dlu,p0,sn,sd,b,lo,hi,af; double*cf; int q; double ph0,b2,afe; } tmd;
static inline __m512 vcost(int mode,double T,__m512 s){ __m512 one=_mm512_set1_ps(1.0f),v=_mm512_sub_ps(one,v32(s)); if(mode==0) return v; return _mm512_mul_ps(_mm512_set1_ps((float)T),_mm512_sub_ps(exp2v(_mm512_mul_ps(_mm512_set1_ps((float)(1.44269504088896/T)),v)),one)); }
static inline double vc1(int mode,double T,double p){ double x=1-fabs(p),v=1-(x>0?x*sqrt(x):0); return mode==0? v : T*expm1(v/T); }
static inline __m512 log2v(__m512 x){ __m512 e=_mm512_getexp_ps(x),m=_mm512_getmant_ps(x,_MM_MANT_NORM_1_2,_MM_MANT_SIGN_zero),t=_mm512_sub_ps(m,_mm512_set1_ps(1.0f));
  __m512 p=_mm512_set1_ps(-0.0821343f); p=_mm512_fmadd_ps(p,t,_mm512_set1_ps(0.3218832f)); p=_mm512_fmadd_ps(p,t,_mm512_set1_ps(-0.6774097f)); p=_mm512_fmadd_ps(p,t,_mm512_set1_ps(1.4378011f)); return _mm512_add_ps(e,_mm512_mul_ps(p,t)); }
// one-body part of the guide: U = (X+x0)^{-a} exp(-b H), H = sum_i h(|s_i|), h(m) = [g(0.383 m)+g(0.924 m)]/2 (average over the director with two nodes), g = c/(1+c/T) = cost x life time (c for T = infinity);
// |s_i| = modulus of the local stress.  The cost X contains only the component resolved on the present director; the director is redrawn at every event of the site, so the future cost depends on the modulus.  b is set by t_setb (default 0)
static double GB=0,GLO=0,GHI=1e300; void t_setb(double b){ GB=b; }
// elastic energy Phi = -<s,G^+ s> (G^+: pseudo-inverse of the kernel): factor Phi^{-af} of the guide.  An event changes Phi by exactly D^2-2D|p_i| = (z-1)^2-p_i^2 (code/energy_identity.py), so no sum over sites is needed.
// Phi weights the slowly relaxing stress modes, which X does not.  af and the start values of the M walkers are set by t_setphi (default: af=0)
static double GAF=0,*GPHI=NULL,GB2=0; void t_setphi(double af,double*phi){ GAF=phi?af:0; GPHI=phi; }
// further factor exp(-b2 Phi^2/(2N)): the guide gets steeper when the stresses grow (event chain only; default b2=0)
void t_setb2(double b){ GB2=b; }
void t_setw(double lo,double hi){ GLO=lo; GHI=hi; }      // event chain restricted to lo <= X <= hi (events that leave the window get weight 0)
static inline double evalH(int mode,int N,int S,const float*w,double T){ __m512 A=_mm512_setzero_ps(),c1=_mm512_set1_ps(0.38268343f),c2=_mm512_set1_ps(0.92387953f); for(int j=0;j<N;j+=16){ int k=N-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); __m512 x=_mm512_maskz_loadu_ps(mk,w+j),y=_mm512_maskz_loadu_ps(mk,w+S+j),m=_mm512_sqrt_ps(_mm512_fmadd_ps(x,x,_mm512_mul_ps(y,y)));
    __m512 h1=vcost(mode,T,_mm512_mul_ps(m,c1)),h2=vcost(mode,T,_mm512_mul_ps(m,c2)); if(mode==1){ __m512 iT=_mm512_set1_ps((float)(1/T)),o1=_mm512_set1_ps(1.0f); h1=_mm512_div_ps(h1,_mm512_fmadd_ps(h1,iT,o1)); h2=_mm512_div_ps(h2,_mm512_fmadd_ps(h2,iT,o1)); }   // cost x life time
    A=_mm512_mask_add_ps(A,mk,A,_mm512_add_ps(h1,h2)); } return 0.5*_mm512_reduce_add_ps(A); }
// general one-body part: Q = sum_i [q1(|s_i|)+q2(|p_i|)+q3(|c_i|)], p_i, c_i: components of the local stress along and perpendicular to the director; each q piecewise linear in t=y/(y+2), y=|.|/QM0, on NT intervals.  Set by t_setq (default: none); found by adapt_tensor.py with t_feat below
#define NT 16
static float QA[3][NT],QB[3][NT]; static double QM0=0.25; static int QON=0;
void t_setq(const double*q,double m0){ QON=0; QM0=m0; for(int s=0;s<3;s++) for(int k=0;k<NT;k++){ const double*v=q+s*(NT+1); QB[s][k]=(float)((v[k+1]-v[k])*NT); QA[s][k]=(float)(v[k]-(v[k+1]-v[k])*k); if(v[k]!=0||v[k+1]!=0) QON=1; } }
static inline __m512 qone(int s,__m512 x){ __m512 y=_mm512_mul_ps(x,_mm512_set1_ps((float)(1/QM0))),t=_mm512_div_ps(y,_mm512_add_ps(y,_mm512_set1_ps(2.0f))); __m512i k=_mm512_min_epi32(_mm512_cvttps_epi32(_mm512_mul_ps(t,_mm512_set1_ps(NT))),_mm512_set1_epi32(NT-1)); return _mm512_fmadd_ps(_mm512_permutexvar_ps(k,_mm512_loadu_ps(QB[s])),t,_mm512_permutexvar_ps(k,_mm512_loadu_ps(QA[s]))); }
static inline double evalQ(int N,int S,const float*w){ __m512 A=_mm512_setzero_ps(); for(int j=0;j<N;j+=16){ int k=N-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); __m512 x=_mm512_maskz_loadu_ps(mk,w+j),y=_mm512_maskz_loadu_ps(mk,w+S+j),nX=_mm512_maskz_loadu_ps(mk,w+2*S+j),nY=_mm512_maskz_loadu_ps(mk,w+3*S+j),m=_mm512_sqrt_ps(_mm512_fmadd_ps(x,x,_mm512_mul_ps(y,y))),p=_mm512_abs_ps(_mm512_maskz_loadu_ps(mk,w+4*S+j)),c=_mm512_abs_ps(_mm512_fmsub_ps(nY,x,_mm512_mul_ps(nX,y)));
    A=_mm512_mask_add_ps(A,mk,A,_mm512_add_ps(qone(0,m),_mm512_add_ps(qone(1,p),qone(2,c)))); } return _mm512_reduce_add_ps(A); }
static inline double q1c(double p,double c){ float o[16]; double m=sqrt(p*p+c*c); _mm512_storeu_ps(o,qone(0,_mm512_set1_ps((float)m))); double a=o[0]; _mm512_storeu_ps(o,qone(1,_mm512_set1_ps((float)p))); a+=o[0]; _mm512_storeu_ps(o,qone(2,_mm512_set1_ps((float)c))); return a+o[0]; }
static float PC[NTH];
static float TAU[KG],PH[NTH],PS[NTH],PW[NTH]; static int tau_ok=0;
static void tau_init(void){ if(tau_ok) return; double A=asinh(600.0); for(int k=0;k<KG;k++) TAU[k]=(float)(0.1*sinh(A*(2.0*k/(KG-1)-1)));
  for(int j=0;j<NTH;j++){ PH[j]=(float)(M_PI/2*pow((double)j/(NTH-1),1.7)); PS[j]=sinf(PH[j]); PC[j]=fabsf(cosf(PH[j])); } for(int j=0;j<NTH;j++) PW[j]=(float)(((j<NTH-1?PH[j+1]:PH[j])-(j>0?PH[j-1]:PH[j]))/M_PI); tau_ok=1; }      // weights of the average over phi in [0,pi/2]
// density of z, averaged over the new angle; c2 = squared perpendicular component
static inline double tzgrid(const tmd*D,double ao,double c2,double G0,double F,double X,double x0,double a,double iPhi,float*restrict z,float*restrict mass){
  double u=X/D->N,us=u>0.25?0.25:u,d0=-ao/G0,lx=1.0/(X+x0),v0=vc1(D->mode,D->T,ao),Q0= D->q? q1c(ao,sqrt(c2)) : 0; float t[KG]; const __m512 l2e=_mm512_set1_ps(1.44269504f); __m512 vu=_mm512_set1_ps((float)(1.0/u)),one=_mm512_set1_ps(1.0f),vl=_mm512_set1_ps((float)lx),va=_mm512_set1_ps((float)a),lo=_mm512_set1_ps(0.05f),cl=_mm512_set1_ps(100.0f),cm=_mm512_set1_ps(-120.0f);
  for(int k=0;k<KG;k+=16){ __m512 d=_mm512_fmadd_ps(_mm512_set1_ps((float)us),_mm512_loadu_ps(TAU+k),_mm512_set1_ps((float)d0)),zc=_mm512_max_ps(_mm512_add_ps(d,_mm512_set1_ps((float)(1-ao))),_mm512_setzero_ps());
    __m512 xi=_mm512_mul_ps(d,vu),x2=_mm512_mul_ps(xi,xi),Sq=_mm512_mul_ps(_mm512_set1_ps((float)(D->p0*u)),_mm512_sub_ps(_mm512_sqrt_ps(_mm512_add_ps(x2,_mm512_set1_ps(0.16f))),_mm512_set1_ps(0.4f)));
    __m512 lin=_mm512_mul_ps(_mm512_mul_ps(_mm512_set1_ps((float)F),d),_mm512_rsqrt14_ps(_mm512_fmadd_ps(x2,_mm512_set1_ps((float)(1/4.84)),one))),base=_mm512_fmadd_ps(_mm512_sub_ps(_mm512_add_ps(Sq,lin),_mm512_set1_ps((float)v0)),vl,one);
    __m512 p1=_mm512_fmadd_ps(_mm512_set1_ps((float)G0),d,_mm512_set1_ps((float)ao)),mm=_mm512_sqrt_ps(_mm512_fmadd_ps(p1,p1,_mm512_set1_ps((float)c2))),ac=_mm512_setzero_ps(),Lf=ac,Qm= D->q? _mm512_sub_ps(qone(0,mm),_mm512_set1_ps((float)Q0)) : ac;
    if(D->af!=0) Lf=_mm512_mul_ps(_mm512_set1_ps((float)-D->afe),log2v(_mm512_max_ps(_mm512_fmadd_ps(_mm512_mul_ps(d,_mm512_sub_ps(d,_mm512_set1_ps((float)(2*ao)))),_mm512_set1_ps((float)iPhi),one),_mm512_set1_ps(0.01f))));
    for(int j=0;j<NTH;j++){ __m512 q=_mm512_max_ps(_mm512_fmadd_ps(vcost(D->mode,D->T,_mm512_mul_ps(mm,_mm512_set1_ps(PS[j]))),vl,base),lo),lt=_mm512_min_ps(_mm512_mul_ps(_mm512_sub_ps(_mm512_setzero_ps(),va),log2v(q)),cl); if(D->q) lt=_mm512_min_ps(_mm512_fnmadd_ps(l2e,_mm512_add_ps(Qm,_mm512_add_ps(qone(1,_mm512_mul_ps(mm,_mm512_set1_ps(PS[j]))),qone(2,_mm512_mul_ps(mm,_mm512_set1_ps(PC[j]))))),lt),cl); ac=_mm512_fmadd_ps(_mm512_set1_ps(PW[j]),exp2v(_mm512_max_ps(lt,cm)),ac); }
    _mm512_storeu_ps(z+k,zc); _mm512_storeu_ps(t+k,_mm512_mul_ps(ac,exp2v(_mm512_min_ps(_mm512_max_ps(_mm512_fmadd_ps(zc,_mm512_set1_ps(-1.44269504f),Lf),cm),cl)))); }
  double tot=0; for(int k=0;k<KG-1;k++){ float m=0.5f*(t[k]+t[k+1])*(z[k+1]-z[k]); mass[k]=m; tot+=m; } return tot; }
static void tprep(tmd*D,double a,double x0,int M,const double*X,const double*lw,const double*Phi){ double fx=0; int nf=0; if(D->af!=0&&Phi) for(int m=0;m<M;m++){ if(lw&&lw[m]<-1e299) continue; fx+=Phi[m]/(X[m]*X[m]); nf++; } if(nf) fx/=nf; double lo=1e300,hi=0; for(int m=0;m<M;m++){ if(lw&&lw[m]<-1e299) continue; if(X[m]<lo)lo=X[m]; if(X[m]>hi)hi=X[m]; } if(!(hi>0)) return; lo/=D->N; hi/=D->N;
  if(D->sd>0){ double p=D->sn/D->sd; p=p<0?0:p>20?20:p; D->p0=0.5*D->p0+0.5*p; D->sn=D->sd=0; } D->lu0=log(lo); D->dlu=(log(hi)-log(lo))/(NU-1); if(D->dlu<1e-6) D->dlu=1e-6; float z[KG],ms[KG]; double g=0.5*(D->gxx+D->gyy);
  for(int k=0;k<NU;k++){ double u=exp(D->lu0+k*D->dlu); for(int i=0;i<NYA;i++) for(int j=0;j<NYC;j++){ double q=(i+0.5)/NYA,p=(j+0.5)/NYC,ao=4*q/(1-q)*u,c=4*p/(1-p)*u,fk=fx*u*u*D->N*(double)D->N; D->afe=D->af+D->b2*fk*fk/D->N; D->tab[(k*NYA+i)*NYC+j]=(float)tzgrid(D,ao,c*c,g,0.0,u*D->N,x0,a,fx>0?1/(fx*u*u*D->N*(double)D->N+D->ph0):0,z,ms); } } }
// one event with nc candidates; Ep>=0: weight of the event chain included.  returns the mean candidate weight and updates w,r,X
static inline double tgev(tmd*D,float*w,float*r,double*X,double*Phi,double a,double x0,double Ep,rng_t*g){
  int N=D->N,S=D->S,L=D->L,nc=D->nc; double Xm=*X,u=Xm/N,tot=0,H0= D->b!=0? evalH(D->mode,N,S,w,D->T) : 0,Q0= D->q? evalQ(N,S,w) : 0,ae=a+(Ep>=0?1:0),SR= D->mode==1? N+Xm/D->T : N; float*cp=D->cp,*hx=D->hx,*hy=D->hy; double*cg=D->cg; int ku=(int)((log(u)-D->lu0)/D->dlu+0.5); ku=ku<0?0:ku>=NU?NU-1:ku; const float*tb=D->tab+(size_t)ku*NYA*NYC; D->afe=D->af+(Phi?D->b2*(*Phi)*(*Phi)/N:0);
  __m512 one=_mm512_set1_ps(1.0f),iu=_mm512_set1_ps((float)(1/u)),four=_mm512_set1_ps(4.0f),am=_mm512_setzero_ps(); const float*nx=w+2*S,*ny=w+3*S,*pp=w+4*S;
  for(int j=0;j<N;j+=16){ int k=N-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); __m512 p=_mm512_maskz_loadu_ps(mk,pp+j),ab=_mm512_abs_ps(p),nX=_mm512_maskz_loadu_ps(mk,nx+j),nY=_mm512_maskz_loadu_ps(mk,ny+j),cc=_mm512_abs_ps(_mm512_fmsub_ps(nY,_mm512_maskz_loadu_ps(mk,w+j),_mm512_mul_ps(nX,_mm512_maskz_loadu_ps(mk,w+S+j)))),R= D->mode==1? _mm512_add_ps(one,_mm512_maskz_loadu_ps(mk,r+j)) : one;
    __m512 ya=_mm512_mul_ps(ab,iu),yc=_mm512_mul_ps(cc,iu); __m512i ia=_mm512_min_epi32(_mm512_cvttps_epi32(_mm512_mul_ps(_mm512_set1_ps(NYA),_mm512_div_ps(ya,_mm512_add_ps(ya,four)))),_mm512_set1_epi32(NYA-1)),ic=_mm512_min_epi32(_mm512_cvttps_epi32(_mm512_mul_ps(_mm512_set1_ps(NYC),_mm512_div_ps(yc,_mm512_add_ps(yc,four)))),_mm512_set1_epi32(NYC-1));
    __m512 q=_mm512_mul_ps(R,_mm512_i32gather_ps(_mm512_add_epi32(_mm512_mullo_epi32(ia,_mm512_set1_epi32(NYC)),ic),tb,4)),sq=_mm512_sqrt_ps(_mm512_max_ps(_mm512_sub_ps(one,ab),_mm512_setzero_ps())),h=_mm512_mul_ps(_mm512_mul_ps(_mm512_set1_ps(1.5f),sq),R); h=_mm512_castsi512_ps(_mm512_or_si512(_mm512_castps_si512(h),_mm512_and_si512(_mm512_castps_si512(p),_mm512_set1_epi32(0x80000000))));
    _mm512_mask_storeu_ps(hx+j,mk,_mm512_mul_ps(h,nX)); _mm512_mask_storeu_ps(hy+j,mk,_mm512_mul_ps(h,nY)); _mm512_mask_storeu_ps(cp+j,mk,q); am=_mm512_mask_add_ps(am,mk,am,q); }
  double mw=_mm512_reduce_add_ps(am),mix=0.05*mw/SR,P=1.05*mw; int pb[64]; for(int c=0;c<nc;c++) pb[c]=c; for(int c=nc-1;c>0;c--){ int q=(int)(ru(g)*(c+1)),t=pb[c]; pb[c]=pb[q]; pb[q]=t; }
  double cum=0; int i=-1; double pi=0; float z[KG],ms[KG];
  for(int c=0;c<nc;c++){ double th=(c+ru(g))/nc*P; while(i<N-1&&cum<=th){ i++; pi=cp[i]+mix*(D->mode==1?1+r[i]:1); cum+=pi; }
    double Ri= D->mode==1? 1+r[i] : 1,nxi=nx[i],nyi=ny[i]; float so=pp[i]; double ao=fabsf(so),sg=so>0?1:-1,cc=nyi*w[i]-nxi*w[S+i],G0=nxi*nxi*D->gxx+2*nxi*nyi*D->gxy+nyi*nyi*D->gyy; int ixx=i/L,iy=i%L; __m512 A=_mm512_setzero_ps(),B=A;
    for(int jx=0;jx<L;jx++){ int row=jx-ixx; if(row<0)row+=L; const float*ga=D->G+(size_t)row*2*L+L-iy,*gb=ga+2*L*L,*gc=gb+2*L*L,*vx=hx+(size_t)jx*L,*vy=hy+(size_t)jx*L; for(int jy=0;jy<L;jy+=16){ int k=L-jy; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); __m512 x=_mm512_maskz_loadu_ps(mk,vx+jy),y=_mm512_maskz_loadu_ps(mk,vy+jy),b=_mm512_maskz_loadu_ps(mk,gb+jy);
        A=_mm512_mask3_fmadd_ps(_mm512_maskz_loadu_ps(mk,ga+jy),x,A,mk); A=_mm512_mask3_fmadd_ps(b,y,A,mk); B=_mm512_mask3_fmadd_ps(b,x,B,mk); B=_mm512_mask3_fmadd_ps(_mm512_maskz_loadu_ps(mk,gc+jy),y,B,mk); } }
    double F=(nxi*_mm512_reduce_add_ps(A)+nyi*_mm512_reduce_add_ps(B)-(hx[i]*(D->gxx*nxi+D->gxy*nyi)+hy[i]*(D->gxy*nxi+D->gyy*nyi)))*sg; double mt=tzgrid(D,ao,cc*cc,G0,F,Xm,x0,ae,Phi?1/(*Phi+D->ph0):0,z,ms),U=(pb[c]+ru(g))/nc,zz; const double ep= mt>1e-30? 0.05 : 1.0;
    if(U<ep) zz=-log(U/ep); else { double q=(U-ep)/(1-ep)*mt; int k=0; while(k<KG-2&&q>=ms[k]){ q-=ms[k]; k++; } while(k>0&&!(ms[k]>0)) k--; double fr=ms[k]>0?q/ms[k]:0.5; fr=fr<0?0:fr>1?1:fr; zz=z[k]+fr*(z[k+1]-z[k]); }
    double qd=ep*exp(-zz); if(ep<1&&zz>=z[0]&&zz<z[KG-1]){ int l=0,h=KG-1; while(h-l>1){ int m=(l+h)/2; if(z[m]<=zz) l=m; else h=m; } if(z[l+1]>z[l]) qd+=(1-ep)*ms[l]/(mt*(z[l+1]-z[l])); }
    cg[c]=0; double dd=zz+ao-1,d=dd*sg; float*t=D->cb+(size_t)c*D->SW; memcpy(t,w,4*D->SW); tkick(L,D->G,t,i,(float)(d*nxi),(float)(d*nyi));
    // new angle: |p| = |s'| sin(phi), theta = psi +- phi (+pi)
    double sx=t[i],sy=t[S+i],as=sqrt(sx*sx+sy*sy),psi=atan2(sy,sx),xi=dd/u,base=1+(D->p0*u*(sqrt(xi*xi+0.16)-0.4)+F*dd/sqrt(1+xi*xi/4.84)-vc1(D->mode,D->T,ao))/(Xm+x0); float gq[NTH],gm[NTH]; __m512 qv=_mm512_max_ps(_mm512_fmadd_ps(vcost(D->mode,D->T,_mm512_mul_ps(_mm512_set1_ps((float)as),_mm512_loadu_ps(PS))),_mm512_set1_ps((float)(1/(Xm+x0))),_mm512_set1_ps((float)base)),_mm512_set1_ps(0.05f)),lq=_mm512_mul_ps(_mm512_set1_ps((float)-ae),log2v(qv)); if(D->q){ __m512 av=_mm512_set1_ps((float)as); lq=_mm512_fnmadd_ps(_mm512_set1_ps(1.44269504f),_mm512_add_ps(qone(1,_mm512_mul_ps(av,_mm512_loadu_ps(PS))),qone(2,_mm512_mul_ps(av,_mm512_loadu_ps(PC)))),lq); } lq=_mm512_sub_ps(lq,_mm512_set1_ps(_mm512_reduce_max_ps(lq))); _mm512_storeu_ps(gq,exp2v(_mm512_max_ps(lq,_mm512_set1_ps(-120.0f))));
    double gt=0; for(int j=0;j<NTH-1;j++){ gm[j]=0.5f*(gq[j]+gq[j+1])*(PH[j+1]-PH[j]); gt+=gm[j]; } double ph,V=ru(g); if(V<0.1) ph=V/0.1*M_PI/2; else { double q=(V-0.1)/0.9*gt; int j=0; while(j<NTH-2&&q>=gm[j]){ q-=gm[j]; j++; } double fr=gm[j]>0?q/gm[j]:0.5; fr=fr<0?0:fr>1?1:fr; ph=PH[j]+fr*(PH[j+1]-PH[j]); }
    int jl=0; while(jl<NTH-2&&PH[jl+1]<=ph) jl++; double qp=0.1*2/M_PI+0.9*gm[jl]/(gt*(PH[jl+1]-PH[jl])),bb=ru(g); int kb=(int)(bb*4); double thn=psi+((kb&1)?ph:-ph)+((kb&2)?M_PI:0); tset(S,t,i,thn);
    double x=evalX(D->mode,N,t+4*S,D->cr+(size_t)c*D->S2,D->T); if(!(x>0)||x<D->lo||x>D->hi) continue; D->cx[c]=x; double ww=Ri/SR*P/pi*exp(-zz)/qd*(2/M_PI)/qp*exp(-a*log((x+x0)/(Xm+x0))); if(D->b!=0) ww*=exp(-D->b*(evalH(D->mode,N,S,t,D->T)-H0)); if(D->q) ww*=exp(Q0-evalQ(N,S,t)); if(D->af!=0){ double f1=*Phi+dd*(dd-2*ao); if(!(f1>0)) continue; D->cf[c]=f1; ww*=exp(-D->af*log((f1+D->ph0)/(*Phi+D->ph0))-(D->b2!=0?D->b2*(f1*f1-*Phi**Phi)/(2*N):0)); } if(Ep>=0) ww*=(D->mode==1?(N+x/D->T):N)/(Ep+x); cg[c]=ww; tot+=ww;
    if(c==0){ double fh=u*(sqrt(xi*xi+0.16)-0.4),se=x-Xm-(vc1(D->mode,D->T,t[4*S+i])-vc1(D->mode,D->T,ao))-F*dd/sqrt(1+xi*xi/4.84),q=ww>10?10:ww; D->sn+=q*se*fh; D->sd+=q*fh*fh; } }
  if(!(tot>0)) return 0; double v=ru(g)*tot; int c=0; while(c<nc-1&&v>=cg[c]){v-=cg[c];c++;} while(cg[c]<=0)c--;
  memcpy(w,D->cb+(size_t)c*D->SW,4*D->SW); if(D->mode==1) memcpy(r,D->cr+(size_t)c*D->S2,4*D->S2); *X=D->cx[c]; if(D->af!=0) *Phi=D->cf[c]; return tot/nc; }
static tmd tmk(int L,const float*G,int mode,double T,int nc){ tmd D; D.N=L*L; D.S=SS(D.N); D.SW=5*D.S; D.S2=2*D.N+64; D.L=L; D.mode=mode; D.nc=nc; D.G=G; D.T=T; D.gxx=G[0]; D.gxy=G[2*L*L]; D.gyy=G[4*L*L]; D.p0=0.5; D.b=GB; D.q=QON; D.af=GAF; D.ph0=0; D.b2=GB2; D.afe=GAF; D.cf=malloc(8*nc); D.lo=GLO; D.hi=GHI; D.sn=D.sd=0; D.cb=aligned_alloc(64,4*(size_t)nc*D.SW); D.cr=aligned_alloc(64,4*(size_t)nc*D.S2);
  D.hx=aligned_alloc(64,4*(size_t)D.S+64); D.hy=aligned_alloc(64,4*(size_t)D.S+64); D.cp=aligned_alloc(64,4*(size_t)D.S+64); D.cx=malloc(8*nc); D.cg=malloc(8*nc); D.tab=malloc(sizeof(float)*NU*NYA*NYC); tau_init(); return D; }
static void tfr(tmd*D){ free(D->cb);free(D->cr);free(D->hx);free(D->hy);free(D->cp);free(D->cx);free(D->cg);free(D->cf);free(D->tab); }
static void copyw(tmd*D,int M,const double*p,double Su,int*cnt,float*W,float*r,double*X,int64_t*K,double*obs,int no,rng_t*g){ double u=ru(g),c=0; int q=0; for(int m=0;m<M;m++){ c+=p[m]*M/Su; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n; } {int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;}}
  int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(W+(size_t)m*D->SW,W+(size_t)src*D->SW,4*D->SW); if(r)memcpy(r+(size_t)m*D->S2,r+(size_t)src*D->S2,4*D->S2); X[m]=X[src]; if(K)K[m]=K[src]; if(obs)memcpy(obs+(size_t)m*no,obs+(size_t)src*no,8*(size_t)no); cnt[src]--; } }
// event chain, as tens.c:t_gchain (no windows).  obs per walker and block: N/(Ep+X), X/N, mean |p|, mean |s|;  lwv: variance of the local log-weight per block
static double*GLW=NULL; void t_setlw(double*p){GLW=p;}
int t_gchain3(int L,const float*G,int mode,double T,double Ep,int M,long nst,int nb,double a,double x0,int nc,float*W,uint64_t seed,double*lnG,double*obs,double*xfinal,double*lwv){
  tmd D=tmk(L,G,mode,T,nc); int N=D.N,S=D.S,no=4; rng_t g; rseed(&g,seed); float*r= mode==1? aligned_alloc(64,4*(size_t)M*D.S2):NULL; double*X=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  for(int m=0;m<M;m++){ t_refresh(L,W+(size_t)m*D.SW); X[m]=evalX(mode,N,W+(size_t)m*D.SW+4*S,r?r+(size_t)m*D.S2:NULL,T); } memset(obs,0,8*(size_t)M*nb*no); for(int b=0;b<nb;b++)lnG[b]=lwv[b]=0; long per=nst/nb;
  for(long st=0;st<per*nb;st++){ int b=(int)(st/per); double v1=0,v2=0; int nv=0; if(st%8==0) tprep(&D,a+1,x0,M,X,lw,GPHI);
    for(int m=0;m<M;m++){ float*w=W+(size_t)m*D.SW; double f=tgev(&D,w,r?r+(size_t)m*D.S2:NULL,&X[m],D.af!=0?GPHI+m:NULL,a,x0,Ep,&g); if(f<=0){lw[m]=-1e300;continue;} double l=log(f); lw[m]+=l; v1+=l; v2+=l*l; nv++; double*o=obs+((size_t)m*nb+b)*no; o[0]+=N/(Ep+X[m]); o[1]+=X[m]/N;
      if(st%16==0){double a1=0,a2=0; for(int j=0;j<N;j++){a1+=fabsf(w[4*S+j]);a2+=sqrtf(w[j]*w[j]+w[S+j]*w[S+j]);} o[2]+=16*a1/N;o[3]+=16*a2/N;} if((st+m)%512==0){ double xo=X[m]; t_refresh(L,w); X[m]=evalX(mode,N,w+4*S,r?r+(size_t)m*D.S2:NULL,T); lw[m]-=a*log((X[m]+x0)/(xo+x0)); } }
    if(nv>1) lwv[b]+=(v2/nv-v1*v1/nv/nv)/per; if(GLW){ if((st+1)%per==0) for(int m=0;m<M;m++){GLW[(size_t)b*M+m]=lw[m]; lw[m]=0;} continue; } double mx=-1e300,Su=0,SQ=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return 1; for(int m=0;m<M;m++){p[m]=lw[m]>-1e299?exp(lw[m]-mx):0;Su+=p[m];SQ+=p[m]*p[m];}
    if(Su*Su/SQ<0.6*M||(st+1)%per==0){ lnG[b]+=mx+log(Su/M); copyw(&D,M,p,Su,cnt,W,r,X,(int64_t*)GPHI,obs,nb*no,&g); for(int m=0;m<M;m++)lw[m]=0; } }
  for(int m=0;m<M;m++)xfinal[m]=X[m]/N; free(r);free(X);free(lw);free(p);free(cnt);tfr(&D); return 0; }
// real time, as tens2.c:t_gtime3
// local growth factor g = <w U'/U> of M configurations (ln g in lg) and weighted mean change per event of the 3*(NT+1) hat functions (D), from rep sets of nc candidates
static void hats(int N,int S,const float*w,double*F){ memset(F,0,8*3*(NT+1)); for(int i=0;i<N;i++){ double x=w[i],y=w[S+i],v[3]={sqrt(x*x+y*y),fabs(w[4*S+i]),fabs(w[3*S+i]*x-w[2*S+i]*y)}; for(int s=0;s<3;s++){ double q=v[s]/QM0,t=q/(q+2)*NT; int k=(int)t; if(k>NT-1)k=NT-1; F[s*(NT+1)+k]+=1-(t-k); F[s*(NT+1)+k+1]+=t-k; } } }
int t_feat(int L,const float*G,int mode,double T,double Ep,int M,double a,double x0,int nc,int rep,const float*W,uint64_t seed,double*lg,double*Dk){
  tmd D=tmk(L,G,mode,T,nc); int N=D.N,S=D.S,nf=3*(NT+1); rng_t g; rseed(&g,seed); double*X=malloc(8*M); float*w=aligned_alloc(64,4*(size_t)D.SW),*r=aligned_alloc(64,4*(size_t)D.S2); double F0[3*(NT+1)],F[3*(NT+1)];
  for(int m=0;m<M;m++){ memcpy(w,W+(size_t)m*D.SW,4*D.SW); t_refresh(L,w); X[m]=evalX(mode,N,w+4*S,r,T); } tprep(&D,a+1,x0,M,X,NULL,GPHI);
  for(int m=0;m<M;m++){ const float*w0=W+(size_t)m*D.SW; double tot=0,*d=Dk+(size_t)m*nf; memset(d,0,8*nf); memcpy(w,w0,4*D.SW); t_refresh(L,w); hats(N,S,w,F0);
    for(int q=0;q<rep;q++){ memcpy(w,w0,4*D.SW); t_refresh(L,w); double x=evalX(mode,N,w+4*S,r,T); double ph=D.af!=0?GPHI[m]:0; tot+=tgev(&D,w,r,&x,&ph,a,x0,Ep,&g)*nc; for(int c=0;c<nc;c++) if(D.cg[c]>0){ hats(N,S,D.cb+(size_t)c*D.SW,F); for(int k=0;k<nf;k++) d[k]+=D.cg[c]*(F[k]-F0[k]); } }
    lg[m]=log(tot/(rep*nc)); for(int k=0;k<nf;k++) d[k]/=tot; }
  free(X);free(w);free(r);tfr(&D); return 0; }
int t_gtime5(int L,const float*G,double T,double s,double tobs,int nb,const double*tg,int M,const double*av,const double*x0v,int nc,float*W,uint64_t seed,double*lnZ,int64_t*K,double*lwf,double*Xf){
  tmd D=tmk(L,G,1,T,nc); D.b=0; D.q=0; D.af=0; D.lo=0; D.hi=1e300; int N=D.N,S=D.S; rng_t g; rseed(&g,seed); long nev=0;     // real time: without the one-body part (it would have to be removed at the end)
  float*r=aligned_alloc(64,4*(size_t)M*D.S2); double*X=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  for(int m=0;m<M;m++){ t_refresh(L,W+(size_t)m*D.SW); X[m]=evalX(1,N,W+(size_t)m*D.SW+4*S,r+(size_t)m*D.S2,T); K[m]=0; lw[m]=-av[0]*log(X[m]+x0v[0]); } double cum=0,Su=0,SQ,mx=0;
  for(int b=0;b<nb;b++){ double a=av[b],x0=x0v[b],dt= tg? tg[b+1]-tg[b] : tobs/nb; tprep(&D,a,x0,M,X,lw,NULL);
    for(int m=0;m<M;m++){ if(lw[m]<-1e299) continue; float*w=W+(size_t)m*D.SW; double t=0;
      while(1){ double Xm=X[m]; t+=rexp_(&g)/(Xm/T); if(t>=dt) break; double f=tgev(&D,w,r+(size_t)m*D.S2,&X[m],NULL,a,x0,-1,&g); if(f<=0){ lw[m]=-1e300; break; } K[m]++; lw[m]+=-s+log((N+Xm/T)/(Xm/T)*f); if((++nev)%512==0){ double xo=X[m]; t_refresh(L,w); X[m]=evalX(1,N,w+4*S,r+(size_t)m*D.S2,T); lw[m]-=a*log((X[m]+x0)/(xo+x0)); } }
      if(lw[m]>-1e299) lw[m]-=av[b+1]*log(X[m]+x0v[b+1])-a*log(X[m]+x0); }
    mx=-1e300,Su=0,SQ=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return 1; for(int m=0;m<M;m++){ p[m]=lw[m]>-1e299?exp(lw[m]-mx):0; Su+=p[m]; SQ+=p[m]*p[m]; }
    if(Su*Su/SQ<0.6*M&&b<nb-1){ cum+=mx+log(Su/M); copyw(&D,M,p,Su,cnt,W,r,X,K,NULL,0,&g); for(int m=0;m<M;m++) lw[m]=0; } }
  double lm=mx+log(Su/M); *lnZ=cum+lm; for(int m=0;m<M;m++){ Xf[m]=X[m]; lwf[m]=lw[m]>-1e299?lw[m]-lm:-1e300; } free(r);free(X);free(lw);free(p);free(cnt);tfr(&D); return 0; }

// real time with the complete guide U = (X+x0)^{-a} (Phi+ph0)^{-af} exp(-cq Q): a, x0, af, ph0, cq given at the nb+1 block boundaries (a = af = cq = 0 at the last one); P: N x N matrices (xx, xy, yy) of -G^+; q, m0: one-body part as in t_setq.
// Phi is followed exactly from event to event and recomputed from the stresses at every block boundary (the weights contain the followed value, so this introduces no error)
static inline double evalPhi(int N,int S,const float*w,const double*P){ double s=0; const double*A=P,*B=P+(size_t)N*N,*C=B+(size_t)N*N; for(int i=0;i<N;i++){ double u=0,v=0; const double*a=A+(size_t)i*N,*b=B+(size_t)i*N,*c=C+(size_t)i*N; 
    for(int j=0;j<N;j++){ double x=w[j],y=w[S+j]; u+=a[j]*x+b[j]*y; v+=b[j]*x+c[j]*y; } s+=w[i]*u+w[S+i]*v; } return s; }
int t_gtime6(int L,const float*G,const double*P,double T,double s,int nb,const double*tg,int M,const double*av,const double*x0v,const double*afv,const double*phv,const double*cqv,const double*q,double m0,int nc,float*W,uint64_t seed,double*lnZ,int64_t*K,double*lwf,double*Xf){
  tmd D=tmk(L,G,1,T,nc); D.b=0; D.lo=0; D.hi=1e300; int N=D.N,S=D.S; rng_t g; rseed(&g,seed); long nev=0; double qs[3*(NT+1)]; int anyq=0; for(int b=0;b<=nb;b++) if(cqv[b]!=0) anyq=1;
  float*r=aligned_alloc(64,4*(size_t)M*D.S2); double*X=malloc(8*M),*Ph=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M); t_setq(q,m0);
  for(int m=0;m<M;m++){ float*w=W+(size_t)m*D.SW; t_refresh(L,w); X[m]=evalX(1,N,w+4*S,r+(size_t)m*D.S2,T); Ph[m]=evalPhi(N,S,w,P); K[m]=0; lw[m]=-av[0]*log(X[m]+x0v[0])-(afv[0]!=0?afv[0]*log(Ph[m]+phv[0]):0)-(cqv[0]!=0?cqv[0]*evalQ(N,S,w):0); } double cum=0,Su=0,SQ,mx=0;
  for(int b=0;b<nb;b++){ double a=av[b],x0=x0v[b],dt=tg[b+1]-tg[b]; D.af=afv[b]; D.ph0=phv[b]; if(anyq){ for(int k=0;k<3*(NT+1);k++) qs[k]=cqv[b]*q[k]; t_setq(qs,m0); } D.q=anyq&&cqv[b]!=0; tprep(&D,a,x0,M,X,lw,Ph);
    for(int m=0;m<M;m++){ if(lw[m]<-1e299) continue; float*w=W+(size_t)m*D.SW; double t=0;
      while(1){ double Xm=X[m]; t+=rexp_(&g)/(Xm/T); if(t>=dt) break; double f=tgev(&D,w,r+(size_t)m*D.S2,&X[m],&Ph[m],a,x0,-1,&g); if(f<=0){ lw[m]=-1e300; break; } K[m]++; lw[m]+=-s+log((N+Xm/T)/(Xm/T)*f); if((++nev)%512==0){ double xo=X[m]; t_refresh(L,w); X[m]=evalX(1,N,w+4*S,r+(size_t)m*D.S2,T); lw[m]-=a*log((X[m]+x0)/(xo+x0)); } } }
    if(anyq) t_setq(q,m0);
    for(int m=0;m<M;m++) if(lw[m]>-1e299){ float*w=W+(size_t)m*D.SW; lw[m]-=av[b+1]*log(X[m]+x0v[b+1])-a*log(X[m]+x0); double f1=D.af!=0||afv[b+1]!=0?evalPhi(N,S,w,P):0; if(D.af!=0) lw[m]+=D.af*log(Ph[m]+D.ph0); if(afv[b+1]!=0) lw[m]-=afv[b+1]*log(f1+phv[b+1]); Ph[m]=f1; if(cqv[b+1]!=cqv[b]) lw[m]-=(cqv[b+1]-cqv[b])*evalQ(N,S,w); }
    mx=-1e300,Su=0,SQ=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return 1; for(int m=0;m<M;m++){ p[m]=lw[m]>-1e299?exp(lw[m]-mx):0; Su+=p[m]; SQ+=p[m]*p[m]; }
    if(Su*Su/SQ<0.6*M&&b<nb-1){ cum+=mx+log(Su/M); copyw(&D,M,p,Su,cnt,W,r,X,K,Ph,1,&g); for(int m=0;m<M;m++) lw[m]=0; } }
  double lm=mx+log(Su/M); *lnZ=cum+lm; for(int m=0;m<M;m++){ Xf[m]=X[m]; lwf[m]=lw[m]>-1e299?lw[m]-lm:-1e300; } for(int k=0;k<3*(NT+1);k++) qs[k]=0; t_setq(qs,m0); free(r);free(X);free(Ph);free(lw);free(p);free(cnt);tfr(&D); return 0; }
