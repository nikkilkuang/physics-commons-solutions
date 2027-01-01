# compare flagged models: 2 alpha_eff for size pairs and anisotropy ratio. usage: cmpf.py D 'model ids' 'a-b,c-d'
import sys,glob,numpy as np
sys.path.insert(0,'./src'); from ana import load,mean_err
D=int(sys.argv[1]); ms=sys.argv[2].split(','); pairs=[tuple(int(y) for y in x.split('-')) for x in sys.argv[3].split(',')]
z=lambda *n:'P'+'.'.join(map(str,list(n)+[0]*(D-len(n)))); O=[('w2','w2'),('1',z(1)),('11',z(1,1)),('111',z(1,1,1)),('1111',z(1,1,1,1)),('2',z(2)),('21',z(2,1)),('211',z(2,1,1)),('2111',z(2,1,1,1)),('22',z(2,2)),('221',z(2,2,1) if D>4 else z(2,1,1))]
print('model        pair   '+' '.join(n.rjust(9) for n,_ in O)+'   P(2)/P(1111)')
for m in ms:
    R={}
    for L in sorted({x for p in pairs for x in p}):
        fs=glob.glob(f'./data/d{D}/d{D}m{m}_L{L}_*.bin')
        if not fs: continue
        l,c,B,W,i=load(f'./data/d{D}/d{D}m{m}_L{L}_*.bin')
        if len(B): mu,e=mean_err(B,W); R[L]={k:(mu[c.index(k)],e[c.index(k)]/mu[c.index(k)]) for _,k in O if k in c}
    for a,b in pairs:
        if a in R and b in R: print(f'{m:11s} {a:2d}->{b:<3d}'+' '.join(('%.3f(%d)'%(np.log(R[b][k][0]/R[a][k][0])/np.log(b/a),round(1e3*np.hypot(R[a][k][1],R[b][k][1])/np.log(b/a)))).rjust(9) if k in R[a] and k in R[b] else ' '*9 for _,k in O)+f'   {R[a][z(2)][0]/R[a][z(1,1,1,1)][0]:.3f} {R[b][z(2)][0]/R[b][z(1,1,1,1)][0]:.3f}')
