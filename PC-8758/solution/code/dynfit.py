#!/usr/bin/env python3
"""fits of the relaxation times of the low modes (Step G of plan.md).
 observables: P: ln P_n = 2 alpha l + ..., T: ln t_n(x) = (2-alpha) l + ..., G: ln t_n + 0.5 ln P_n = a l + ... with a = 2 exactly (l = ln(L/16));
 every observable: + A_m + s_n (free, common to the models) + sum_t c_{m,t} f_t(k,n) + d_n (16/L)^w (random, width sd by REML).
 usage: dynfit.py D models L,.. kmax OBS terms [x] [--a=free|2] [--w=1.6] [--pat=c] [-v]   OBS = G, T, P or PT (joint, common alpha)"""
import sys,numpy as np
sys.path.insert(0,'./src'); import dynlib
A0={2:.388,3:.313,4:.245,5:.2,6:1/6}
class Dyn:
    def __init__(s,D,ms,Ls,x=.5,pat='cd',drop=()):
        s.D=D; s.ms=ms; s.S={}
        for m in ms:
            for L in Ls:
                r=dynlib.reduce(D,m,L,xs=(x,),pat=pat)
                if r is not None: s.S[(m,L)]=r
        s.orb=sorted({o for r in s.S.values() for o in r['orb']},key=lambda o:(sum(v*v for v in o),o)); no=len(s.orb); s.n2=np.array([sum(v*v for v in o) for o in s.orb],float); s.K4=np.array([sum(v**4 for v in o) for o in s.orb])/s.n2**2-3/(D+2); s.K6=np.array([sum(v**6 for v in o) for o in s.orb])/s.n2**3-15/((D+2)*(D+4))
        C=np.zeros((2*no,2*no)); N=np.zeros((2*no,2*no)); s.y={}; s.e={}
        for q,r in s.S.items():
            ix=np.array([s.orb.index(o) for o in r['orb']]); d=np.full((r['g'],2*no),np.nan); d[:,ix]=r['dy'][:,:,0]; d[:,no+ix]=r['dy'][:,:,1]; y=np.full(2*no,np.nan); y[ix]=r['y'][:,0]; y[no+ix]=r['y'][:,1]; e=np.sqrt((d**2).mean(0)); s.y[q]=y; s.e[q]=e
            if L==16: pass
            ok=np.isfinite(e)&(e>0); z=np.where(ok,d/np.where(ok,e,1),0); c=z.T@z/r['g']; w=r['g']*np.outer(ok,ok); C+=w*c; N+=w
        s.rho=C/np.maximum(N,1); np.fill_diagonal(s.rho,1.); s.no=no
