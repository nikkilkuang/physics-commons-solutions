# makes rsos_dyn.c from rsos.c: additional on-the-fly time correlation functions of the complex low modes.
# option -dyn FILE: record of C_o(lag) = <Re h_n(t) h_n*(t-lag)> (mean over the modes of orbit o, the replicas and the times of one time block)
# options -na N (modes with |n|^2<=N), -nblk B (measurements per record), lags in units of -every from a fixed table.
s=open('./src/rsos_ev.c').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep("static void dft_power(const float*B,double*P){","""// ---- time correlation of the low modes ----
#define RB 256
static int na=6,nsel=0,nol=0,nlag=0,lagv[80]; static long *selidx; static int *oof,*olist; static float *ring; static long tcount=0,nblk=1000,blkc=0; static double *cacc,*ccnt; static const char*dynout=0; static FILE*fd=0; static int currep=0;
static void dyn_setup(void){ // selected modes sorted by orbit; olist: orbits with |n|^2<=na
  for(int j=0;j<=16;j++)lagv[nlag++]=j; for(int j=18;j<=32;j+=2)lagv[nlag++]=j; for(int j=36;j<=64;j+=4)lagv[nlag++]=j; for(int j=72;j<=128;j+=8)lagv[nlag++]=j; for(int j=144;j<=240;j+=16)lagv[nlag++]=j;
  selidx=malloc(nmodes*sizeof(long)); olist=malloc(norb*sizeof(int)); oof=malloc((norb+1)*sizeof(int)); oof[0]=0;
  for(int o=0;o<norb;o++){int n2=0;for(int j=0;j<D;j++)n2+=orbn[o][j]*orbn[o][j]; if(n2>na)continue; for(long i=0;i<nmodes;i++)if(orbmap[i]==o)selidx[nsel++]=i; olist[nol++]=o; oof[nol]=nsel;}
  ring=aligned_alloc(64,((size_t)R*RB*2*nsel*4+63)/64*64); cacc=calloc((size_t)nol*nlag,8); ccnt=calloc(nlag,8);
}
static void dyn_update(const float*re,const float*im){ int pos=(int)(tcount%RB); float*w=ring+((size_t)currep*RB+pos)*2*nsel; double nrm=pow(M,-2.0*D);
  for(int a=0;a<nsel;a++){float f=(float)sqrt(orbw[selidx[a]]*nrm); w[2*a]=f*re[selidx[a]];w[2*a+1]=f*im[selidx[a]];}
  if(tcount>=RB-1)for(int l=0;l<nlag;l++){ const float*u=ring+((size_t)currep*RB+(pos-lagv[l]+RB)%RB)*2*nsel; for(int q=0;q<nol;q++){float c=0; { 
#pragma clang fp reassociate(on)
      for(int a=2*oof[q];a<2*oof[q+1];a++)c+=w[a]*u[a]; } cacc[q*nlag+l]+=c;} if(currep==0)ccnt[l]+=R; }
}
static void dyn_step(long t){ // after all replicas of one time have been processed
  if(tcount>=RB-1&&++blkc==nblk){ double h=t; fwrite(&h,8,1,fd); for(int q=0;q<nol;q++)for(int l=0;l<nlag;l++)cacc[q*nlag+l]/=ccnt[l]; fwrite(cacc,8,(size_t)nol*nlag,fd); fflush(fd); memset(cacc,0,(size_t)nol*nlag*8);memset(ccnt,0,nlag*8);blkc=0; }
  tcount++;
}
static void dft_power(const float*B,double*P){""")
rep("  free(re);free(im);\n}\nstatic void block_moments","  if(fd)dyn_update(re,im);\n  free(re);free(im);\n}\nstatic void block_moments")
rep("    dft_power(F0,o+c);c+=norb;","    currep=k; dft_power(F0,o+c);c+=norb;")
rep("  if(++nacc==nav){","  if(fd)dyn_step(t);\n  if(++nacc==nav){")
rep('else if(!strcmp(a,"-check"))check_closure=1;','else if(!strcmp(a,"-check"))check_closure=1; else if(!strcmp(a,"-dyn"))dynout=v,i++; else if(!strcmp(a,"-na"))na=atoi(v),i++; else if(!strcmp(a,"-nblk"))nblk=atol(v),i++;')
rep("  double t0=now(); long t=0; if(nburn>0)","""  if(dynout){ dyn_setup(); fd=fopen(dynout,"wb"); if(!fd)die("open dyn"); fprintf(fd,"dyn D=%d MM=%d PM=%d L=%d R=%d M=%d every=%d burn=%ld seed=%llu nblk=%ld norb=%d nlag=%d lags=",D,MM,PM,L,R,M,every,nburn,(unsigned long long)seed,nblk,nol,nlag);
    for(int l=0;l<nlag;l++)fprintf(fd,"%s%d",l?",":"",lagv[l]); fprintf(fd," orbits="); for(int q=0;q<nol;q++){fprintf(fd,"%s",q?",":"");for(int j=0;j<D;j++)fprintf(fd,"%s%d",j?".":"",orbn[olist[q]][j]);} fprintf(fd,"\\n"); fprintf(stderr,"dyn: %d modes, %d orbits, %d lags\\n",nsel,nol,nlag); }
  double t0=now(); long t=0; if(nburn>0)""")
