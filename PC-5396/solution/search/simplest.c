/* For each orbit representative and each inequality  sum_T c_T x(T) >= 0  (T subset of n0 formal variables) search ALL substitutions
   (formal variable i -> nonempty subset S_i of {1..5}, overlaps allowed) and report the simplest violated instance: minimal sum|S_i|, then most
   negative value, then first in enumeration order.   value = sum_T c_T h(union of S_i, i in T).
   (Contractions h(K u .)-h(K) give nothing new: the coefficients c_T of all inequalities used have sum 0, so the contracted instance equals the
   instance with the sets S_i u K.)
   input file: number of orbits, then lines  id h[0..31] (bitmask order);  argv[2..]: inequality files "n0 nterms (mask coef)*"
   output: id, then for each inequality: minimum over all instances, value and S_1..S_n0 of the simplest violated instance (0 if there is none). */
#include <stdio.h>
#include <string.h>
static int h[32],n0,nt,M[64],C[64],S[6],U[64],best[8],bcost,bval,mn;
static void leaf(int cost){ int v=0; for(int t=0;t<nt;t++) v+=C[t]*h[U[M[t]]]; if(v<mn) mn=v;
  if(v<0&&(cost<bcost||(cost==bcost&&v<bval))){bcost=cost;bval=v;for(int i=0;i<n0;i++)best[i]=S[i];} }
static void rec(int i,int cost){ if(i==n0){leaf(cost);return;}
  for(int s=1;s<32;s++){ S[i]=s; int b=1<<i; for(int m=0;m<b;m++) U[m|b]=U[m]|s; rec(i+1,cost+__builtin_popcount(s)); } }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); int n; if(!f||fscanf(f,"%d",&n)!=1) return 1;
 for(int o=0;o<n;o++){ int id; if(fscanf(f,"%d",&id)!=1) return 1; for(int m=0;m<32;m++) if(fscanf(f,"%d",&h[m])!=1) return 1; printf("%d",id);
  for(int q=2;q<c;q++){ FILE*e=fopen(v[q],"r"); int sum=0; if(!e||fscanf(e,"%d %d",&n0,&nt)!=2||nt>64) return 1; for(int t=0;t<nt;t++){ if(fscanf(e,"%d %d",&M[t],&C[t])!=2) return 1; sum+=C[t]; } fclose(e); if(sum) return 2;
   bcost=1000;bval=0;mn=0;memset(best,0,sizeof best); U[0]=0; rec(0,0); printf(" %d %d",mn,bval); for(int i=0;i<n0;i++) printf(" %d",best[i]); }
  printf("\n"); fflush(stdout); }
 return 0; }