def fit(X,obs,terms,kmax,a='free',w=None,sds=(0,.005,.01,.02,.03),Lmin=0,Lmax=999,models=None,verbose=False,kmin=0):
    D=X.D; no=X.no; rows=[]
    for q in X.S:
        if q[1]<Lmin or q[1]>Lmax or (models and q[0] not in models): continue
        for i in range(no):
            k=2*np.pi*np.sqrt(X.n2[i])/q[1]
            if k<=kmax+1e-9 and k>=kmin and np.isfinite(X.y[q][i]) and np.isfinite(X.y[q][no+i]) and X.e[q][no+i]<.05: rows.append((q,i,k))
    cnt={}
    for r in rows: cnt.setdefault(r[1],set()).add(r[0][1])
    rows=[r for r in rows if len(cnt[r[1]])>1]; ms=[m for m in X.ms if any(r[0][0]==m for r in rows)]; n=len(rows); io=np.array([r[1] for r in rows]); k=np.array([r[2] for r in rows]); L=np.array([r[0][1] for r in rows],float); l=np.log(L/16); mi=np.array([ms.index(r[0][0]) for r in rows]); us=np.unique(io); K4=X.K4[io]; K6=X.K6[io]
    Y=np.array([[X.y[r[0]][r[1]],X.y[r[0]][no+r[1]]] for r in rows]); E=np.array([[X.e[r[0]][r[1]],X.e[r[0]][no+r[1]]] for r in rows])
    C2=np.zeros((2*n,2*n)) # order: P rows, T rows
    same=np.array([[r[0]==t[0] for t in rows] for r in rows]); Ev=np.concatenate([E[:,0],E[:,1]]); I=np.concatenate([io,no+io]); C2=X.rho[np.ix_(I,I)]*np.outer(Ev,Ev)*np.tile(same,(2,2)); C2+=np.diag((.05*Ev)**2)
    comb={'P':[('P',np.hstack([np.eye(n),np.zeros((n,n))]))],'T':[('T',np.hstack([np.zeros((n,n)),np.eye(n)]))],'G':[('G',np.hstack([.5*np.eye(n),np.eye(n)]))]}; comb['PT']=comb['P']+comb['T']
    B=np.vstack([b for _,b in comb[obs]]); y=B@np.concatenate([Y[:,0],Y[:,1]]); C=B@C2@B.T; names=[t for t,_ in comb[obs]]; nq=len(names)
    al=A0[D]; best=None
    for it in range(4):
        ww=w if w else 2-2*al
        def basis(t): return {'iw':lambda:k**ww,'cw':lambda:K4*k**ww,'q':lambda:K4**2*k**(2*ww),'h':lambda:K6*k**4}[t]() if t in('iw','cw','q','h') else (k**float(t[1:]) if t[0]=='i' else K4*k**float(t[1:]))
        cols=[];nm=[];pr=[]; y0=y.copy()
        if obs=='G':
            if a=='free': cols.append(l);nm.append('a');pr.append(0)
            else: y0=y-float(a)*l
        else:
            c=np.concatenate([2*l if t=='P' else -l for t in names]); cols.append(c);nm.append('alpha');pr.append(0); y0=y-np.concatenate([0*l if t=='P' else 2*l for t in names])
        Z=lambda j,v: np.concatenate([v if j==jj else 0*v for jj in range(nq)])
        for j,t in enumerate(names):
            for u in us: cols.append(Z(j,1.*(io==u)));nm.append(None);pr.append(0)
            for q in range(1,len(ms)): cols.append(Z(j,1.*(mi==q)));nm.append(f'A{t}[{ms[q]}]');pr.append(0)
            for tt in terms:
                t_,p=(tt.split('~')+['0'])[:2]
                for q in range(len(ms)): cols.append(Z(j,basis(t_)*(mi==q)));nm.append(f'{t_}{t if nq>1 else ""}[{ms[q]}]');pr.append(float(p))
        Q=np.array(cols).T; pr=np.array(pr); g=np.array([1/p**2 if p>0 else 0 for p in pr]); best=None; f=(16/L)**ww; Dn=np.equal.outer(io,io)*np.outer(f,f); Dn=np.kron(np.eye(nq),Dn)
        for sd in sds:
            V=C+sd**2*Dn; Vi=np.linalg.inv(V); F=Q.T@Vi@Q+np.diag(g); Fi=np.linalg.inv(F); p=Fi@(Q.T@Vi@y0); r=y0-Q@p; c2=r@Vi@r+(p**2*g).sum(); reml=c2+np.linalg.slogdet(V)[1]+np.linalg.slogdet(F)[1]+2*np.log(pr[pr>0]).sum()
            if best is None or reml<best[0]: best=(reml,c2,p,np.sqrt(np.diag(Fi)),sd,r,np.sqrt(np.diag(C)))
        if obs=='G' or w: break
        a1=float(np.clip(best[2][0],.05,.45)); 
        if abs(a1-al)<1e-5: break
        al=a1
    reml,c2,p,e,sd,r,er=best; nd=len(y)-sum(1 for v in pr if v==0)
    o=dict(c2=c2,nd=nd,reml=reml,sd=sd,p={m:(v,q) for m,v,q in zip(nm,p,e) if m},w=ww,n=len(y))
    if verbose:
        z=r/er; od=np.argsort(-abs(z))[:15]
        for i in od: j=i%n; print(f"   {names[i//n]} m={ms[mi[j]]} L={int(L[j])} {''.join(map(str,X.orb[io[j]]))} k={k[j]:.3f} res={r[i]:+.4f} ({z[i]:+.1f})")
        for LL in sorted(set(L)): s=np.tile(L==LL,nq); print(f'   L={int(LL)}: diag chi2 {(z[s]**2).sum():.1f}/{s.sum()}')
    return o
def show(name,o):
    print(f"{name:26s} n={o['n']} chi2/ndf={o['c2']:.1f}/{o['nd']} -2lnREML={o['reml']:.1f} sd={o['sd']} w={o['w']:.3f} | "+' '.join(f'{m}={v:+.4f}({e:.4f})' for m,(v,e) in o['p'].items() if m[0]!='A'))
if __name__=='__main__':
    ar=[a for a in sys.argv[1:] if a[0]!='-']; op={a.split('=')[0]:(a.split('=')+[''])[1] for a in sys.argv[1:] if a[0]=='-'}
    D=int(ar[0]); ms=ar[1].split(','); Ls=[int(v) for v in ar[2].split(',')]; km=float(ar[3]); obs=ar[4]; terms=[t for t in ar[5].split(',') if t]; x=float(ar[6]) if len(ar)>6 else .5
    X=Dyn(D,ms,Ls,x,op.get('--pat','cd')); show(f'{obs} x={x} k<={km}',fit(X,obs,terms,km,a=op.get('--a','2'),w=float(op['--w']) if '--w' in op else None,verbose='-v' in op))
