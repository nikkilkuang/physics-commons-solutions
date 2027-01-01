# one-off: faster coarsening (sum 2^(D-1) fine rows, then pairs), no recomputation of moments when blocks are single sites, finest level skipped for M>16
s=open('./src/rsos.c').read()
i=s.index('static void coarsen('); j=s.index('static void meas_finish')
new='''static void coarsen(const float*restrict B,int mm,float*restrict C){ // average 2^D cells: sum 2^(D-1) fine rows, then neighbouring pairs along x1
  int h=mm/2; long st[D],n=1; {long a=1;for(int j=0;j<D;j++){st[j]=a;a*=mm;}} for(int j=1;j<D;j++)n*=h; long off[1<<(D-1)]; for(int b=0;b<(1<<(D-1));b++){off[b]=0;for(int j=1;j<D;j++)if((b>>(j-1))&1)off[b]+=st[j];}
  const float f=1.0f/(1<<D); float t[256]; int x[D]; memset(x,0,sizeof(x));
  for(long r=0;r<n;r++){ long base=0;for(int j=1;j<D;j++)base+=2L*x[j]*st[j]; const float*restrict p=B+base; for(int k=0;k<mm;k++)t[k]=p[k]; for(int b=1;b<(1<<(D-1));b++){const float*restrict q=p+off[b];for(int k=0;k<mm;k++)t[k]+=q[k];}
    float*restrict c=C+r*h; for(int k=0;k<h;k++)c[k]=f*(t[2*k]+t[2*k+1]); for(int j=1;j<D;j++){if(++x[j]<h)break;x[j]=0;} } }
'''
s=s[:i]+new+s[j:]
a='for(int iq=0;iq<nq;iq++){block_moments(cur,mm,o+c);c+=3;'; assert a in s
s=s.replace(a,'for(int iq=0;iq<nq;iq++){if(mm==L){o[c]=o[2];o[c+1]=o[3];o[c+2]=o[4];}else if(mm>16)o[c]=o[c+1]=o[c+2]=0;else block_moments(cur,mm,o+c);c+=3;',1)
open('./src/rsos.c','w').write(s)
