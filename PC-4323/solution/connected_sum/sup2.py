"""Rigorous upper bounds, for all a in I, of the quantities used in the nonlinear estimate (uniform grid; no sharpness needed).  Output sup2.json"""
import cover as C, fields as FF, json, sys, time
from fields import *
def ev2(c,z_too=True):
    tri,X,Sv,k=c; cp=X[0]!='r'; S=C.getS(None,cp); xi,s=C.var(X,1.5,C.P['r0']),C.var(Sv,1.5,C.P['r0']); R=S.derived(S(tri,xi,s,lap=False),lap=False); u=lambda t:float(abs(t).upper())*(1+1e-14); o={}
    if z_too: B,cc=FF.coeffs(R); z=FF.zrho(S,R,B,cc); o=dict(z=u((abs(z[0])**2+abs(z[1])**2+abs(z[2])**2/4).upper().sqrt()))
    if cp: return o
    v,vx,vY,l=FF.rhohat(R); C_=R['C']; rw=(C_*C_+1+arb(1)/4).sqrt(); o.update(phi1=u((R['gp'][0]**2+R['gp'][1]**2).upper().sqrt()),th1=u(arb(R['t2'].upper()).sqrt()),rh=u(v),drh=u((vx*vx+vY*vY).upper().sqrt()),phib=u(R['phi']),k=u(R['ee_rho']*rw)); return o
def ev3(c): return ev2(c,False)          # cells with xi<=1/16 : z_rho is bounded there by its maximum on |xi|=1/16
if __name__=='__main__':
    t0=time.time(); n=128; D=FF.load('ubar.json')
    with Pool(int(sys.argv[1]),initializer=C.init,initargs=(dict(rho=1.5,zs=1.05,r0=1/16,t=arb(0,1),what=(),keys=()),)) as pool: v=pool.map(ev2,C.grid(('r',n),('r',n),i0=n//16),chunksize=64)+pool.map(ev2,C.grid(('0',96),('r',n)),chunksize=64); w=pool.map(ev3,[(t,('r',i,n),('r',j,n),None) for t in (1,2) for i in range(n//16) for j in range(n)],chunksize=64)
    o={k:fmax(r[k] for r in v+w if k in r) for k in ('z','phi1','th1','rh','drh','phib','k')}; store('sup2.json','sup2.py',**o); print(o,'cells',len(v)+len(w),'[%.0fs]'%(time.time()-t0))
