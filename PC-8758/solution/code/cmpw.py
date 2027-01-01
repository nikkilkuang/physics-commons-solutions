import sys,glob,re,numpy as np
sys.path.insert(0,'./src'); from rd import read
from ana import load,mean_err
D=int(sys.argv[1]); z=lambda *n:'P'+'.'.join(map(str,list(n)+[0]*(D-len(n)))); O=[('111',z(1,1,1)),('1111',z(1,1,1,1)),('2',z(2)),('21',z(2,1)),('211',z(2,1,1)),('2111',z(2,1,1,1)),('22',z(2,2))]
def tab(pat,Ls,nm,nblk):
    R={}
    for L in Ls:
        l,c,B,W,i=load(pat.format(L=L),nblk=nblk)
        if len(B): mu,e=mean_err(B,W); R[L]={k:(mu[c.index(k)],e[c.index(k)]) for k in ['w2']+[o for _,o in O]}
    a,b=Ls; print(nm.ljust(14),'w2',' '.join('%.3f'%R[L]['w2'][0] for L in Ls),'P(2)/P(1111)',' '.join('%.3f'%(R[L][z(2)][0]/R[L][z(1,1,1,1)][0]) for L in Ls),f'2a_eff({a}->{b}):',' '.join('%s %.3f(%.0f)'%(n,np.log(R[b][k][0]/R[a][k][0])/np.log(b/a),1e3*np.hypot(R[a][k][1]/R[a][k][0],R[b][k][1]/R[b][k][0])/np.log(b/a)) for n,k in [('w2','w2')]+O))
tab('./data/d5/d5m1_L{L}_a*.bin',(8,12),'m=1 p=1/2',8); tab('./data/d5/d5m1p1_L{L}_s*.bin',(8,12),'m=1 p=1/4',8); tab('./data/d5/d5m2_L{L}_a*.bin',(8,12),'m=2',8)
for w in sorted({re.search(r'/w(\d+_\d+_\d+)_L',f).group(1) for f in glob.glob('./data/scan5/w*_L*.bin')}): tab('./data/scan5/w'+w+'_L{L}_s*.bin',(8,12),'w '+w,10)
