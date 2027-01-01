#!/usr/bin/env python3
"""derive rsos_tilt.c from rsos.c: adds -tilt U1,U2,.. (winding numbers, multiples of 4 for m<=1, of 8 for m>=2) and -vel (write only the absolute reference heights
of all replicas every -every sweeps: mean growth velocity of a tilted surface). The dynamics is untouched: local rules only see heights mod 4 (mod 8), and the winding is conserved."""
s=open('./src/rsos.c').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep('int main(int argc,char**argv){','''static int Ut[D],TILT=0,VEL=0;
static void set_tilt(void){ int x[D]; memset(x,0,sizeof(x)); // initial surface h = sum_j g_j(x_j), g_j(L)=U_j
  for(int j=0;j<D;j++){int mm=(MM==0||MM==1)?1:MM,pm=(MM<=1)?4:8; if(Ut[j]%pm||abs(Ut[j])>mm*L)die("bad winding number");}
  for(long row=0;row<nrow;row++){ int par=0;for(int j=1;j<D;j++)par+=x[j]; par&=1;
    for(int x1=0;x1<l[0];x1++){ uint64_t b[NP][8]; memset(b,0,sizeof(b)); x[0]=x1; int sp=(par+x1)&1;
      for(int a=0;a<512;a++){ int h=0; for(int j=0;j<D;j++){ long X=node(a,j)*l[j]+x[j]; h+= MM==0 ? (int)(2*((X*(L+Ut[j]))/(2L*L))-X) : (int)((X*Ut[j]+4L*L*L)/L-4L*L); }
        unsigned c; 
#if MM==0
        c=(unsigned)(((h-sp)>>1)&1);
#elif MM==1
        {int q4=h&3; c=(q4==1||q4==2)|((q4>=2)<<1);}
#else
        c=h&7;
#endif
        for(int p=0;p<NH;p++)if((c>>p)&1)b[p][a>>6]|=1ull<<(a&63); }
      V*w=(V*)sitep(row,x1,par); for(int p=0;p<NP;p++)w[p]=_mm512_loadu_si512(b[p]); }
    for(int j=1;j<D;j++){if(++x[j]<l[j])break;x[j]=0;} }
  for(int p=0;p<NP;p++)_mm512_storeu_si512(pv[p],A[0][p]); }
int main(int argc,char**argv){''')
rep('else if(!strcmp(a,"-check"))check_closure=1;','else if(!strcmp(a,"-check"))check_closure=1; else if(!strcmp(a,"-vel"))VEL=1; else if(!strcmp(a,"-tilt")){int j=0;TILT=1;for(char*p=strtok(v,",");p&&j<D;p=strtok(0,","))Ut[j++]=atoi(p);i++;}')
rep('run(3,0); memset(pv,0,sizeof(pv));','run(3,0); memset(pv,0,sizeof(pv)); if(TILT)set_tilt();')
rep('double t0=now(); long t=0; if(nburn>0){run(1,nburn);t+=nburn;}','''double t0=now(); long t=0; if(nburn>0){run(1,nburn);t+=nburn;}
  if(VEL){ FILE*g=fopen(out,"w"); fprintf(g,"# D=%d MM=%d PM=%d Q=%d L=%d R=%d burn=%ld every=%d seed=%llu tilt=",D,MM,PM,QF,L,R,nburn,every,(unsigned long long)seed); for(int j=0;j<D;j++)fprintf(g,"%s%d",j?",":"",Ut[j]); fprintf(g,"\\n");
    for(long m=0;m<=nmeas;m++){ if(m){run(1,every);t+=every;} fprintf(g,"%ld",t); for(int k=0;k<R;k++)fprintf(g," %lld",Habs[k]); fprintf(g,"\\n"); if(now()-t0>tmax)break; } fclose(g); fprintf(stderr,"t=%ld wall %.1f\\n",t,now()-t0); if(T>1){cmd=0;pthread_barrier_wait(&bar);} exit(0); }''')
rep('FILE*fo=0; if(out){fo=fopen','FILE*fo=0; if(out&&!VEL){fo=fopen'); rep('if(M&3)die("M must be a multiple of 4");','if((M&3)&&!VEL)die("M must be a multiple of 4");') # block size irrelevant in velocity mode: allows L=6,10,14
open('./src/rsos_tilt.c','w').write(s)
