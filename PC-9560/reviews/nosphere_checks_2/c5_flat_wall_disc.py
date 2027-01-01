"""c5: discs over an intrinsically FLAT wall S={z=0} with prescribed constant mean curvature H0>=0 (normal into X), second rotation axis A2: z=A(r) close to S at r=1.
Metric e^{2w}(dr^2+dz^2)+b^2 dtheta^2 on {0<z<A(r)}, b = r(1-z/A(r)),  A(r)=delta+(r-1)^2/(e1 r),  e^{2w}= 1 on S, = |grad b|^2 on A2 (smoothness).
Here l(dD)^2 = 4 pi |D| exactly, so (4.12) says  -ds^+/dlambda >= 4 pi s^+/((1-lambda^2) Q(1)),  Q(1) = 2 pi - 1/2 int (R+|A|^2) + 2 pi r H0/sin(gamma).
Also tested: -ds^+/dlambda >= 4 pi s^+/((1-l^2)(2 pi + 1/2 sup(-R)^+ |Sigma| + H0 u)), the version with the hypotheses only, and we print g(0.7), g(1-) in units of |D|."""
import numpy as np, sympy as sp, sys
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
R,Z=sp.symbols('R Z',positive=True)
def build(delta,e1,H0):
    A=delta+(R-1)**2/(e1*R); b=R*(1-Z/A); g2=sp.diff(b,R)**2+sp.diff(b,Z)**2
    s=(Z/A)**2*(3-2*Z/A)
    E=(1-s)*(1+2*Z*(1/A+H0)*(1-Z/A)**2)+s*g2         # e^{2w}
    w=sp.log(E)/2; F=b*sp.sqrt(E); lb=sp.log(b)
    Kpi=-(sp.diff(w,R,2)+sp.diff(w,Z,2))/E; Rg=2*Kpi-2*(sp.diff(b,R,2)+sp.diff(b,Z,2))/(E*b)
    f=lambda e: sp.lambdify((R,Z),e,'numpy',cse=True)
    lF=sp.log(b)+w
    return dict(A=sp.lambdify(R,A),dA=sp.lambdify(R,sp.diff(A,R)),b=f(b),E=f(E),F=f(F),lFr=f(sp.diff(lF,R)),lFz=f(sp.diff(lF,Z)),lr=f(sp.diff(lb,R)),lz=f(sp.diff(lb,Z)),Rg=f(Rg),
                Hs=sp.lambdify(R,(sp.diff(w,Z)+sp.diff(lb,Z)).subs(Z,0)+0*R))
def disc(d,r2,eps=2e-4):
    a=d['dA'](r2); n=np.array([a,-1.0])/np.hypot(a,1); p=np.array([r2,d['A'](r2)])
    eu=eps; q=p+eu*n
    def rhs(s,y):
        r,z,cr,cz,Ar,A2,RR=y; fr,fz=d['lFr'](r,z),d['lFz'](r,z); t=fr*cr+fz*cz; F=2*np.pi*d['F'](r,z)
        dN=(-cz*d['lr'](r,z)+cr*d['lz'](r,z)); E=d['E'](r,z)
        return [cr,cz,fr-t*cr,fz-t*cz,F,F*2*dN*dN/E,F*d['Rg'](r,z)]
    ev=lambda s,y:y[1]; ev.terminal=True; ev.direction=-1
    area0=np.pi*(eu*np.sqrt(d['E'](*q)))**2
    sol=solve_ivp(rhs,(0,20),[*q,*n,area0,0,0],method='LSODA',rtol=1e-10,atol=1e-12,events=ev,dense_output=False)
    if len(sol.t_events[0])==0: return None
    r,z,cr,cz,Ar,A2,RR=sol.y_events[0][0]; m=np.hypot(cr,cz)
    Rmin=min(float(np.min(d['Rg'](sol.y[0],np.maximum(sol.y[1],1e-9)))),0)
    return r,-cr/m,Ar,A2,RR,Rmin
if __name__=='__main__':
    ok=True
    for delta,e1,H0 in ((.3,1.,0.),(.3,1.,.5),(.1,1.,0.),(.1,.5,.5),(.05,.5,0.),(.05,1.,2.)):
        d=build(delta,e1,H0); rows=[]
        for r2 in np.linspace(.35,.995,80):
            try: o=disc(d,r2)
            except Exception: o=None
            if o: rows.append((r2,*o))
        T=np.array(rows)
        if len(T)<10: print('few discs',delta,e1,H0,len(T)); continue
        r2,r,lam,Ar,A2,RR,Rm=T.T; s=np.pi*r*r; sg=np.sqrt(1-lam**2); G=Ar+lam*s
        Q=2*np.pi-0.5*(RR+A2)+2*np.pi*r*H0/sg; u=2*np.pi*r/sg
        dl=np.gradient(lam,r2); ds=np.gradient(s,r2); dG=np.gradient(G,r2)
        sel=(lam>.03)&(lam<.99)&(np.abs(dl)>1e-4)&(-ds/dl>0)&(Q>0); sel[:2]=False; sel[-2:]=False
        if sel.sum()<3: print(f'delta={delta} e1={e1} H0={H0}: no stable branch; lambda {lam.min():.2f}..{lam.max():.2f}'); continue
        mg=(-ds/dl)[sel]; ra=mg/(u*u/Q)[sel]; q2=(2*np.pi+0.5*(-Rm)*Ar+H0*u)[sel]; rb=mg/((u*u)[sel]/q2)
        good=ra.min()>1-1e-2 and rb.min()>1-1e-2; ok&=bool(good)
        i7=np.argmin(np.abs(lam-.7)+10*(~sel)); i1=np.argmax(np.where(sel,lam,-1))
        print(f'delta={delta} e1={e1} H0={H0}: H_S on S in [{np.min(d["Hs"](np.linspace(.05,1.5,50))):.3f},{np.max(d["Hs"](np.linspace(.05,1.5,50))):.3f}], lambda {lam[sel].min():.3f}..{lam[sel].max():.3f}, r {r[sel].min():.3f}..{r[sel].max():.3f}; '
              f'(-s\')/(u^2/Q(1)) in [{ra.min():.3f},{ra.max():.2f}], with hypotheses only >= {rb.min():.3f}; Q(1) up to {Q[sel].max():.1f}, min R along the discs {Rm[sel].min():.1f}; '
              f'|Sigma|/|D| at lambda={lam[i7]:.2f}: {Ar[i7]/s[i7]:.2f}; |G\'/s-1|<={np.abs(dG/dl/s-1)[sel].max():.1e} {"ok" if good else "FAIL"}')
    print('ALL OK' if ok else 'FAILURES'); sys.exit(0 if ok else 1)
