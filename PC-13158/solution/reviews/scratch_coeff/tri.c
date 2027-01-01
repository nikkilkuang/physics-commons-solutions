// third-order level sums in quad precision. F(a,b)=sum F[i][j] a^i b^j ; order A,B,C: a=zB/zA, b=zC/zB (twisted: square roots)
#include <stdlib.h>
#include <string.h>
typedef __float128 Q;
static long n; static int mode, step; static int ch[3];
static Q q,c11,c2,b12,al[3]; static Q bgJ[3],bgK[3],P;
typedef struct {Q c[8]; int deg; int k;} RF;
static RF Jo,Ji,Ko,Ki,C11,C21,C12,C22;
static Q* A(void){return (Q*)malloc(sizeof(Q)*n*n);}
static RF rf(int k,int deg,const double*c){RF r; memset(&r,0,sizeof r); r.k=k;r.deg=deg; for(int i=0;i<=deg;i++) r.c[i]=(Q)c[i]; return r;}
static int var(int i,int j){ if(i>j){int t=i;i=j;j=t;} if(i==0&&j==1) return 0; if(i==1&&j==2) return 1; return 2;}
// dst += coef * src * num(r)/(1-r^step)^k
static void addmul(Q*dst,Q coef,const Q*src,int v,const RF*f){
  Q*t=(Q*)calloc(n*n,sizeof(Q)); long di=(v==0||v==2), dj=(v==1||v==2);
  for(int d=0;d<=f->deg;d++) if(f->c[d]!=0){ Q c=f->c[d]; 
    for(long i=d*di;i<n;i++) for(long j=d*dj;j<n;j++) t[i*n+j]+=c*src[(i-d*di)*n+(j-d*dj)]; }
  long si=step*di,sj=step*dj;
  for(int k=0;k<f->k;k++) for(long i=si;i<n;i++) for(long j=sj;j<n;j++) t[i*n+j]+=t[(i-si)*n+(j-sj)];
  for(long i=0;i<n*n;i++) dst[i]+=coef*t[i];
  free(t);
}
static Q* scal(Q c,const Q*s){Q*d=A(); for(long i=0;i<n*n;i++) d[i]=c*s[i]; return d;}
static void axpy(Q*d,Q c,const Q*s){for(long i=0;i<n*n;i++) d[i]+=c*s[i];}
static Q* J(const Q*F,int i){Q*d=scal(bgJ[i],F); for(int j=0;j<3;j++) if(j!=i) addmul(d,q*ch[j],F,var(i,j),i<j?&Jo:&Ji); return d;}
static Q* K(const Q*F,int i){Q*d=scal(bgK[i],F); for(int j=0;j<3;j++) if(j!=i) addmul(d,q*ch[j],F,var(i,j),i<j?&Ko:&Ki); return d;}
static Q* E(const Q*F,int i){Q*k=K(F,i),*j=J(F,i),*jj=J(j,i); Q*d=scal(c2*P-b12,F); axpy(d,c11*ch[i],k); axpy(d,c2,jj); free(k);free(j);free(jj); return d;}
static void con2(Q*d,const Q*X,int i,int j){ // i<j, i outer
  int v=var(i,j); Q*Jjx=J(X,j),*Jix=J(X,i),*JJ=J(Jjx,i); Q*c=(Q*)calloc(n*n,sizeof(Q));
  addmul(d,c11*c11*ch[i]*ch[j],X,v,&C22); addmul(d,2*c11*c2*ch[i],Jjx,v,&C21); addmul(d,2*c11*c2*ch[j],Jix,v,&C12);
  addmul(d,4*c2*c2,JJ,v,&C11); addmul(c,1,X,v,&C11); addmul(d,2*c2*c2,c,v,&C11);
  free(Jjx);free(Jix);free(JJ);free(c);}
static Q* leg(const Q*X,int i,int j){ // <l_i delta_j> X
  Q*d=(Q*)calloc(n*n,sizeof(Q)); int v=var(i,j); addmul(d,c11*ch[i],X,v,i<j?&C21:&C12); Q*jx=J(X,i); addmul(d,2*c2,jx,v,&C11); free(jx); return d;}
