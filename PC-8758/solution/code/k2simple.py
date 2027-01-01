#!/usr/bin/env python3
"""fits whose only isotropic correction is k^2, with the simplest cubic term (cw) or with both cubic terms (cw, c4), in three windows; asked for by the last review (C8). Writes tables/headline_k2s.json. usage: k2simple.py [D ...]"""
import sys,json
sys.path.insert(0,'./src'); from gls import Data,Fit
from scipy.stats import chi2
from concurrent.futures import ProcessPoolExecutor as PE
LM={4:24,5:16,6:12}; SZ=[8,12,16,24,32,48,64,96,128,192]; F=[('k^2 and one cubic term','i2,cw'),('k^2 and two cubic terms','i2,cw,c4~.3'),('form (a)','i2,i4~.05,cw,c4~.3,iw~.1')]
def one(a):
    D,K,n,t=a; X=Data(D,['1','0'],SZ); o=Fit(X,X.select(kmax=K,Lmin=LM[D])).run(t.split(','),sds=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14)); al,e=float(o['p'][0]),float(o['e'][0]); return D,K,n,al,e,float(o['c2']),int(o['nd']),float(o['sd'])
if __name__=='__main__':
    DS=[int(x) for x in sys.argv[1:]] or [4,5,6]; J=[(D,K,n,t) for D in DS for K in (.6,.8,1.) for n,t in F]; R={}; J6={}
    with PE(12) as ex:
        for r in ex.map(one,J): R[r[:3]]=r[3:]
    print('| d | window | '+' | '.join(f'{n}: alpha; errors above 1/d; chi^2/ndf (p)' for n,_ in F)+' |\n|---|---|'+'---|'*len(F))
    for D in DS:
        for K in (.6,.8,1.):
            c=[]
            for j,(n,_) in enumerate(F):
                a,e,c2,nd,sd=R[D,K,n]; z=(a-1/D)/e; c.append(f'{a:.4f}({e*1e4:.0f}); {z:+.1f}; {c2:.0f}/{nd} ({chi2.sf(c2,nd):.2g})'); J6[f"d{D}k{K*100:.0f}.{('c1','c2','a')[j]}"]=dict(alpha=a,err=e,dev=z,c2=c2,nd=nd,p=float(chi2.sf(c2,nd)))
            print(f'| {D} | k <= {K:g} | '+' | '.join(c)+' |')
    json.dump(J6,open('./solution/tables/headline_k2s.json','w'),indent=1)
