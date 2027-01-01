"""Transition line in the thermodynamic limit (solution.md 5.1 / 6.3).  Linear fit of s*_N in 1/N.
Two kinds of temperatures:
(A) runs with improved proposals exist for at least four sizes (scalar: adapted guide, aq = 1; tensorial: key 'imp'): main fit = all sizes L >= 8 of these runs (population and guide: rule of make_tables.py).
    Comparison fits: the sizes L <= 16 only (least sensitive to the population) and the sizes L >= 12 only (least sensitive to terms of order 1/N^2).
(B) otherwise: main fit = L = 8, 12, 16, comparison fit = all sizes L >= 8 (older runs; at L >= 20 the finite population lowers ln rho~).
Error of each point: statistical error and population error in quadrature.  Population error of the runs (A): half the change of ln rho~ from M to 4M (up to M = 4800, guide exponent used in the tables) at the two largest sizes where both exist, scaled with N/M;
at temperatures without such a pair the largest value of the other temperatures is used.
Error of the result: error of the main fit (times sqrt(chi2/dof) if that is larger than 1) in quadrature with half the largest difference to a comparison fit.   usage: extrapolate.py [scalar|tensor]"""
import sys,numpy as np, make_tables as mt
w=sys.argv[1] if len(sys.argv)>1 else 'scalar'; R=mt.load(*mt.SC) if w=='scalar' else mt.load(*mt.TE); LS=(8,12,16,20,24,32,48,64)
new=lambda r:bool(r.get('aq')) or bool(r.get('imp'))
def size(v):
    x=np.array([1/q[0]**2 for q in v]); y=np.array([q[1] for q in v]); e=np.array([q[2] for q in v]); A=np.c_[np.ones(len(x)),x]/e[:,None]; C=np.linalg.inv(A.T@A); c=C@A.T@(y/e); chi=((y-c[0]-c[1]*x)**2/e**2).sum()/max(1,len(x)-2); return c[0],np.sqrt(C[0,0]*max(1,chi)),c[1],chi
def pop():
    """population error of ln rho~: e_pop(L,M,T) = c(T) N 4800/M; c = half the change of ln rho~ from M to 4M (guide exponent used in the tables, +-.015) at the two largest sizes where both exist"""
    c={}
    for T in mt.Ts(R):
        Q=[r for r in R if new(r) and r['T']==T and r['e']==0]; v=[]
        for L in LS:
            if not any(r['L']==L for r in Q): continue
            a0=mt.best(Q,T,L,0)['a']; g={}
            for q in mt.groups(Q,T,L,0):                       # groups are sorted by ln rho~
                if abs(q['a']-a0)<.0151: g.setdefault(q['M'],q)
            P=[M for M in sorted(g) if M<=4800 and M/4 in g]
            if P: v.append(max(0.,g[P[-1]]['l']-g[P[-1]/4]['l'])/2/L**2*P[-1]/4800)
        if v: c[T]=np.mean(v[-2:])
    return c
def rows():
    out=[]; cp=pop()
    for T in mt.Ts(R):
        if T is not None and T<.15: continue
        cT=cp.get(T,max(cp.values()) if cp else 0.); get=lambda Q:[(L,b['l'],float(np.hypot(max(b['e'],2e-4),cT*L*L*(4800/b['M'] if new(Q[0]) else 0.)))) for L in LS for b in [mt.best(Q,T,L,0)] if b]
        v=get([r for r in R if new(r)]); A=len(v)>=4
        if not A: v=get(R)
        s=[q for q in v if q[0]<=16]; m=v if A else s; alt=([s] if len(s)>=3 else [])+[[q for q in v if q[0]>=12]] if A else ([v] if len(v)>len(s) else [])
        if len(m)<3: continue
        a,ea,c,chi=size(m); d=[size(q)[0]-a for q in alt if len(q)>=3]; out.append(dict(T=T,l=a,e=float(np.hypot(ea,.5*max([abs(x) for x in d]+[0]))),estat=float(ea),c=c,chi=chi,kind='A' if A else 'B',Ls=[q[0] for q in m],alt=d,res=[(q[0],q[1]-a-c/q[0]**2,q[2]) for q in v]))
    return out
