/* Used by compare_published.py.  Input: h as 32 integers (index = subset mask); for mode "6" also one inequality sum_k c_k h(union of the groups in M_k) >= 0:
   number of terms, then pairs c_k M_k (M_k = mask over 6 variables).  Output: minimum over all groupings and a grouping that attains it (6 or 13 masks).
   A group may be replaced by its closure in h (h of a union does not change), so the groups run over the closed sets of h only.
   Mode "13": the inequality (S).  For every closed set K the groups A,B,p,s,t,u run over closed subsets of K and L=ABpstu is replaced by K.  For K = closure of L this is
   the value of the instance, so the result is a lower bound of all values; the caller recomputes the value of the reported instance, which shows that the bound is attained.
   Mode "brute" (control of mode "13"): h must depend on the labels 1 and 2 only; minimum of (S), written out as printed, over all 4^13 choices of the 13 groups as subsets of {1,2}. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int16_t I; static int h[32],F[32],nf;
static void six(void){ int n,c[64],m[64]; if(scanf("%d",&n)!=1) exit(1); for(int k=0;k<n;k++) if(scanf("%d %d",&c[k],&m[k])!=2) exit(1);
 int best=1<<20,arg[6]={0},g[6],used=0; for(int k=0;k<n;k++) used|=m[k]; int top=used>>5&1?nf:1;                     /* an inequality without the sixth variable needs only one value for it */
 int i[5]; for(i[0]=0;i[0]<nf;i[0]++)for(i[1]=0;i[1]<nf;i[1]++)for(i[2]=0;i[2]<nf;i[2]++)for(i[3]=0;i[3]<nf;i[3]++)for(i[4]=0;i[4]<nf;i[4]++){ int un[32]; un[0]=0;
  for(int a=0;a<5;a++){ g[a]=F[i[a]]; for(int b=0;b<1<<a;b++) un[b|1<<a]=un[b]|g[a]; }
  int base=0,ns=0,cs[64],us[64]; for(int k=0;k<n;k++){ if(m[k]>>5&1){ cs[ns]=c[k]; us[ns++]=un[m[k]&31]; } else base+=c[k]*h[un[m[k]]]; }
  for(int s=0;s<top;s++){ int v=base; for(int k=0;k<ns;k++) v+=cs[k]*h[us[k]|F[s]]; if(v<best){ best=v; memcpy(arg,g,sizeof g); arg[5]=F[s]; } } }
 printf("%d",best); for(int a=0;a<6;a++) printf(" %d",arg[a]); printf("\n"); }
