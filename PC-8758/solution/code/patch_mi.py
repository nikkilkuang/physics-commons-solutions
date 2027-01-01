# one-off: internal block resolution Mi (option -Mi, multiple of all splits) separate from the analysis resolution M (field coarsened by 2 when Mi=2M)
s=open('./src/rsos.c').read()
def rep(a,b,n=1):
    global s; assert s.count(a)>=1,(a,s.count(a)); s=s.replace(a,b,n) if n else s.replace(a,b)
rep('static int mb[D],bs; static long mbtot;','static int mb[D],bs,Mi=0,bsi; static long mbtot;')
# slices: block index with internal block size
i=s.index('static void meas_slices'); j=s.index('static MJ *mj;'); t=s[i:j]; t=t.replace('(x[j]/bs)','(x[j]/bsi)').replace('(x1/bs)*512','(x1/bsi)*512').replace('(x2+1)%bs==0','(x2+1)%bsi==0').replace('(long)(x2/bs)','(long)(x2/bsi)'); assert 'bs)' not in t.replace('bsi)',''); s=s[:i]+t+s[j:]
i=s.index('static void meas_finish'); j=s.index('// ---------- threads ----------'); t=s[i:j]
t=t.replace('for(int j=0;j<D;j++)nbl*=M; double ibv=pow(bs,-D);','for(int j=0;j<D;j++)nbl*=Mi; double ibv=pow(bsi,-D);')
t=t.replace('int mm=M; float*cur=Bf;','int mm=M; float*cur=Bf; if(Mi>M){coarsen(Bf,Mi,Bc);cur=Bc;} const float*F0=cur;').replace('dft_power(Bf,o+c)','dft_power(F0,o+c)'); s=s[:i]+t+s[j:]
rep('static float *Bf;','static float *Bf,*Bc;')
rep('else if(!strcmp(a,"-K"))','else if(!strcmp(a,"-Mi"))Mi=atoi(v),i++; else if(!strcmp(a,"-K"))')
rep('if(L%M)die("L%M"); bs=L/M; mbtot=1;for(int j=0;j<D;j++){if(M%s[j])die("M%s");mb[j]=M/s[j];mbtot*=mb[j];}','if(L%M)die("L%M"); bs=L/M; if(!Mi)Mi=M; if(Mi!=M&&Mi!=2*M)die("Mi must be M or 2M"); if(L%Mi)die("L%Mi"); bsi=L/Mi; mbtot=1;for(int j=0;j<D;j++){if(Mi%s[j])die("Mi%s");mb[j]=Mi/s[j];mbtot*=mb[j];}')
rep('{long n=1;for(int j=0;j<D;j++)n*=M;Bf=malloc(n*4);}','{long n=1;for(int j=0;j<D;j++)n*=Mi;Bf=malloc(n*4);n=1;for(int j=0;j<D;j++)n*=M;Bc=malloc(n*4);}')
rep('for(int j=0;j<D;j++){gs[j]=st;st*=M;}','for(int j=0;j<D;j++){gs[j]=st;st*=Mi;}')
open('./src/rsos.c','w').write(s)
