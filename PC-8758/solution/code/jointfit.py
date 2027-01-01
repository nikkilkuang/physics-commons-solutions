#!/usr/bin/env python3
"""joint fit of the static powers P_n (data/red, all sizes) and the relaxation times t_n(x) (data/dyn) with a common alpha: ln P = 2 alpha l + ..., ln t = (2-alpha) l + ..., l = ln(L/16).
 separate A_m, s_n, d_n and correction coefficients for P and t; terms and priors as in protocol.py. The powers of the dynamic runs are not used (independent data sets).
 usage: jointfit.py D models Lmin kmax [--Lp=16,24,..] [--Lt=12,16,..] [--x=.5]   prints the protocol form and forms with slow terms, for P alone, t alone and both"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data; from dynfit import Dyn,A0
def rowsP(D,ms,Ls,Lmin,kmax,models=None):
    X=Data(D,ms,Ls); R=X.select(kmax=kmax,Lmin=Lmin); n=len(R); y=np.array([X.y[r[0]][r[1]] for r in R]); e=np.array([X.e[r[0]][r[1]] for r in R]); C=np.zeros((n,n)); by={}
    for i,r in enumerate(R): by.setdefault(r[0],[]).append(i)
    for q,ix in by.items(): ix=np.array(ix); io=np.array([R[i][2] for i in ix]); c=X.rho[np.ix_(io,io)]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(ix,ix)]=c*np.outer(e[ix],e[ix])
    return [('P',r[0][0],r[0][1],X.orbs[r[2]]) for r in R],y,C
def rowsT(D,ms,Ls,Lmin,kmax,x=.5,emax=.05,obs='T'):
    X=Dyn(D,ms,Ls,x); R=[]; no=X.no
    for q in X.S:
        if q[1]<Lmin: continue
        for i in range(no):
            k=2*np.pi*np.sqrt(X.n2[i])/q[1]
            if k<=kmax+1e-9 and np.isfinite(X.y[q][no+i]) and X.e[q][no+i]<emax: R.append((q,i))
    c={}
    for q,i in R: c.setdefault(i,set()).add(q[1])
    R=[r for r in R if len(c[r[1]])>1]; n=len(R); C=np.zeros((n,n)); y=np.array([X.y[q][no+i] for q,i in R])
    for a,(q,i) in enumerate(R):
        for b,(r,j) in enumerate(R):
            if q==r: C[a,b]=X.rho[no+i,no+j]*X.e[q][no+i]*X.e[r][no+j]*(1.0025 if a==b else 1)
    return [('T',q[0],q[1],X.orb[i]) for q,i in R],y,C
def gfit(D,rows,y,C,terms,sds=(.003,.005,.01,.015,.02,.03),a0=None,w=None):
    obs=np.array([r[0] for r in rows]); m=np.array([r[1] for r in rows]); L=np.array([r[2] for r in rows],float); O=[r[3] for r in rows]; n2=np.array([sum(v*v for v in o) for o in O],float); k=2*np.pi*np.sqrt(n2)/L; K4=np.array([sum(v**4 for v in o) for o in O])/n2**2-3/(D+2); K6=np.array([sum(v**6 for v in o) for o in O])/n2**3-15/((D+2)*(D+4)); l=np.log(L/16); al=a0 or A0[D]; isT=obs=='T'; y0=y-np.where(isT,2*l,0); groups=sorted({(a,b) for a,b in zip(obs,O)}); gi={g:i for i,g in enumerate(groups)}; ids=np.array([gi[(a,b)] for a,b in zip(obs,O)])
    for it in range(5):
        ww=w or 2-2*al
        def basis(t): return {'iw':lambda:k**ww,'cw':lambda:K4*k**ww,'q':lambda:K4**2*k**(2*ww),'h':lambda:K6*k**4}[t]() if t in('iw','cw','q','h') else (k**float(t[1:]) if t[0]=='i' else K4*k**float(t[1:]))
        cols=[np.where(isT,-l,2*l)]; nm=['alpha']; pr=[0.]
        for g in range(len(groups)): cols.append(1.*(ids==g)); nm.append(None); pr.append(0.)
        for o_ in sorted(set(obs)):
            ms=sorted(set(m[obs==o_]))
            for q in ms[1:]: cols.append(1.*((obs==o_)&(m==q))); nm.append(f'A{o_}[{q}]'); pr.append(0.)
            for tt in terms:
                t_,p=(tt.split('~')+['0'])[:2]
                for q in ms: cols.append(np.where((obs==o_)&(m==q),basis(t_),0.)); nm.append(f'{t_}{o_}[{q}]'); pr.append(float(p))
        Q=np.array(cols).T; pr=np.array(pr); g=np.where(pr>0,1/np.where(pr>0,pr,1)**2,0); f=(16/L)**ww; Kd=np.equal.outer(ids,ids)*np.outer(f,f); best=None; hasT=isT.any(); hasP=(~isT).any()
        grid=[(a,b) for a in (sds if hasP else (0,)) for b in (sds if hasT else (0,))]
        for a,b in grid:
            V=C+Kd*np.where(isT,b,a)[:,None]*np.where(isT,b,a)[None]; ch=np.linalg.cholesky(V); Qw=np.linalg.solve(ch,Q); yw=np.linalg.solve(ch,y0); F=Qw.T@Qw+np.diag(g); p=np.linalg.solve(F,Qw.T@yw); r=yw-Qw@p; c2=r@r+(p**2*g).sum(); reml=c2+2*np.log(np.diag(ch)).sum()+np.linalg.slogdet(F)[1]+2*np.log(pr[pr>0]).sum()
            if best is None or reml<best[0]: best=(reml,c2,p,F,(a,b))
        if abs(best[2][0]-al)<1e-5: break
        al=float(np.clip(best[2][0],.03,.45))
    reml,c2,p,F,sd=best; e=np.sqrt(np.diag(np.linalg.inv(F))); return dict(alpha=p[0],err=e[0],c2=c2,nd=len(y)-int((pr==0).sum()),reml=reml,sd=sd,w=ww,n=len(y),p={a:(b,c) for a,b,c in zip(nm,p,e) if a})
PT=['i2','i4~.05','cw','c4~.3','iw~.1']
if __name__=='__main__':
    ar=[a for a in sys.argv[1:] if a[:2]!='--']; op=dict(a[2:].split('=') for a in sys.argv[1:] if a[:2]=='--'); D=int(ar[0]); ms=ar[1].split(','); Lm=int(ar[2]); km=float(ar[3]); Lp=[int(v) for v in op.get('Lp','16,24,32,48,64,96,128').split(',')]; Lt=[int(v) for v in op.get('Lt','8,12,16,24,32,48,64,96,128').split(',')]
    P=rowsP(D,ms,Lp,Lm,km); T=rowsT(D,ms,Lt,int(op.get('Lmint',Lm)),km,float(op.get('x','.5'))); n1,n2=len(P[0]),len(T[0]); C=np.zeros((n1+n2,n1+n2)); C[:n1,:n1]=P[2]; C[n1:,n1:]=T[2]; B=(P[0]+T[0],np.concatenate([P[1],T[1]]),C)
    print(f'd={D} models {ms} k<={km}; P: {n1} points L={sorted({r[2] for r in P[0]})}; t: {n2} points L={sorted({r[2] for r in T[0]})}, t(C={op.get("x",".5")})')
    print('| corrections | P alone | chi2 | t alone | chi2 | P and t | chi2 |')
    for nm,t in (('protocol (k^2, k^w~.1, cubic)',PT),('+ k^1 ~.3',PT+['i1~.3']),('+ k^0.5 ~.3',PT+['i.5~.3']),('+ k^1 ~.1',PT+['i1~.1']),('second term k^1.4 ~.3',['i2','i4~.05','cw','c4~.3','i1.4~.3']),('one power k^1.07 only',['i1.07','i4~.05','cw','c4~.3'])):
        r=[gfit(D,*z,t) for z in (P,T,B)]; print(f'| {nm} | '+' | '.join(f"{o['alpha']:.4f}({o['err']:.4f}) | {o['c2']:.0f}/{o['nd']}" for o in r)+' |'+(' slow: '+' '.join(f'{a}={b:+.3f}({c:.3f})' for a,(b,c) in r[2]['p'].items() if a[:2] in('i1','i.') and a[:3]!='i1.') if '+' in nm else ''),flush=True)
