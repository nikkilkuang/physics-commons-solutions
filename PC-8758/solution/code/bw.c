// memory bandwidth and scheduling probe: T threads, each streaming over its own buffer
#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <time.h>
#include <immintrin.h>
static size_t N; static int T, REP; static pthread_barrier_t B;
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static double tr,tu;
static void*w(void*a){long id=(long)a; char*p=aligned_alloc(4096,N); for(size_t i=0;i<N;i+=64)_mm512_store_si512((void*)(p+i),_mm512_set1_epi64(i));
 pthread_barrier_wait(&B); double t=now(); __m512i s=_mm512_setzero_si512();
 for(int r=0;r<REP;r++)for(size_t i=0;i<N;i+=128){s=_mm512_xor_si512(s,_mm512_load_si512((void*)(p+i)));s=_mm512_xor_si512(s,_mm512_load_si512((void*)(p+i+64)));}
 pthread_barrier_wait(&B); if(id==0)tr=now()-t; volatile long long z=_mm512_reduce_add_epi64(s);(void)z;
 pthread_barrier_wait(&B); t=now();
 for(int r=0;r<REP;r++)for(size_t i=0;i<N;i+=64){__m512i v=_mm512_load_si512((void*)(p+i));_mm512_store_si512((void*)(p+i),_mm512_add_epi64(v,v));}
 pthread_barrier_wait(&B); if(id==0)tu=now()-t; free(p); return 0;}
int main(int c,char**v){T=atoi(v[1]);N=(size_t)atol(v[2])<<20;REP=atoi(v[3]);pthread_barrier_init(&B,0,T);pthread_t h[256];
 for(long i=0;i<T;i++)pthread_create(h+i,0,w,(void*)i);for(int i=0;i<T;i++)pthread_join(h[i],0);
 double g=(double)N*T*REP/1e9; printf("T=%d buf=%zuMB read %.1f GB/s  update(r+w) %.1f GB/s traffic\n",T,N>>20,g/tr,2*g/tu);}