rep("if(fo)fclose(fo); return","if(fo)fclose(fo); if(fd)fclose(fd); return")
rep("// rsos.c - bit-packed","// rsos_evdyn.c (generated from rsos_ev.c: time correlations of the low modes)\n// rsos.c - bit-packed")
open('./src/rsos_evdyn.c','w').write(s)
# --- second part: faster assembly of the block fields (all replicas in one pass) and no block moments in dyn mode; ring length RB as compile option
s=open('./src/rsos_evdyn.c').read()
rep("#define RB 256","#ifndef RB\n#define RB 128\n#endif")
rep("  selidx=malloc(nmodes*sizeof(long));","  {int j=0;for(int i=0;i<nlag;i++)if(lagv[i]<RB)lagv[j++]=lagv[i];nlag=j;}\n  selidx=malloc(nmodes*sizeof(long));")
rep("static void meas_finish(long t,FILE*fo,int nav){","""static float*BfA=0; static double sumA[512];
static void assemble_all(double ibv){ // one pass over BA: runs of mb[0] blocks along x1 for all 512 lanes
  long nbl=1;for(int j=0;j<D;j++)nbl*=Mi; if(!BfA)BfA=aligned_alloc(64,((size_t)R*nbl*4+63)/64*64); int nn=512/R,m0=mb[0]; for(int k=0;k<R;k++)sumA[k]=0;
  for(long b=0;b<mbtot;b+=m0)for(int k=0;k<R;k++){ float*dst=BfA+k*nbl+goff[b]; int64_t a=0; for(int c=0;c<nn;c++){int lane=c|rl[k]; const int32_t*w=BA+b*512+lane; float*q=dst+gbase[lane]; for(int i=0;i<m0;i++){int32_t v=w[(long)i*512];a+=v;q[i]=(float)(v*ibv);}} sumA[k]+=a; }
}
static void meas_finish(long t,FILE*fo,int nav){""")
rep("float*C1=malloc(nbl*4),*C2=malloc(nbl*4);","float*C1=malloc(nbl*4),*C2=malloc(nbl*4); float*const Bf0=Bf; if(fd)assemble_all(ibv);")
rep("    for(long b=0;b<mbtot;b++){const int32_t*w=BA+b*512;","    if(fd){Bf=BfA+k*nbl;s1=sumA[k];} else for(long b=0;b<mbtot;b++){const int32_t*w=BA+b*512;")
rep("else if(mm>16)o[c]=o[c+1]=o[c+2]=0;","else if(mm>16||fd)o[c]=o[c+1]=o[c+2]=0;")
rep("  if(fd)dyn_step(t);","  Bf=Bf0; if(fd)dyn_step(t);")
open('./src/rsos_evdyn.c','w').write(s)
