// quad-precision version of disc.py: arrays of coefficients of t1^(j-JO) s^(l-LO)
#include <stdlib.h>
#include <string.h>
typedef __float128 Q;
static long nj,nl; static Q*Y=0; static Q*S[4]={0,0,0,0};
#define JO 8
#define LO 6
static Q q3(const double*p){return (Q)p[0]+(Q)p[1]+(Q)p[2];}
void qinit(long a,long b){nj=a;nl=b; free(Y); Y=(Q*)calloc(nj*nl,sizeof(Q)); for(int i=0;i<4;i++){free(S[i]);S[i]=(Q*)malloc(sizeof(Q)*nj*nl);} }
static void binom(Q al,long n,Q*c){c[0]=1; for(long i=0;i+1<n;i++) c[i+1]=c[i]*((Q)i-al)/(i+1);}
void qarr(int slot,int nm,const int*abm,const double*v,const double*al3){
  Q al=q3(al3); Q*A=S[slot]; memset(A,0,sizeof(Q)*nj*nl); long nk=nj/2+1;
  Q*X=(Q*)malloc(sizeof(Q)*nk*nl),*cs=(Q*)malloc(sizeof(Q)*nl),*ct=(Q*)malloc(sizeof(Q)*nk);
  for(int m=-40;m<=40;m++){ int any=0; for(int i=0;i<nm;i++) if(abm[3*i+2]==m) any=1; if(!any) continue;
    binom(al+m,nl,cs); binom(-al-m,nk,ct); memset(X,0,sizeof(Q)*nk*nl);
    for(long k=0;k<nk&&k<nl;k++) for(long l=k;l<nl;l++) X[k*nl+l]=ct[k]*cs[l-k];
    for(long k=1;k<nk;k++) for(long l=0;l<nl;l++) X[k*nl+l]+=X[(k-1)*nl+l];
    for(long k=1;k<nk;k++) for(long l=2;l<nl;l++) X[k*nl+l]+=X[(k-1)*nl+l-2];
    for(int i=0;i<nm;i++) if(abm[3*i+2]==m){ Q c=q3(v+3*i); long j0=abm[3*i]+abm[3*i+1]+m+JO,l0=abm[3*i+1]+LO; if(j0<0||l0<0) abort();
      for(long k=0;j0+2*k<nj;k++){ Q*d=A+(j0+2*k)*nl+l0; const Q*x=X+k*nl; for(long l=0;l<nl-l0;l++) d[l]+=c*x[l]; } } }
  free(X);free(cs);free(ct);
}
void qacc(int s,int t,const double*pref,const double*dj,const double*dl){
  Q p=q3(pref); for(long j=0;j<nj;j++){ Q a=p*((Q)dj[2*j]+(Q)dj[2*j+1]); if(a==0) continue; for(long l=0;l<nl;l++){ Q b=S[s][j*nl+l]*S[t][j*nl+l]; if(b!=0) Y[j*nl+l]+=a*b*((Q)dl[2*l]+(Q)dl[2*l+1]); } } }
void qsum(int ne,const double*pj,const double*pl,double*out){
  Q*v=(Q*)malloc(sizeof(Q)*nl),*w=(Q*)malloc(sizeof(Q)*nl);
  for(int e=0;e<ne;e++){ Q r=0; for(long l=0;l<nl;l++) w[l]=(Q)pl[2*(e*nl+l)]+(Q)pl[2*(e*nl+l)+1];
    for(long j=0;j<nj;j++){ Q a=(Q)pj[2*(e*nj+j)]+(Q)pj[2*(e*nj+j)+1]; if(a==0) continue; Q z=0; for(long l=0;l<nl;l++) if(w[l]!=0) z+=Y[j*nl+l]*w[l]; r+=a*z; }
    out[3*e]=(double)r; r-=out[3*e]; out[3*e+1]=(double)r; r-=out[3*e+1]; out[3*e+2]=(double)r; }
  free(v);free(w);
}
