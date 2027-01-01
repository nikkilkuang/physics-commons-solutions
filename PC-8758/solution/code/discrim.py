#!/usr/bin/env python3
"""which planned run sets can separate the forms of the isotropic correction? The real design (sizes, modes, errors) plus planned sets; noise-free data are generated from the best fit of one form ("truth") and fitted with all forms.
 usage: discrim.py D models Lmin 'm:L:units:n2max,...' ['m:L:units:n2max,...' ...]  ; units = number of L^z in the set; every argument = one plan"""
import sys,itertools,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=.8; z=2-1/D; SZ=[12,16,24,32,48,64,96,128,192]
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); SD=(.01,.02,.03,.05,.07)
forms={'protocol':['i2','i4~.05','cw','c4~.3','iw~.1'],'k^2 only':['i2','cw','c4~.3'],'k^w only':['iw','cw','c4~.3'],'k^1.3 only':['i1.3','cw','c4~.3'],'k^1.7 only':['i1.7','cw','c4~.3'],'protocol+k^1(.3)':['i2','i4~.05','cw','c4~.3','iw~.1','i1~.3']}
cl=np.digitize(X.n2,[1.5,2.5,4.5,6.5,9.5,16.5,25.5,40.5,64.5,100.5,150.5]); q=12; Z=np.eye(q)[cl]; off=X.rho*(1-np.eye(len(cl))); num=Z.T@off@Z; den=Z.T@(1-np.eye(len(cl)))@Z; T0=np.where(den>0,num/np.maximum(den,1e-9),0.)
def orbits(n2max,kn):
    o={}; r=int(kn)
    for v in itertools.combinations_with_replacement(range(r,-1,-1),D):
        s=sum(x*x for x in v)
        if 0<s<=n2max and s**.5<=kn+1e-9:
            c=np.math.factorial(D) if hasattr(np,'math') else __import__('math').factorial(D)
            for x in set(v): c//=__import__('math').factorial(v.count(x))
            o[v]=c*2**sum(x>0 for x in v)
    return o
def plan(s):
    S={k:(X.orbs and [X.orbs[i] for i in X.idx[k]],X.e[k]) for k in X.sets if k[1]>=Lm}
    for a in [x for x in s.split(',') if x]:
        m,L,u,n2=a.split(':'); L=int(L); u=float(u); O=orbits(int(n2),km*L/(2*np.pi)); o=list(O); e=np.array([max(2.5/np.sqrt(u*O[v]/2*sum(x*x for x in v)**(z/2)),3e-4) for v in o]); S[(m,L)]=(o,e)
    return S
class Fake:
    def __init__(s,S):
        s.D=D; s.ms=ms; s.ob={}
        for k,(o,e) in S.items():
            for v in o: s.ob.setdefault(tuple(v),len(s.ob))
        s.orbs=list(s.ob); s.n2=np.array([sum(x*x for x in v) for v in s.orbs],float); s.K4=np.array([sum(x**4 for x in v) for v in s.orbs])/s.n2**2-3/(D+2); s.K6=np.array([sum(x**6 for x in v) for v in s.orbs])/s.n2**3-15/((D+2)*(D+4)); s.sets=S; s.idx={k:np.array([s.ob[tuple(v)] for v in o]) for k,(o,e) in S.items()}; s.e={k:e for k,(o,e) in S.items()}; s.y={k:np.zeros(len(e)) for k,(o,e) in S.items()}
        c=np.digitize(s.n2,[1.5,2.5,4.5,6.5,9.5,16.5,25.5,40.5,64.5,100.5,150.5]); s.rho=T0[np.ix_(c,c)]; np.fill_diagonal(s.rho,1.)
    select=Data.select
for s in sys.argv[4:]:
    Y=Fake(plan(s)); R2=Y.select(kmax=km,Lmin=Lm); G=Fit(Y,R2); print(f'\nplan: present data + {s or "nothing"}; {len(R2)} points'); print('| truth (best fit to the present data) | '+' | '.join(f'{f}: alpha, chi2, dREML' for f in forms)+' |')
    for t in ('protocol','k^2 only','k^w only','k^1.7 only'):
        o=F.run(forms[t],sds=SD); al=o['alpha']; w=o['w']; Aw,nm,pr=G.assemble(forms[t],w); p=np.zeros(Aw.shape[1]); p[:len(pr)]=o['p']
        # mode constants and d_n of the fit for the orbits that exist in the present data; nothing for new orbits (free in every fit)
        sn=o['full'][len(pr):len(pr)+F.no]; dn=o['full'][len(pr)+F.no:]; pos={tuple(Y.orbs[i]):j for j,i in enumerate(G.u)}
        for j,i in enumerate(F.u):
            v=tuple(X.orbs[i])
            if v in pos: p[len(pr)+pos[v]]=sn[j]; p[len(pr)+G.no+pos[v]]=dn[j]
        G.yw=Aw@p; out=[]
        for f in forms: g=G.run(forms[f],sds=SD); out.append((g['alpha'],g['err'],g['c2'],g['reml']))
        r0=out[list(forms).index(t)][3] if t in forms else 0; print(f'| {t}: {al:.4f} | '+' | '.join(f'{a:.4f}({e:.4f}) {c:.0f} {r-r0:+.0f}' for a,e,c,r in out)+' |')
