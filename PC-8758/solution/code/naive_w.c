// naive_w.c - RSOS (m=1) or single-step (m=0) growth with a two-state waiting time: every site carries a flag (slow/fast) redrawn at each growth event.
// fast sites are attempted with probability pf/64, slow ones with ps/64; after growth the new flag is slow with probability r/64. Even sublattice, then odd (one sweep).
// Output in the format of rd.py. usage: naive_w D m L pf ps r burn nmeas every seed out
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];static inline uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static int D,L; static long N; static int norb,orbn[512][8],n2max=8,K=2; static int*om; static double*ow,*ct,*sn;
static void orb(void){int W=2*K+1;long nm=K+1;for(int j=1;j<D;j++)nm*=W;om=malloc(nm*4);ow=calloc(512,8);for(long i=0;i<nm;i++){long r=i;int k[8],a[8]={0};for(int j=0;j<D-1;j++){k[j]=r%W-K;r/=W;}k[D-1]=r;int n2=0;for(int j=0;j<D;j++){n2+=k[j]*k[j];a[j]=abs(k[j]);}if(!n2||n2>n2max){om[i]=-1;continue;}for(int j=1;j<D;j++)for(int m=j;m>0&&a[m]>a[m-1];m--){int t=a[m];a[m]=a[m-1];a[m-1]=t;}int o=0;for(;o<norb;o++)if(!memcmp(orbn[o],a,32))break;if(o==norb)memcpy(orbn[norb++],a,32);om[i]=o;ow[o]+=k[D-1]>0?2:1;}ct=malloc(W*L*8);sn=malloc(W*L*8);for(int k=0;k<W;k++)for(int x=0;x<L;x++){double p=2*M_PI*(k-K)*x/L;ct[k*L+x]=cos(p);sn[k*L+x]=-sin(p);}}
static void dft(const float*B,double*P){int W=2*K+1;long bt=N/L,nk=K+1;float*re=calloc(nk*bt,4),*im=calloc(nk*bt,4);for(int x=0;x<L;x++)for(int k=0;k<=K;k++){float c=ct[(k+K)*L+x],q=sn[(k+K)*L+x];const float*b=B+x*bt;float*r=re+k*bt,*i=im+k*bt;for(long y=0;y<bt;y++){r[y]+=c*b[y];i[y]+=q*b[y];}}
  for(int j=D-2;j>=0;j--){long nb=bt/L;float*r2=calloc(nk*W*nb,4),*i2=calloc(nk*W*nb,4);for(long a=0;a<nk;a++)for(int k=0;k<W;k++){float*r=r2+(a*W+k)*nb,*i=i2+(a*W+k)*nb;for(int x=0;x<L;x++){float c=ct[k*L+x],q=sn[k*L+x];const float*p=re+a*bt+x*nb,*g=im+a*bt+x*nb;for(long y=0;y<nb;y++){r[y]+=c*p[y]-q*g[y];i[y]+=c*g[y]+q*p[y];}}}free(re);free(im);re=r2;im=i2;nk*=W;bt=nb;}
  for(int o=0;o<norb;o++)P[o]=0;for(long i=0;i<nk;i++)if(om[i]>=0)P[om[i]]+=((i/(nk/(K+1)))>0?2.0:1.0)*((double)re[i]*re[i]+(double)im[i]*im[i]);for(int o=0;o<norb;o++)P[o]/=ow[o]*(double)N*N;free(re);free(im);}
int main(int c,char**v){D=atoi(v[1]);int m=atoi(v[2]);L=atoi(v[3]);int pf=atoi(v[4]),ps=atoi(v[5]),pr=atoi(v[6]);long burn=atol(v[7]),nm=atol(v[8]);int ev=atoi(v[9]);uint64_t sd=strtoull(v[10],0,10);for(int i=0;i<4;i++){uint64_t z=(sd+=0x9e3779b97f4a7c15ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;s[i]=z^(z>>31);}
 N=1;for(int j=0;j<D;j++)N*=L;int*h=calloc(N,4);char*fl=calloc(N,1);int*nb=malloc(N*2*D*4);char*par=malloc(N);for(long i=0;i<N;i++){long r=i,st=1;int p=0;for(int j=0;j<D;j++){int x=r%L;r/=L;p+=x;nb[2*D*i+2*j]=i+((x+1)%L-x)*st;nb[2*D*i+2*j+1]=i+((x+L-1)%L-x)*st;st*=L;}par[i]=p&1;fl[i]=(nx()>>58)<(uint64_t)pr;}
 if(m==0)for(long i=0;i<N;i++)h[i]=par[i]; orb();float*B=malloc(N*4);double P[512];FILE*f=fopen(v[11],"wb");fprintf(f,"naive_w D=%d MM=%dw%d_%d_%d L=%d R=1 M=%d every=%d nav=1 burn=%ld seed=%s ncol=%d cols=t,h,w2,w3,w4",D,m,pf,ps,pr,L,L,ev,burn,v[10],5+norb);for(int o=0;o<norb;o++){fprintf(f,",P");for(int j=0;j<D;j++)fprintf(f,"%s%d",j?".":"",orbn[o][j]);}fprintf(f,"\n");
 for(long t=1;t<=burn+nm*ev;t++){for(int q=0;q<2;q++){uint64_t r=0;int left=0;for(long i=0;i<N;i++)if(par[i]==q){if(!left){r=nx();left=5;}int b=r&63,b2=(r>>6)&63;r>>=12;left--;if(ps<0){if(b>=pf||(fl[i]&&((t-1)%(-ps))))continue;}else if(b>=(fl[i]?ps:pf))continue;int ok=1;const int*n=nb+2*D*i;int hh=h[i];if(m){for(int j=0;j<2*D;j++)if(h[n[j]]<hh){ok=0;break;}}else for(int j=0;j<2*D;j++)if(h[n[j]]!=hh+1){ok=0;break;}if(ok){h[i]+=m?1:2;fl[i]=b2<pr;}}}
  if(t>burn&&(t-burn)%ev==0){double m1=0;for(long i=0;i<N;i++)m1+=h[i];m1/=N;double a2=0,a3=0,a4=0;for(long i=0;i<N;i++){double y=h[i]-m1;B[i]=y;a2+=y*y;a3+=y*y*y;a4+=y*y*y*y;}double o[5]={t,m1,a2/N,a3/N,a4/N};fwrite(o,8,5,f);dft(B,P);fwrite(P,8,norb,f);}}
 fclose(f);return 0;}