static I fs[32][32][32],ft[32][32][32],fu[32][32][32],fA[32][32][32][32],fB[32][32][32][32],fp[32][32][32][32]; static int8_t as[32][32][32],at[32][32][32],au[32][32][32],aA[32][32][32][32],aB[32][32][32][32],ap[32][32][32][32];
static void thirteen(void){ int best=1<<20,arg[13]={0};
 for(int kl=0;kl<nf;kl++){ int K=F[kl];
  for(int x=0;x<nf;x++)for(int y=0;y<nf;y++)for(int z=0;z<nf;z++){ int X=F[x],Y=F[y],Z=F[z],m1=1<<14,m2=1<<14,m3=1<<14;
   for(int s=0;s<nf;s++){ int S=F[s],v; if(S&~K) continue;
    v=h[X|Y|S]+h[Z|X|S]-h[S]; if(v<m1){m1=v;as[x][y][z]=s;}  if(v<m2){m2=v;at[x][y][z]=s;}      /* s: (x,y,z)=(c,C,o)  h(cCs)+h(ocs)-h(s) ;  t: (c,q,a)  h(cqt)+h(act)-h(t) */
    v=h[X|Z|S]+h[Y|X|S]-h[S]; if(v<m3){m3=v;au[x][y][z]=s;} }                                   /* u: (c,b,r)  h(cru)+h(bcu)-h(u) */
   fs[x][y][z]=m1; ft[x][y][z]=m2; fu[x][y][z]=m3; }
  for(int x=0;x<nf;x++)for(int y=0;y<nf;y++)for(int z=0;z<nf;z++)for(int w=0;w<nf;w++){ int X=F[x],Y=F[y],Z=F[z],W=F[w],m1=1<<14,m2=1<<14,m3=1<<14;
   for(int s=0;s<nf;s++){ int S=F[s],v; if(S&~K) continue;
    v=h[X|Y|S]+h[Z|W|S]-h[S]; if(v<m1){m1=v;aA[x][y][z][w]=s;}                                  /* A: (C,q,o,a)  h(CqA)+h(oaA)-h(A) */
    v=h[X|W|S]+h[Y|Z|S]-h[S]; if(v<m2){m2=v;aB[x][y][z][w]=s;}                                  /* B: (C,o,b,r)  h(CrB)+h(obB)-h(B) */
    v=h[Y|Z|S]-h[S|X|W];      if(v<m3){m3=v;ap[x][y][z][w]=s;} }                                /* p: (q,a,b,r)  h(abp)-h(pqr) */
   fA[x][y][z][w]=m1; fB[x][y][z][w]=m2; fp[x][y][z][w]=m3; }
  for(int c=0;c<nf;c++)for(int C=0;C<nf;C++)for(int o=0;o<nf;o++){ int b1=3*fs[c][C][o]-2*h[F[c]]-7*h[F[c]|K]-2*h[F[C]|K]-2*h[F[o]]+11*h[K]; I hr[32]; for(int r=0;r<nf;r++) hr[r]=h[F[c]|F[C]|F[r]];
   for(int q=0;q<nf;q++)for(int a=0;a<nf;a++){ int b3=b1-4*h[F[c]|F[C]|F[q]]-h[F[q]|K]+3*ft[c][q][a]+3*fA[C][q][o][a]-h[F[a]]-h[F[a]|K];
    for(int b=0;b<nf;b++){ const I*u=fu[c][b],*B=fB[C][o][b],*p=fp[q][a][b]; int b4=b3-h[F[a]|F[b]],m=1<<14; for(int r=0;r<nf;r++){ int v=u[r]+B[r]+p[r]-hr[r]; if(v<m) m=v; }
     if(b4+m<best){ int r=0; best=b4+m; while(u[r]+B[r]+p[r]-hr[r]!=m) r++;
      int g[13]={F[aA[C][q][o][a]],F[aB[C][o][b][r]],F[C],F[a],F[b],F[c],F[o],F[ap[q][a][b][r]],F[q],F[r],F[as[c][C][o]],F[at[c][q][a]],F[au[c][b][r]]}; memcpy(arg,g,sizeof g); } } } } }
 printf("%d",best); for(int a=0;a<13;a++) printf(" %d",arg[a]); printf("\n"); }
static void brute(void){ int best=1<<20; for(long z=0;z<1L<<26;z++){ int A=z&3,B=z>>2&3,C=z>>4&3,a=z>>6&3,b=z>>8&3,c=z>>10&3,o=z>>12&3,p=z>>14&3,q=z>>16&3,r=z>>18&3,s=z>>20&3,t=z>>22&3,u=z>>24&3,L=A|B|p|s|t|u;
  int right=3*(h[c|C|s]+h[o|c|s]-h[s])+3*(h[c|q|t]+h[a|c|t]-h[t])+3*(h[C|q|A]+h[o|a|A]-h[A])+(h[c|r|u]+h[b|c|u]-h[u])+(h[C|r|B]+h[o|b|B]-h[B]);
  int left=2*(h[c]+h[c|L]-h[L])+2*(h[o]+h[C|L]-h[L])+(h[a]+h[q|L]-h[L])+(h[p|q|r]+h[a|L]-h[L]-h[a|b|p]+h[a|b])+4*(h[c|C|q]+h[c|L]-h[L])+(h[c|C|r]+h[c|L]-h[L]);
  if(right-left<best) best=right-left; } printf("%d\n",best); }
int main(int n,char**v){ for(int x=0;x<32;x++) if(scanf("%d",&h[x])!=1) return 1;
 for(int x=0;x<32;x++){ int closed=1; for(int i=0;i<5;i++) if(!(x>>i&1)&&h[x|1<<i]==h[x]) closed=0; if(closed) F[nf++]=x; }
 if(n>1&&!strcmp(v[1],"13")) thirteen(); else if(n>1&&!strcmp(v[1],"brute")) brute(); else six(); return 0; }
