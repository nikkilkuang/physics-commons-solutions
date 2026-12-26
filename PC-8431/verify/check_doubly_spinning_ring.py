#!/usr/bin/env python3
"""Independent exact test: the balanced black ring with two angular momenta (Pomeransky-Sen'kov, hep-th/0612005), nonextremal AND extremal (lambda=2 sqrt(nu)).
It has one finite axis rod next to the horizon and p=0, c_-=c_+=1.  In the metric below d_psi vanishes at x=+-1 (S^2 direction) and d_phi at y=-1 (S^1 direction), so in our labelling m_2=d_psi, m_1=d_phi; rods from left to right: d_psi, H, d_psi, d_phi.

1. the transcribed metric satisfies det g=-rho^2 and the vacuum equation (2.2) (finite differences at random points, 40 digits)
2. the axis solution (2.10) for the same rod lengths and spins (found by the solver, refined to 100 digits) reproduces: mass, c_+=1, closure c_n=1, R_-, R_+ and the metric on I_0 and I_2
   - in the extremal case with the gluing matrix K of Lemma 7 in place of R_h
3. inequality (b): R_-R_+ >= 8M/(3 pi); in this family R_-R_+/(8M/3pi)=(1+lambda+nu)/(2 lambda), so (b) is equivalent to the known condition lambda<=1+nu
   (symbolic(): exact identity with sympy, using 1+lambda y_h+nu y_h^2=0:  R_-=2k(1-y_h)/|1+y_h|,  R_+=2k(1-nu y_h)/(1+nu y_h))
"""
import mpmath as mp, numpy as np
from axis_solver import solve, solve_degenerate
from verify_highprec import Sol, laurent, adjinv, mul, q, outer
from ps_ring import funcs
mp.mp.dps=100
bad=0; worst=mp.mpf(0)
def chk(name,err,tol):
    global bad,worst
    err=abs(err); worst=max(worst,err)
    if err>tol: bad+=1; print('   FAILED',name,mp.nstr(err,3))
def field_equation(G,g,rho2,x,y):
    """d_x(rho sqrt(G(x)/-G(y)) g_x g^-1)+d_y(rho sqrt(-G(y)/G(x)) g_y g^-1)=0  (conformally invariant form of (2.2))"""
    h=mp.mpf(10)**(-20); dx=lambda f,x,y:(f(x+h,y)-f(x-h,y))/(2*h); dy=lambda f,x,y:(f(x,y+h)-f(x,y-h))/(2*h)
    A=lambda x,y:mp.sqrt(rho2(x,y)*G(x)/-G(y))*dx(g,x,y)*adjinv(g(x,y)); B=lambda x,y:mp.sqrt(rho2(x,y)*-G(y)/G(x))*dy(g,x,y)*adjinv(g(x,y))
    a=dx(A,x,y); b=dy(B,x,y); return mp.mnorm(a+b,'f')/(mp.mnorm(a,'f')+mp.mnorm(b,'f'))
