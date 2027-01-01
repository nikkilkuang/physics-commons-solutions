# one-off: cache-blocked partial DFT (4 planes at once), vectorised block moments
s=open('./src/rsos.c').read()
i=s.index('static void dft_power('); j=s.index('static void block_moments('); k=s.index('static void coarsen(')
new='''static void dft_power(const float*B,double*P){ // B[M^D], x1 fastest ; transforms the slowest dimension first; cache-blocked, M must be a multiple of 4
  int W=2*Kmax+1; long batch=1;for(int j=0;j<D-1;j++)batch*=M; long nk=Kmax+1; const long BL=1024; float*re=aligned_alloc(64,(nk*batch*4+63)/64*64),*im=aligned_alloc(64,(nk*batch*4+63)/64*64); memset(re,0,nk*batch*4);memset(im,0,nk*batch*4);
  for(long y0=0;y0<batch;y0+=BL){ long n=batch-y0<BL?batch-y0:BL; for(int x=0;x<M;x+=4){const float*restrict b0=B+x*batch+y0,*restrict b1=b0+batch,*restrict b2=b1+batch,*restrict b3=b2+batch;
    for(int k=0;k<=Kmax;k++){const double*C=cosT+(k+Kmax)*M+x,*S=sinT+(k+Kmax)*M+x; float c0=C[0],c1=C[1],c2=C[2],c3=C[3],s0=S[0],s1=S[1],s2=S[2],s3=S[3]; float*restrict r=re+k*batch+y0,*restrict i=im+k*batch+y0;
      for(long y=0;y<n;y++){r[y]+=c0*b0[y]+c1*b1[y]+c2*b2[y]+c3*b3[y];i[y]+=s0*b0[y]+s1*b1[y]+s2*b2[y]+s3*b3[y];}}}}
  for(int j=D-2;j>=0;j--){ long nb=batch/M; size_t sz=(size_t)(nk*W*nb*4+63)/64*64; float*r2=aligned_alloc(64,sz),*i2=aligned_alloc(64,sz); memset(r2,0,sz);memset(i2,0,sz);
    for(long a=0;a<nk;a++)for(long y0=0;y0<nb;y0+=BL){ long n=nb-y0<BL?nb-y0:BL; for(int x=0;x<M;x+=4){ const float*restrict p0=re+a*batch+x*nb+y0,*restrict p1=p0+nb,*restrict p2=p1+nb,*restrict p3=p2+nb,*restrict q0=im+a*batch+x*nb+y0,*restrict q1=q0+nb,*restrict q2=q1+nb,*restrict q3=q2+nb;
      for(int k=0;k<W;k++){const double*C=cosT+k*M+x,*S=sinT+k*M+x; float c0=C[0],c1=C[1],c2=C[2],c3=C[3],s0=S[0],s1=S[1],s2=S[2],s3=S[3]; float*restrict r=r2+(a*W+k)*nb+y0,*restrict i=i2+(a*W+k)*nb+y0;
        for(long y=0;y<n;y++){r[y]+=c0*p0[y]+c1*p1[y]+c2*p2[y]+c3*p3[y]-(s0*q0[y]+s1*q1[y]+s2*q2[y]+s3*q3[y]);i[y]+=c0*q0[y]+c1*q1[y]+c2*q2[y]+c3*q3[y]+(s0*p0[y]+s1*p1[y]+s2*p2[y]+s3*p3[y]);}}}}
    free(re);free(im);re=r2;im=i2;nk*=W;batch=nb; }
  for(int o=0;o<norb;o++)P[o]=0; double nrm=pow(M,-2.0*D);
  // array index: slowest k_D, then k_{D-1},...,k_1 fastest ; orbmap uses k_1 fastest too
  for(long i=0;i<nk;i++)if(orbmap[i]>=0)P[orbmap[i]]+=orbw[i]*nrm*((double)re[i]*re[i]+(double)im[i]*im[i]);
  free(re);free(im);
}
static void block_moments(const float*restrict B,int mm,double*o){
#pragma clang fp reassociate(on)
  long n=1;for(int j=0;j<D;j++)n*=mm; double a=0;for(long i=0;i<n;i++)a+=B[i];a/=n;double x2=0,x3=0,x4=0;for(long i=0;i<n;i++){double y=B[i]-a,y2=y*y;x2+=y2;x3+=y2*y;x4+=y2*y2;}o[0]=x2/n;o[1]=x3/n;o[2]=x4/n;}
'''
s=s[:i]+new+s[k:]
a='if(L%M)die("L%M");'; assert a in s; s=s.replace(a,a+' if(M&3)die("M must be a multiple of 4");',1)
open('./src/rsos.c','w').write(s)
