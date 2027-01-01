#!/usr/bin/env python3
"""are the changes of the isotropic correction linear in d? Differences between two models do not contain alpha, so they can be compared in all dimensions: I_a(k) - I_b(k) relative to k0 = 0.8 from a fit of ln P_a - ln P_b (constant + k^1.. terms + cubic terms), same basis in every dimension.
 usage: dimlin.py a:b[,a:b] D:Lmin [D:Lmin ..]   env K"""
import sys,os,numpy as np
sys.path.insert(0,'./src'); from gls import Data
import scipy.linalg as sl
pairs=[x.split(':') for x in sys.argv[1].split(',')]; K=[float(v) for v in os.environ.get('K','0.1,0.2,0.3,0.5').split(',')]; k0=.8; AL={2:.3869,3:.31,4:.244,5:.201,6:.167}
T=[(2.,1e3),(4.,.2),(1.,.3),(.5,.3),(1.3,.3)]
print('| models | d | sizes | points | chi^2/ndf | '+' | '.join(f'k = {k}' for k in K)+' |\n|---|---|---|---|---|'+'---|'*len(K))
for a,b in pairs:
    for q in sys.argv[2:]:
        D,L0=(int(v) for v in q.split(":"))
        if not os.path.exists(f"./data/red/d{D}m{a}_L48.npz"): continue
        X=Data(D,[a,b],[8,12,16,24,32,48,64,96,128,192,256]); w=2-2*AL[D]; A=[];y=[];C=[];n=0; rows=[]; Ls=[L for L in (8,12,16,24,32,48,64,96,128,192,256) if L>=L0 and (a,L) in X.sets and (b,L) in X.sets]
        if len(Ls)<2: continue
        for L in Ls:
            ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}; I=[i for i in ia if i in ib and 2*np.pi*np.sqrt(X.n2[i])/L<=.8+1e-9 and X.e[(a,L)][ia[i]]<.05 and X.e[(b,L)][ib[i]]<.05]; ea=X.e[(a,L)][[ia[i] for i in I]]; eb=X.e[(b,L)][[ib[i] for i in I]]; k=2*np.pi*np.sqrt(X.n2[I])/L; K4=X.K4[I]; rho=X.rho[np.ix_(I,I)]
            C.append(rho*(np.outer(ea,ea)+np.outer(eb,eb))); y.append(X.y[(a,L)][[ia[i] for i in I]]-X.y[(b,L)][[ib[i] for i in I]]); A.append(np.column_stack([np.ones(len(I))]+[k**p for p,_ in T]+[K4*k**w,K4*k**4]))
        A=np.vstack(A); y=np.concatenate(y); C=sl.block_diag(*C); W=np.linalg.inv(C+1e-14*np.eye(len(y))); P=np.diag([0]+[1/s**2 for _,s in T]+[0,1/.3**2]); F=A.T@W@A+P; p=np.linalg.solve(F,A.T@W@y); r=y-A@p; c2=r@W@r; nd=len(y)-3; V=np.linalg.inv(F)*max(1,c2/nd)
        J=[np.array([0]+[k**e-k0**e for e,_ in T]+[0,0]) for k in K]; print(f'| {a} - {b} | {D} | {Ls[0]}-{Ls[-1]} | {len(y)} | {c2:.0f}/{nd} | '+' | '.join(f'{j@p:+.4f}({np.sqrt(j@V@j):.4f})' for j in J)+' |',flush=True)
