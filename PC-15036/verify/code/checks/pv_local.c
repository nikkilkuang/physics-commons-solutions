/* Local density of Tr log H at one point, H = -g^{mn}D_m D_n - Q + mu^2 on a bundle of rank n at fixed Killing frequency xi (kappa^2=xi^2+mu^2=1),
   by brute force: all coefficient functions Taylor expanded about the point (3 variables, total derivative order <= 4), S_n = (Delta V)^n 1 in momentum space,
   Taylor arithmetic in the momentum.  No heat-kernel formula is used.  Called from pv_local.py through ctypes. */
#include <stdlib.h>
#include <string.h>
#include <complex.h>
typedef double complex cd;
#define NM 35
#define NQ 12
static int ex[NM][3], deg[NM], sh[NM][3], off[6], ntot, cnt[5]={1,4,10,20,35}, init=0; static double fac[5]={1,1,2,6,24};
static int idx(int a,int b,int c){for(int i=0;i<NM;i++)if(ex[i][0]==a&&ex[i][1]==b&&ex[i][2]==c)return i;return -1;}
void setup(void){ if(init)return; int p=0; for(int d=0;d<5;d++)for(int a=d;a>=0;a--)for(int b=d-a;b>=0;b--){ex[p][0]=a;ex[p][1]=b;ex[p][2]=d-a-b;deg[p]=d;p++;}
  for(int i=0;i<NM;i++)for(int j=0;j<3;j++){int e[3]={ex[i][0],ex[i][1],ex[i][2]};e[j]++;sh[i][j]=idx(e[0],e[1],e[2]);} off[0]=0; for(int g=0;g<5;g++)off[g+1]=off[g]+cnt[4-g]; ntot=off[5]; init=1; }