static Q* F[8]; 
void setup(int mode_,long n_,const int*c,int m_in,const double*par){
  mode=mode_; n=n_; for(int i=0;i<3;i++) ch[i]=c[i];
  Q p[8]; for(int i=0;i<8;i++) p[i]=(Q)par[3*i]+(Q)par[3*i+1]+(Q)par[3*i+2];
  Q x=p[0]; q=p[1]; c11=p[2]; c2=p[3]; b12=p[4];
  al[0]=x*(ch[0]*ch[1]); al[1]=x*(ch[1]*ch[2]); al[2]=x*(ch[0]*ch[2]);
  if(mode==0){ step=1; 
    Jo=rf(1,0,(double[]){1}); Ji=rf(1,1,(double[]){0,-1}); Ko=rf(2,0,(double[]){-1}); Ki=rf(2,2,(double[]){0,0,-1});
    C11=rf(2,1,(double[]){0,1}); C21=rf(3,1,(double[]){0,-2}); C12=rf(3,2,(double[]){0,0,2}); C22=rf(4,2,(double[]){0,0,-6});
    for(int i=0;i<3;i++){bgJ[i]=q*m_in; bgK[i]=-q*m_in;} P=0;
  } else { step=2;
    Jo=rf(1,1,(double[]){0,1}); Ji=rf(1,1,(double[]){0,-1}); Ko=rf(2,3,(double[]){0,-1.5,0,0.5}); Ki=rf(2,3,(double[]){0,0.5,0,-1.5});
    C11=rf(2,3,(double[]){0,.5,0,.5}); C21=rf(3,5,(double[]){0,-.75,0,-1.5,0,.25}); C12=rf(3,5,(double[]){0,-.25,0,1.5,0,.75});
    C22=rf(4,7,(double[]){0,.375,0,-3.375,0,-3.375,0,.375});
    for(int i=0;i<3;i++){bgJ[i]=-q*ch[i]/2; bgK[i]=3*q*ch[i]/8;} P=(Q)0.125; }
  for(int s=0;s<8;s++) F[s]=0;
  // base function by recursion
  Q*G=(Q*)calloc(n*n,sizeof(Q)); F[0]=G;
#define g(i,j) (((i)<0||(j)<0)?(Q)0:G[(i)*n+(j)])
  G[0]=1; Q a0=al[0],be=al[1],ga=al[2];
  if(mode==0){
    for(long j=0;j+1<n;j++) G[j+1]=G[j]*((Q)j-be)/(j+1);
    for(long i=0;i+1<n;i++) for(long j=0;j<n;j++)
      G[(i+1)*n+j]=(((Q)i-a0)*g(i,j)+((Q)i-ga)*g(i,j-1)-((Q)(i-1)-a0-ga)*g(i-1,j-1))/(i+1);
  } else {
    for(long j=0;j+1<n;j++) G[j+1]=(-2*be*G[j]+(j>=1?(j-1)*G[j-1]:(Q)0))/(j+1);
    for(long i=0;i+1<n;i++) for(long j=0;j<n;j++)
      G[(i+1)*n+j]=((i-1)*g(i-1,j)+(i-1)*g(i-1,j-2)-(i-3)*g(i-3,j-2)-2*a0*g(i,j)+2*a0*g(i-2,j-2)-2*ga*g(i,j-1)+2*ga*g(i-2,j-1))/(i+1);
  }
}
void build(int mask){ // builds F[s] for all subsets s of mask
  for(int i=0;i<3;i++) if(mask>>i&1) F[1<<i]=E(F[0],i);
  for(int i=0;i<3;i++) for(int j=i+1;j<3;j++) if((mask>>i&1)&&(mask>>j&1)){ Q*d=E(F[1<<j],i); con2(d,F[0],i,j); F[(1<<i)|(1<<j)]=d; }
  if(mask==7){ Q*d=E(F[6],0); con2(d,F[4],0,1); con2(d,F[2],0,2);  con2(d,F[1],1,2); 
    // E1 F23 = E1E2E3 + E1 Con23 ; so remove the double counting of Con23 E1 added just above
    Q*tmp=(Q*)calloc(n*n,sizeof(Q)); con2(tmp,F[1],1,2); axpy(d,-1,tmp); free(tmp);
    for(int j=0;j<3;j++){int i=(j+1)%3,k=(j+2)%3; Q*t=leg(F[0],i,j); Q*u=leg(t,k,j); axpy(d,2*c2,u); free(t);free(u);}
    Q*t=(Q*)calloc(n*n,sizeof(Q)),*u=(Q*)calloc(n*n,sizeof(Q)); addmul(t,1,F[0],var(0,1),&C11); addmul(u,1,t,var(1,2),&C11); addmul(d,8*c2*c2*c2,u,var(0,2),&C11); free(t);free(u);
    F[7]=d; }
}
void get(int s,long i,long j,double*o){Q v=F[s][i*n+j]; o[0]=(double)v; v-=o[0]; o[1]=(double)v; v-=o[1]; o[2]=(double)v;}
// table over eps1 x eps2 : sum w1[e1][i] F_s F_t w2[e2][j]
void table(int s,int t,int ne1,const double*w1,int ne2,const double*w2,double*out){
  Q*v=(Q*)malloc(sizeof(Q)*n); Q*W2=(Q*)malloc(sizeof(Q)*n*ne2); for(long i=0;i<n*ne2;i++) W2[i]=(Q)w2[2*i]+(Q)w2[2*i+1];
  Q*X=(Q*)malloc(sizeof(Q)*n*n); for(long i=0;i<n*n;i++) X[i]=F[s][i]*F[t][i];
  for(int e=0;e<ne1;e++){ for(long j=0;j<n;j++) v[j]=0;
    for(long i=0;i<n;i++){ Q w=(Q)w1[2*(e*n+i)]+(Q)w1[2*(e*n+i)+1]; if(w==0) continue; for(long j=0;j<n;j++) v[j]+=w*X[i*n+j]; }
    for(int f=0;f<ne2;f++){ Q r=0; for(long j=0;j<n;j++) r+=v[j]*W2[f*n+j]; double*o=out+3*(e*ne2+f); o[0]=(double)r; r-=o[0]; o[1]=(double)r; r-=o[1]; o[2]=(double)r; } }
  free(v);free(W2);free(X);
}
void clear(void){for(int s=0;s<8;s++) if(F[s]){free(F[s]);F[s]=0;}}