print("Pomeransky-Sen'kov ring: lambda, nu, k | mu^2 | c_+ -1, c_n -1 | R_-R_+/(8M/3pi) >= 1")
rng=np.random.default_rng(3)
sets=[('.7','.05','1',0),('.9','.15','.8',0),('1.2','.3','1',0),('.35','.01','1.3',0),('.55','0','1',0),(None,'.04','1',1),(None,'.2','.7',1),(None,'.5','1',1),(None,'.005','1.2',1)]
for la,nu,k,ext in sets:
    nu=mp.mpf(nu); k=mp.mpf(k); la=2*mp.sqrt(nu) if ext else mp.mpf(la); G,g,rho2,z=funcs(la,nu,k)
    yh=-1/mp.sqrt(nu) if ext else (-1/la if nu==0 else (-la+mp.sqrt(la**2-4*nu))/(2*nu))
    for _ in range(3):
        x=mp.mpf(rng.uniform(-.9,.9)); y=-1+(yh+1)*mp.mpf(rng.uniform(.1,.9)); chk('det g=-rho^2',mp.det(g(x,y))/rho2(x,y)+1,1e-60); chk('field equation',field_equation(G,g,rho2,x,y),1e-30)
    z1=k**2*(2-la+yh*(la-2*nu))/((1+yh)*(1-nu)); z2=k**2*(2+la+yh*(la+2*nu))/((1-yh)*(1-nu)); z3=k**2
    if ext: chk('horizon is a point',z1-z2,1e-80)
    root=mp.sqrt((1+nu)**2-la**2); mu2=4*k**2*la/(1-la+nu)          # M=3 pi k^2 lambda/(1-lambda+nu)
    S1=4*k**3*mp.pi*la*mp.sqrt(nu)*root/((1-nu)**2*(1-la+nu)); S2=2*k**3*mp.pi*la*(1+la-6*nu+la*nu+nu**2)*root/((1-nu)**2*(1-la+nu)**2); chi=[4*S2/mp.pi,4*S1/mp.pi]
    l=[mp.mpf(0) if ext else z2-z1,z3-z2]; r=(solve_degenerate if ext else solve)([],[0],[float(a) if a else 1. for a in l],[float(a) for a in chi])
    if r is None: print('   no solution found by the solver',la,nu); bad+=1; continue
    s=Sol(r['x'],l,chi,r['V'],0); res=s.refine(); chk('symmetry of F_0',res,1e-90); e2=[mp.mpf(0),mp.mpf(0),mp.mpf(1)]; e1=[mp.mpf(0),mp.mpf(1),mp.mpf(0)]; xi=[mp.mpf(1),s.Om[0],s.Om[1]]; dt=[mp.mpf(1),mp.mpf(0),mp.mpf(0)]
    # Omega_i from the metric: g(xi,m_i)=0 at the horizon
    if not ext: gh=g(mp.mpf('.3'),yh); chk('Omega: g(xi,.)=0 on the horizon',max(abs(t) for t in mul(gh,xi)),1e-60)
    else: gh=g(mp.mpf('.3'),yh*(1-mp.mpf(10)**(-40))); chk('Omega: g(xi,.)->0 on the horizon',max(abs(t) for t in mul(gh,xi)),1e-30)
    chk('mass',s.l[0]+(s.Om[0]*chi[0]+s.Om[1]*chi[1])/2-mu2,1e-60)
    # axis functions f_j, F_j
    def Pinv(j,k_):                                                  # P_j^{-1}, P_j=X_0^{-1}R_1..R_{j-1}X_j(z_j)
        v={1:xi,2:e2,3:e1}[j]; b={1:dt,2:e2,3:e1}[j]; return adjinv(s.left(j-1,k_)*(-mp.eye(3)+outer([(2*(k_-s.z[j-1])+1)*a for a in b],v)))
    FF=lambda j,k_:s.F0(k_) if j==0 else (lambda M:M*s.F0(k_)*M.T)(Pinv(j,k_)); vec={0:e2,1:xi,2:e2,3:e1}; f=lambda j,k_:q(FF(j,k_),vec[j],vec[j])
    L=s.z[-1]; rs=lambda j,i,o:laurent(lambda k_:f(j,k_),s.z[i],L/50 if ext else min(l)/50,(o,))[o]
    if ext:                                                          # c_+ from the right end: c_n=1, corner relation at z_3
        cp2=abs(rs(3,2,-1)/rs(2,2,-1)); chk('c_+=1',cp2-1,1e-60); Nm=rs(0,0,-2); Np=rs(2,0,-2); a=laurent(lambda k_:s.F0(k_)[0,0],s.z[0],L/50,(-2,))[-2]; b=laurent(lambda k_:adjinv(s.F0(k_))[0,0],s.z[0],L/50,(-2,))[-2]
        RL2=b/Nm; RR2=a/Np; cn2=mp.mpf(1)
        chk('c_-^2N_-/a=c_+^2N_+/b',Nm/a-cp2*Np/b,1e-60); chk('c_-^2<=a/(2mu^2N_-)',max(mp.mpf(0),1-a/(2*mu2*Nm)),1e-60)
    else:
        ik2=abs(rs(0,0,-1)/rs(1,0,-1)); cp2=ik2*abs(rs(1,1,-1)/rs(2,1,-1)); cn2=cp2*abs(rs(2,2,-1)/rs(3,2,-1)); chk('c_+=1',cp2-1,1e-60); chk('c_n=1',cn2-1,1e-60)
        A=laurent(lambda k_:s.F0(k_)[0,0],s.z[1],min(l)/50,(-1,))[-1]; B=-laurent(lambda k_:adjinv(s.F0(k_))[0,0],s.z[0],min(l)/50,(-1,))[-1]; RL2=4*B*B/ik2; RR2=4*A*A/ik2; chk('kappa^-2<=2AB/mu^2',max(mp.mpf(0),ik2-2*A*B/mu2),1e-60)
    d=mp.mpf(10)**(-45) if ext else 0; y0=yh*(1-d); ex=lambda x:g(mp.mpf(x),y0)[1,1]; chk('R_-^2 (outer pole x=-1)',RL2/ex(-1)-1,1e-40); chk('R_+^2 (inner pole x=1)',RR2/ex(1)-1,1e-40)
    # metric on the axis rods I_0 (x=-1) and I_2 (x=1) at interior points: g=-F_j+F_j v v^T F_j/f_j
    for t in ('.2','.55','.9'):
        y=-1+(yh+1)*mp.mpf(t)
        for x,j in((mp.mpf(-1),0),(mp.mpf(1),2)):
            zz=z(x,y)-z1; M=FF(j,zz); w=mul(M,vec[j]); gg=-M+outer(w,w)/q(M,vec[j],vec[j]); chk('metric on I_%d'%j,mp.mnorm(gg-g(x,y),'f')/mp.mnorm(g(x,y),'f'),1e-60)
    ratio=mp.sqrt(RL2*RR2)/(2*mu2); chk('(b)',max(mp.mpf(0),1-ratio),0); chk('closed form R_-R_+/(8M/3pi)=(1+lambda+nu)/(2 lambda)',ratio-(1+la+nu)/(2*la),1e-60)
    print('  %-11s lambda=%s nu=%s k=%s | %s | %s %s | %s'%('extremal' if ext else 'nonextremal',mp.nstr(la,5),mp.nstr(nu,4),mp.nstr(k,3),mp.nstr(mu2,8),mp.nstr(mp.sqrt(cp2)-1,2),mp.nstr(mp.sqrt(cn2)-1,2),mp.nstr(ratio,10)),flush=True)