void monomials(int*o){setup();for(int i=0;i<NM;i++)for(int j=0;j<3;j++)o[3*i+j]=ex[i][j];}
typedef struct{int mq,al,b,a,c,e;cd v;}T;     /* mq order, y-monomial, k-factor (0:1, 1-3:k_i, 4-9:k_ik_j), matrix element (a,c) or a=-1 (identity), explicit derivative order e */
static int bi[6]={0,0,0,1,1,2},bj[6]={0,1,2,1,2,2};
int density(int n,const double*P,const double*B,const double*B0,const double*C,double xi,const double*kn,const double*wk,int nk,double*out){
  setup(); int cap=1<<20,nt=0; T*t=malloc(cap*sizeof(T));
  #define ADD(q_,al_,b_,a_,c_,e_,v_) do{ if((v_)!=0){ if(nt==cap){cap*=2;t=realloc(t,cap*sizeof(T));} t[nt].mq=q_;t[nt].al=al_;t[nt].b=b_;t[nt].a=a_;t[nt].c=c_;t[nt].e=e_;t[nt].v=v_;nt++; } }while(0)
  for(int b=0;b<10;b++)for(int q=0;q<NQ;q++)for(int al=0;al<NM;al++)ADD(q,al,b,-1,-1,0,P[(b*NQ+q)*NM+al]);
  for(int a=0;a<n;a++)for(int c=0;c<n;c++)for(int q=0;q<NQ;q++)for(int al=0;al<NM;al++){ long i0=((long)(a*n+c)*NQ+q)*NM+al;
    if(deg[al]<=3){ for(int j=0;j<3;j++)ADD(q,al,1+j,a,c,1,-I*B[(long)j*n*n*NQ*NM+i0]); ADD(q,al,0,a,c,1,-I*xi*B0[i0]); }
    if(deg[al]<=2)ADD(q,al,0,a,c,2,-C[i0]); }
  int G=ntot; long SZ=(long)n*NQ*G*n; cd*S=malloc(SZ*sizeof(cd)),*R=malloc(SZ*sizeof(cd)),*K=malloc(10*SZ*sizeof(cd));
  #define A4(X,a,q,h,b) X[(((long)(a)*NQ+(q))*G+(h))*n+(b)]
  memset(out,0,2*NQ*sizeof(double)); int qm[NQ],qt[NQ]; for(int q=0;q<NQ;q++){qm[q]=q/3;qt[q]=q%3;}
  static double coef[NM][NM]; static int tgt[NM][NM];          /* derivative al on monomial gp+al -> gp : (gp+al)!/gp! */
  for(int al=0;al<NM;al++)for(int gp=0;gp<NM;gp++){ if(deg[al]+deg[gp]>4){tgt[al][gp]=-1;continue;} double f=1; int e[3]; for(int j=0;j<3;j++){e[j]=ex[al][j]+ex[gp][j]; f*=fac[e[j]]/fac[ex[gp][j]];} tgt[al][gp]=idx(e[0],e[1],e[2]); coef[al][gp]=f; }
  cd ip[5]={1,I,-1,-I,1};
  for(int ik=0;ik<nk;ik++){ const double*k0=kn+3*ik; double D[NM];
    { double k2=k0[0]*k0[0]+k0[1]*k0[1]+k0[2]*k0[2],d0=1/(1+k2); /* D = 1/(1+k0^2+2k0.d+d^2): recursion D = d0(1-(2k0.d+d^2)D) */
      for(int i=0;i<NM;i++){ double s=i==0?1:0; for(int j=0;j<3;j++){ if(ex[i][j]>=1){int e[3]={ex[i][0],ex[i][1],ex[i][2]};e[j]--;s-=2*k0[j]*D[idx(e[0],e[1],e[2])];} if(ex[i][j]>=2){int e[3]={ex[i][0],ex[i][1],ex[i][2]};e[j]-=2;s-=D[idx(e[0],e[1],e[2])];} } D[i]=d0*s; } }
    memset(S,0,SZ*sizeof(cd)); for(int a=0;a<n;a++)A4(S,a,0,0,a)=1; double sg=1;
    for(int st=1;st<=5;st++){
      /* k-factors */
      memcpy(K,S,SZ*sizeof(cd));
      for(int m=1;m<10;m++){ cd*dst=K+(long)m*SZ; const cd*src; int j; if(m<=3){src=K;j=m-1;}else{src=K+(long)(1+bi[m-4])*SZ;j=bj[m-4];}
        #define LOOPH(stmt) for(int a=0;a<n;a++)for(int q=0;q<NQ;q++)for(int g=0;g<5;g++)for(int i=0;i<cnt[4-g];i++){stmt}
        LOOPH( cd*d_=&A4(dst,a,q,off[g]+i,0); const cd*s_=&A4(src,a,q,off[g]+i,0); for(int b=0;b<n;b++)d_[b]=k0[j]*s_[b]; )
        LOOPH( if(deg[i]+1<=4-g){ cd*d_=&A4(dst,a,q,off[g]+sh[i][j],0); const cd*s_=&A4(src,a,q,off[g]+i,0); for(int b=0;b<n;b++)d_[b]+=s_[b]; } ) }
      memset(R,0,SZ*sizeof(cd));
      for(int it=0;it<nt;it++){ T*x=t+it; const cd*src=K+(long)x->b*SZ; int da=deg[x->al]; cd v0=x->v*ip[da];
        for(int qs=0;qs<NQ;qs++){ int m=qm[qs]+qm[x->mq],tt=qt[qs]+qt[x->mq]; if(m>3||tt>2)continue; int qo=3*m+tt;
          for(int g=0;g+da+x->e<=4;g++){ int go=g+da+x->e; for(int gp=0;gp<cnt[4-go];gp++){ int s_=tgt[x->al][gp]; cd v=v0*coef[x->al][gp];
            if(x->a<0){ for(int a=0;a<n;a++){ cd*d=&A4(R,a,qo,off[go]+gp,0); const cd*s=&A4(src,a,qs,off[g]+s_,0); for(int b=0;b<n;b++)d[b]+=v*s[b]; } }
            else { cd*d=&A4(R,x->a,qo,off[go]+gp,0); const cd*s=&A4(src,x->c,qs,off[g]+s_,0); for(int b=0;b<n;b++)d[b]+=v*s[b]; } } } } }
      memset(S,0,SZ*sizeof(cd));
      for(int a=0;a<n;a++)for(int q=0;q<NQ;q++)for(int g=0;g<5;g++)for(int i=0;i<cnt[4-g];i++)for(int j=0;j<cnt[4-g];j++){ int r=tgt[i][j]; if(r<0||deg[i]+deg[j]>4-g)continue; cd*d=&A4(S,a,q,off[g]+r,0); const cd*s=&A4(R,a,q,off[g]+j,0); double w=D[i]; for(int b=0;b<n;b++)d[b]+=w*s[b]; }
      for(int q=0;q<NQ;q++){ cd tr=0; for(int a=0;a<n;a++)tr+=A4(S,a,q,off[4],a); out[2*q]+=wk[ik]*sg/st*creal(tr); out[2*q+1]+=wk[ik]*sg/st*cimag(tr); }
      sg=-sg; } }
  free(t);free(S);free(R);free(K); return nt; }
