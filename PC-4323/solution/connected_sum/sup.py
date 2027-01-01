"""Rigorous upper bounds of the coefficient fields on the closed domain D for all a in [a0-delta,a0+delta]  (adaptive subdivision, ball arithmetic).
Output sup.json: beta_T, gamma_T, beta_P, gamma_P (operator norms with the weights w), m_star, radial profile k, further sup norms."""
import fields as FF, json, sys, time
from fields import *
W=tuple(arb(v) for v in WEIGHTS); R0=arb(fmpq(*R0_)); BET=arb(BET_); NB=70       # weights, cut-off radius, chi=exp(-BET rho^2), number of bins of [0,R0]
D=FF.load('ubar.json'); S=None
def init():
    global S; S=FF.sol(D,t=arb(0,1),zs=1+arb(2)**(-20))
def up(v): return float(v.upper())*(1+1e-14)
def opn(B,q):       # upper bound of the operator norm of the 3x2 matrix (w_i B_iq)
    g=[[0,0],[0,0]]
    for wi,r in zip(W,'TPL'): v=B[r+q]; g[0][0]+=(wi*v[0])**2; g[1][1]+=(wi*v[1])**2; g[0][1]+=wi*wi*v[0]*v[1]
    dd=(g[0][0]-g[1][1])/2; r=dd*dd+g[0][1]*g[0][1]; need(r.is_finite(),'non-finite value in opn'); r=arb(r.upper()) if r.lower()<0 else r; return ((g[0][0]+g[1][1])/2+r.sqrt()).upper().sqrt()
def vals(c):
    """c=(tri,i,j,n): cell xi in [i,i+1]/n, s in [j,j+1]/n ; returns upper bounds of all quantities, and the range of rho"""
    tri,i,j,n=c; xi=arb(fmpq(2*i+1,2*n))+arb(0,1)*fmpq(1,2*n); s=arb(fmpq(2*j+1,2*n))+arb(0,1)*fmpq(1,2*n)
    R=S.derived(S(tri,xi,s,lap=False),lap=False); B,cc=FF.coeffs(R); cs=lambda q:sum((wi*cc[r+q])**2 for wi,r in zip(W,'TPL')).upper().sqrt(); C=R['C']; rw=((W[0]*C)**2+W[1]**2+W[2]**2).sqrt(); rho=R['rho']; rhu=arb(rho.upper()); rhl=arb(max(0,rho.lower())); er=R['ee_rho']; chi=(-BET*rhl*rhl).exp(); chl=(-BET*rhu*rhu).exp()
    near=er*rw*BET*rhu; far=er*rw/rhl if rhl>0 else None                                              # ee(1-chi)<=ee rho^2 BET
    if rhu<R0: ms=near if far is None else min(near,far*(1-chl),key=up)
    else: ms=far
    return dict(bT=up(opn(B,'T')),cT=up(cs('T')),bP=up(opn(B,'P')),cP=up(cs('P')),ms=up(ms),kk=up(er*rw*chi),phi1=up((R['gp'][0]**2+R['gp'][1]**2).upper().sqrt()),th1=up(R['t2'].upper().sqrt()),er=up(er),ka=up(abs(R['V2s'][0])+abs(R['V2s'][1])),phimax=up(abs(R['phi'])),r0=float(rhl.lower())*(1-1e-14),r1=float(rhu.upper())*(1+1e-14))
def prof_cell(c):
    tri,i,j,n=c; xi=arb(fmpq(2*i+1,2*n))+arb(0,1)*fmpq(1,2*n); s=arb(fmpq(2*j+1,2*n))+arb(0,1)*fmpq(1,2*n); x,xa,Y,rho,cx,cY=S.geom(tri,xi,s); rhl=arb(max(0,rho.lower())); r0,r1=float(rhl.lower())*(1-1e-14),float(rho.upper())*(1+1e-14)
    if r0>.7: return None
    R=S.derived(S(tri,xi,s,lap=False),lap=False); C=R['C']; rw=((W[0]*C)**2+W[1]**2+W[2]**2).sqrt(); return r0,r1,up(R['ee_rho']*rw*(-BET*rhl*rhl).exp())
def profile(pool,n):
    v=[r for r in pool.map(prof_cell,[(t,i,j,n) for t in (1,2) for i in range(n) for j in range(n)],chunksize=64) if r]; p=[0.]*NB; need(allfinite(v),'profile')
    for r0,r1,k in v:
        for b in range(max(0,int(r0*100)-1),min(NB,int(r1*100)+2)):
            if r0<=(b+1)/100+1e-12 and r1>=b/100-1e-12: p[b]=max(p[b],k)
    assert all(q>0 for q in p); return p
def adapt(pool,n0,tol,deep):
    """tol: relative excess allowed for the quantities in KEY; the profile k(rho) needs only cells of size n0 and one refinement"""
    KEY=('bT','cT','bP','cP','ms'); cells=[(t,i,j,n0) for t in (1,2) for i in range(n0) for j in range(n0)]; done={k:0. for k in KEY}; low={k:0. for k in KEY}; oth={}; prof=[0.]*NB; tot=0
    for lev in range(deep):
        v=pool.map(vals,cells,chunksize=32); tot+=len(cells); nxt=[]
        need(allfinite(v),'non-finite value')
        if lev==1 or lev==0:
            # profile and crude bounds from the uniform grids of level 0/1 (level 1 = all cells once refined)
            if lev==1:
                for r in v:
                    for b in range(NB):
                        if r['r0']<=0.7*(b+1)/NB+1e-12 and r['r1']>=0.7*b/NB-1e-12: prof[b]=max(prof[b],r['kk'])
                for k in ('phi1','th1','er','ka','phimax'): oth[k]=max(r[k] for r in v)
                oth['ko']=max([r['kk'] for r in v if r['r1']>=.7])
        for k in KEY: low[k]=max(low[k],max(r[k] for r in v)*(0 if lev<2 else 0))
        yield_=None
        if lev==0: nxt=[(t,2*i+p,2*j+q,2*n) for t,i,j,n in cells for p in (0,1) for q in (0,1)]
        else:
            for c,r in zip(cells,v):
                if any(r[k]>TARGET[k] for k in KEY): t,i,j,n=c; nxt+=[(t,2*i+p,2*j+q,2*n) for p in (0,1) for q in (0,1)]
                else:
                    for k in KEY: done[k]=max(done[k],r[k])
        print('level',lev,'cells',len(cells),'to refine',len(nxt)//4,'[%.0fs]'%(time.time()-T0)); sys.stdout.flush(); cells=nxt
        if not cells: break
    need(not cells,'target not reached'); return done,oth,prof
if __name__=='__main__':
    T0=time.time(); TARGET=dict(bT=4.45,cT=11.9,bP=5.8,cP=19.9,ms=2.7)
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 12,initializer=init) as pool: done,oth,prof=adapt(pool,32,.03,9); prof=profile(pool,256)
    out=dict(w=WEIGHTS,R0=R0_,beta=BET_,**done,**oth,profile=prof); store('sup.json','sup.py',**out); print({k:(round(v,4) if isinstance(v,float) else v) for k,v in out.items() if k!='profile'}); print([round(p,3) for p in prof]); print('[%.0fs]'%(time.time()-T0))