def trows():
    """tensorial model (6.3).  Points: make_tables.point, i.e. for every (T,L,M) the mean m over the good guides plus the population correction c=D/2; the error contains c itself.
      main fit:    m+c = a + c1/N,  the largest population of every size L >= 8 (M >= 2400; all M where this leaves less than three sizes)
      comparison:  (1) the same with all populations M >= 2400;   (2) all M;   (3) without the correction, population term fitted instead: m = a + c1/N - b N/M  (N/M < .3).
    Error of a: error of the fit (times sqrt(chi2/dof) if that is larger than 1) in quadrature with half the largest difference to a comparison fit."""
    Q=[r for r in R if r.get('imp')==2 and r['e']==0 and r['rc']==0]; out=[]
    def lin(A,y,e): A=np.asarray(A)/e[:,None]; C=np.linalg.inv(A.T@A); s=C@(A.T@(y/e)); x2=float(((A@s-y/e)**2).sum()/max(1,len(y)-len(s))); return s,np.sqrt(np.diag(C)),x2
    for T in mt.Ts(Q):
        if T is not None and T<.15: continue
        V=[dict(p,L=L) for L in LS if L>=8 for M in sorted({r['M'] for r in Q if r['T']==T and r['L']==L}) for p in [mt.point(Q,T,L,M)] if p]; B=[v for v in V if v['M']>=2400]; B=B if len({v['L'] for v in B})>=3 else V; A=[v for v in B if v['M']==max(q['M'] for q in B if q['L']==v['L'])]
        if len({v['L'] for v in A})<3: continue
        ar=lambda v,k: np.array([q[k] for q in v]); fit=lambda v: lin(np.c_[np.ones(len(v)),1/ar(v,'L')**2],ar(v,'l'),np.hypot(ar(v,'e'),2e-4)); s,es,x2=fit(A); alt=[fit(v)[0][0]-s[0] if len(v)>len(A) else None for v in (B,V)]
        U=[v for v in V if v['L']**2/v['M']<.3]; alt.append(None)
        if len({v['L'] for v in U})>=3 and len(U)>=4: eu=np.sqrt(np.maximum(ar(U,'e')**2-ar(U,'c')**2,0)+4e-8); alt[2]=lin(np.c_[np.ones(len(U)),1/ar(U,'L')**2,-ar(U,'L')**2/ar(U,'M')],ar(U,'m'),eu)[0][0]-s[0]
        ea=es[0]*max(1,x2)**.5; out.append(dict(T=T,l=float(s[0]),e=float(np.hypot(ea,.5*max([abs(z) for z in alt if z is not None]+[0]))),estat=float(ea),c=float(s[1]),ec=float(es[1]*max(1,x2)**.5),chi=x2,n=len(A),kind='T',Ls=sorted({v['L'] for v in A}),alt=alt,res=[(v['L'],v['l']-s[0]-s[1]/v['L']**2,v['e']) for v in A]))
    return out
_rows=rows
def rows(): return trows() if any(r.get('imp')==2 for r in R) else _rows()
if __name__=='__main__':
    if any(r.get('imp')==2 for r in R):
        print('| T | sizes | s*(N → ∞) | log ρ̃ = s*−log T | slope in 1/N | χ²/dof | comparison fits minus main fit (10⁻⁴): all M ≥ 2400 / all M / uncorrected, −bN/M |'); print('|'+'---|'*7)
        for r in rows():
            t=np.log(r['T']) if r['T'] else 0; E=max(1,round(1e4*r['e'])); print('| %s | %s | %s | %.4f(%.0f) | %.2f(%.0f) | %.1f | %s |'%(mt.f(r['T']),', '.join('%d'%L for L in r['Ls']),'%.4f(%.0f)'%(t+r['l'],E) if r['T'] else '—',r['l'],E,r['c'],max(1,1e2*r['ec']),r['chi'],' / '.join('—' if x is None else '%+.0f'%(1e4*x) for x in r['alt'])))
        sys.exit()
    print('| T | sizes in the fit | s*(N → ∞) | log ρ̃ = s*−log T | slope in 1/N | χ²/dof | comparison fits minus main fit (10⁻⁴) | largest L: value minus fit (10⁻⁴) |'); print('|'+'---|'*8)
    for r in rows():
        t=np.log(r['T']) if r['T'] else 0; E=max(1,round(1e4*r['e'])); q=r['res'][-1]
        print('| %s | %s | %s | %.4f(%.0f) | %.2f | %.1f | %s | %s |'%(mt.f(r['T']),', '.join('%d'%L for L in r['Ls']),'%.4f(%.0f)'%(t+r['l'],E) if r['T'] else '—',r['l'],E,r['c'],r['chi'],', '.join('%+.0f'%(1e4*x) for x in r['alt']) or '—','L = %d: %+.0f(%.0f)'%(q[0],1e4*q[1],1e4*q[2])))