def symbolic():
    import sympy as sp
    nu,Y,k=sp.symbols('nu Y k'); la=-(1+nu*Y**2)/Y; one=sp.Integer(1)
    G=lambda x:(1-x*x)*(1+la*x+nu*x*x); H=lambda x,y:1+la**2-nu**2+2*la*nu*(1-x*x)*y+2*x*la*(1-y*y*nu*nu)+x*x*y*y*nu*(1-la**2-nu**2)
    # at y=y_h, x=+-1: G(x)=G(y)=0, hence F(x,y)=0 and g(m_1,m_1) is only the omega_phi^2 term
    r2=lambda x:sp.factor(-H(Y,x)/H(x,Y)*(2*k*la/H(Y,x)*(1+Y)/(1-la+nu)*(1+la-nu+x*x*Y*nu*(1-la-nu)+2*nu*x*(1-Y)))**2*((1+nu)**2-la**2))
    a=sp.simplify(r2(-one)-(2*k*(1-Y)/(1+Y))**2)==0; b=sp.simplify(r2(one)-(2*k*(1-nu*Y)/(1+nu*Y))**2)==0
    mu2=4*k**2*la/(1-la+nu); c=sp.factor(r2(-one)*r2(one)/(4*mu2**2)-((1+la+nu)/(2*la))**2)==0; g=sp.factor(G(Y))==0
    print('symbolic: R_-^2',a,' R_+^2',b,' R_-R_+/(8M/3pi)=(1+lambda+nu)/(2 lambda)',c); return a and b and c and g
if not symbolic(): bad+=1
print('failures',bad,' worst residual',mp.nstr(worst,3))
