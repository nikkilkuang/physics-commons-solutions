#!/usr/bin/env python3
"""writes down, before the data at a new size are analysed, what every form of the isotropic correction predicts for them: fit of all sizes below LX, prediction of the effective exponent between LR and LX averaged over modes.
 The number printed is the K4-free average over the orbits with |n|^2 <= n2max of [ln P_n(LX) - ln P_n(LR)]/(2 ln(LX/LR)), computed with fixed weights (multiplicity of the orbit), so that prediction and later measurement use the same combination.
 usage: predsave.py D models Lmin kmax LR LX n2min n2max ; with 'data' as last argument the measured value is printed as well; env FITMAX: largest size used in the fit (default: all sizes below LX)"""
import sys,os,numpy as np
from math import factorial
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); LR,LX,n1,n2=(int(v) for v in sys.argv[5:9]); show='data' in sys.argv[9:]
SZ=[L for L in (8,12,16,24,32,48,64,96,128,192,256) if L<LX and L<=int(os.environ.get('FITMAX',10**6))]; X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14)
def mult(o):
    c={}; [c.__setitem__(v,c.get(v,0)+1) for v in o]; r=factorial(D)
    for v in c.values(): r//=factorial(v)
    return r*2**sum(v>0 for v in o)
FO={'protocol':['i2','i4~.05','cw','c4~.3','iw~.1'],'protocol, k^w free':['i2','i4~.05','cw','c4~.3','iw'],'protocol + k^1 (.3)':['i2','i4~.05','cw','c4~.3','iw~.1','i1~.3'],'protocol + k^0.5 (.3), form (b2)':['i2','i4~.05','cw','c4~.3','iw~.1','i0.5~.3'],'k^2 only':['i2','cw','c4~.3'],'k^w only':['iw','cw','c4~.3'],'k^1.6 only':['i1.6','cw','c4~.3'],'k^1.07 only':['i1.07','cw','c4~.3']}
O=[i for i,o in enumerate(X.orbs) if n1<=X.n2[i]<=n2 and all(i in X.idx[(m,LR)] for m in ms) and i in set(F.u)]; w=np.array([mult(X.orbs[i]) for i in O],float); K=X.K4[O]; w=w*(1-K*(w@K)/(w@K**2)); w/=w.sum(); oi=[int(np.nonzero(F.u==i)[0][0]) for i in O]
k=lambda L:2*np.pi*np.sqrt(X.n2[O])/L; c=2*np.log(LX/LR); print(f'd={D}: K4-free average of {len(O)} orbits with {n1} <= |n|^2 <= {n2}, L={LR} -> {LX}, k at L={LX}: {k(LX).min():.2f}-{k(LX).max():.2f}; fit L={sorted(set(F.L.astype(int)))}'); print('| form | alpha of the fit | '+' | '.join(f'predicted alpha_eff, m={m}' for m in ms)+' |'); print('|---|---|'+'---|'*len(ms))
V0=None
for nm,T in FO.items():
    o=F.run(T,sds=SD); A,names,pr=F.assemble(T,o['w']); A=A; np_=len(pr); g=np.concatenate([np.where(pr>0,1/np.where(pr>0,pr,1)**2,0),np.zeros(F.no),np.full(F.no,1/o['sd']**2)]); V=np.linalg.inv(A.T@A+np.diag(g)); s=[]
    for q,m in enumerate(ms):
        def vec(L):
            v=np.zeros(len(g)); v[0]=2*np.log(L/16); 
            for j,n in enumerate(names):
                if n.startswith('A['): v[j]=1.0*(n==f'A[{m}]')*0
            i=[names.index(n) for n in names if n.endswith(f'[{m}]') and not n.startswith('A[')]
            save=(F.k,F.K4,F.K6); F.k,F.K4,F.K6=k(L),K,X.K6[O]
            for j in i: v[j]=w@F.basis(names[j].split('[')[0],o['w'])
            F.k,F.K4,F.K6=save
            for a,b in zip(oi,w): v[np_+F.no+a]+=b*(16/L)**o['w']
            return v
        d=vec(LX)-vec(LR); s.append(f"{d@o['full']/c:.4f}({np.sqrt(d@V@d)/c*1e4:.0f})")
    print(f"| {nm} | {o['alpha']:.4f}({o['err']*1e4:.0f}) | "+' | '.join(s)+' |')
if show:
    Y=Data(D,ms,[LR,LX]); s=[]
    for m in ms:
        def val(L):
            q=(m,L); 
            if q not in Y.sets: return None
            ix={Y.orbs[i]:j for j,i in enumerate(Y.idx[q])}; J=[ix.get(X.orbs[i]) for i in O]
            if None in J: return None
            e=Y.e[q][J]; I=Y.idx[q][J]; return w@Y.y[q][J],np.sqrt((w*e)@Y.rho[np.ix_(I,I)]@(w*e))
        a,b=val(LR),val(LX); s.append(f'{(b[0]-a[0])/c:.4f}({np.hypot(a[1],b[1])/c*1e4:.0f})' if a and b else '-')
    print('| **measured** | | '+' | '.join(s)+' |')
