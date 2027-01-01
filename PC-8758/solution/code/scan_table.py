# table of 2 alpha_eff for several models (d fixed): |w3|^(2/3), w2 and selected modes for pairs 8->16, 12->24, 16->32, 24->48 ...
import sys,numpy as np
sys.path.insert(0,'./src'); from ana import load,mean_err
D=int(sys.argv[1]); ms=sys.argv[2].split(','); pairs=[tuple(int(y) for y in x.split('-')) for x in sys.argv[3].split(',')]
z=lambda *n:'P'+'.'.join(map(str,list(n)+[0]*(D-len(n)))); names=[('w2','w2',1),('|w3|^2/3','w3',2/3)]+[(n,z(*v),1) for n,v in (('P(1)',(1,)),('P(11)',(1,1)),('P(111)',(1,1,1)),('P(1111)',(1,1,1,1)),('P(2)',(2,)),('P(21)',(2,1)),('P(211)',(2,1,1)),('P(2111)',(2,1,1,1)),('P(22)',(2,2)))]
print('model pair   '+' '.join(n[0].rjust(11) for n in names))
for m in ms:
    R={}
    for L in sorted({x for p in pairs for x in p}):
        l,c,B,W,info=load(f'./data/d{D}/d{D}m{m}_L{L}_*.bin')
        if len(B): mu,e=mean_err(B,W); R[L]={k:(abs(mu[i]),e[i]/abs(mu[i])) for i,k in enumerate(c)}
    for a,b in pairs:
        if a in R and b in R: print(f'{m:5s} {a:2d}->{b:<3d}'+' '.join(('%.3f(%.0f)'%(p*np.log(R[b][k][0]/R[a][k][0])/np.log(b/a),1e3*p*np.hypot(R[a][k][1],R[b][k][1])/np.log(b/a))).rjust(11) if k in R[a] and k in R[b] else ' '*11 for n,k,p in names))
