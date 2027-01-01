// Double description method, exact 64-bit integers with overflow checks, combinatorial adjacency test.
// usage: dd in.txt out.txt nthreads      (dimension D: 26 for the tight cone; compile with -DD=25 for the local cones of adjacency_check.py)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#ifndef D
#define D 26
#endif
#define MAXM 96
typedef struct { int32_t x[D]; uint64_t z[2]; int64_t s; } Ray;
static int d,m,NT; static int64_t H[MAXM][D]; static int used[MAXM];
static Ray *R; static long nR,capR;
static int64_t dot(const int64_t*h,const int32_t*x){ __int128 t=0; for(int i=0;i<D;i++) t+=(__int128)h[i]*x[i]; if(t>INT64_MAX||t<INT64_MIN){fprintf(stderr,"overflow\n");exit(2);} return (int64_t)t; }
static int64_t g64(int64_t a,int64_t b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int64_t t=a%b;a=b;b=t;} return a; }
static long *P,*Nn,nP,nN; static int dimcur;
static pthread_mutex_t mu=PTHREAD_MUTEX_INITIALIZER; static long nextp;
static Ray *New; static long nNew,capNew; static int curh; static long cand_total;
static uint64_t (*Z)[2]; // zero sets of all current rays
static void addnew(const Ray*r){ pthread_mutex_lock(&mu); if(nNew==capNew){capNew=capNew?capNew*2:1<<16; New=realloc(New,capNew*sizeof(Ray)); if(!New){fprintf(stderr,"oom\n");exit(3);}} New[nNew++]=*r; pthread_mutex_unlock(&mu); }
static void* work(void*a){ (void)a; long cand=0;
  for(;;){ long i0; pthread_mutex_lock(&mu); i0=nextp; nextp+=16; pthread_mutex_unlock(&mu); if(i0>=nP) break; long i1=i0+16<nP?i0+16:nP;
    for(long ip=i0;ip<i1;ip++){ const Ray*p=&R[P[ip]]; long last=0;
      for(long in=0;in<nN;in++){ const Ray*n=&R[Nn[in]]; uint64_t c0=p->z[0]&n->z[0], c1=p->z[1]&n->z[1];
        if(__builtin_popcountll(c0)+__builtin_popcountll(c1)<dimcur-2) continue; cand++;
        // combinatorial adjacency: no third ray contains the common zero set
        int adj=1; if((Z[last][0]&c0)==c0&&(Z[last][1]&c1)==c1&&last!=P[ip]&&last!=Nn[in]) adj=0;
        if(adj) for(long k=0;k<nR;k++){ if((Z[k][0]&c0)==c0 && (Z[k][1]&c1)==c1 && k!=P[ip] && k!=Nn[in]){adj=0;last=k;break;} }
        if(!adj) continue;
        Ray q; int64_t sp=p->s, sn=-n->s, g=g64(sp,sn); sp/=g; sn/=g; int64_t t[D]; int64_t gg=0;
        for(int c=0;c<D;c++){ __int128 v=(__int128)sn*p->x[c]+(__int128)sp*n->x[c]; if(v>INT64_MAX||v<INT64_MIN){fprintf(stderr,"ovf\n");exit(2);} t[c]=(int64_t)v; gg=g64(gg,t[c]); }
        for(int c=0;c<D;c++){ int64_t v=t[c]/gg; if(v>INT32_MAX||v<INT32_MIN){fprintf(stderr,"ovf32\n");exit(2);} q.x[c]=(int32_t)v; }
        q.z[0]=c0; q.z[1]=c1; q.z[curh>>6]|=1ULL<<(curh&63); q.s=0; addnew(&q);
      } } }
  pthread_mutex_lock(&mu); cand_total+=cand; pthread_mutex_unlock(&mu); return 0; }
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"r"); NT=atoi(argv[3]); if(fscanf(f,"%d %d",&d,&m)!=2||d!=D) return 1;
  for(int i=0;i<m;i++) for(int j=0;j<D;j++) if(fscanf(f,"%ld",&H[i][j])!=1) return 1;
  capR=1<<20; R=malloc(capR*sizeof(Ray)); nR=D;
  for(int j=0;j<D;j++){ for(int c=0;c<D;c++) if(fscanf(f,"%d",&R[j].x[c])!=1) return 1; R[j].z[0]=R[j].z[1]=0; for(int i=0;i<D;i++){ int64_t v=dot(H[i],R[j].x); if(v<0){fprintf(stderr,"bad init\n");return 1;} if(v==0) R[j].z[i>>6]|=1ULL<<(i&63);} }
  fclose(f); for(int i=0;i<D;i++) used[i]=1; dimcur=D;
  for(int step=D;step<m;step++){
    // dynamic order: choose unused inequality minimising (#positive * #negative)
    int best=-1; double bc=0; for(int i=0;i<m;i++) if(!used[i]){ long a=0,b=0; for(long k=0;k<nR;k++){ int64_t v=dot(H[i],R[k].x); if(v>0)a++; else if(v<0)b++; } double c=(double)a*(double)b; if(best<0||c<bc){best=i;bc=c;} }
    curh=best; used[best]=1; P=realloc(P,nR*sizeof(long)); Nn=realloc(Nn,nR*sizeof(long)); nP=nN=0;
    for(long k=0;k<nR;k++){ R[k].s=dot(H[best],R[k].x); if(R[k].s>0)P[nP++]=k; else if(R[k].s<0)Nn[nN++]=k; else R[k].z[best>>6]|=1ULL<<(best&63); }
    Z=realloc(Z,nR*sizeof(*Z)); for(long k=0;k<nR;k++){Z[k][0]=R[k].z[0];Z[k][1]=R[k].z[1];}
    nNew=0; nextp=0; cand_total=0; pthread_t th[64]; for(int t=0;t<NT;t++) pthread_create(&th[t],0,work,0); for(int t=0;t<NT;t++) pthread_join(th[t],0);
    long w=0; for(long k=0;k<nR;k++) if(R[k].s>=0) R[w++]=R[k]; if(w+nNew>capR){capR=(w+nNew)*2; R=realloc(R,capR*sizeof(Ray));}
    memcpy(R+w,New,nNew*sizeof(Ray)); nR=w+nNew; fprintf(stderr,"step %d ineq %d pos %ld neg %ld new %ld total %ld cand %ld\n",step,best,nP,nN,nNew,nR,cand_total);
  }
  f=fopen(argv[2],"w"); for(long k=0;k<nR;k++){ for(int c=0;c<D;c++) fprintf(f,"%d%c",R[k].x[c],c==D-1?'\n':' ');} fclose(f); fprintf(stderr,"DONE rays %ld\n",nR); return 0; }
