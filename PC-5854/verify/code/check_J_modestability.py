"""J. Mode stability for |s| = 1, |a| = M = 1 in the cases used by PC-980 (solution.md, Section 14).   d = 2w-m, k = wx+2w+d/x, ' = x d/dx, w = omega.
J1: v = (lam-1/4-2k^2-isk')u+2isku' solves (14.1) with -s if u solves it with s.
J2: Phi = x^(1/2-2iw) e^(id/x-iwx) u solves (14.2) if u solves (14.1) with s = -1.
J3: (x^2 d_x^2+b1 d_x+c1) E = L E for the kernel E = exp(2iw(1+q)x), with L from (14.3).
J4: h = (1+q) q^(-2iw) G solves (14.5) if LG = 0; derivative (14.6) of the current Im(h_rho conj(w h)).   J5: indices of L at q = 0; the two powers at infinity.
J6: V in terms of Lambda = lam-5/4-w^2+2mw, and Im(conj(w)V) = Im(w)[|w|^2(1+q)(8q^2+11q+4)+b q(1+q)+q^2], b = -Im(conj(w)Lambda)/Im(w).
J7: Lambda for an eigenvector of (a compression of) A(w); w d is not in [0,oo) for Im w > 0.
J8 (numerical): the transform itself. For Im w > 0 let u be the solution of (14.1), s = -1, that decays at infinity; then Phi(0) != 0 in general and
    partial integration gives LG = 2id Phi(0) instead of (14.3), for every q.
J9 (numerical): current at both ends for real w with wd > 0: 2|w|(wd)^(1/2)(|c_sig|^2-|c_-sig|^2) = -2w^2|G(0)|^2, sig = sgn w, for the solution G of LG = 0 that is smooth at q = 0."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp, quad
x,q=sp.symbols('x q',positive=True); w,m,lam=sp.symbols('omega m lambda'); I=sp.I; H=sp.Rational; ok=True
d=2*w-m; k=w*x+2*w+d/x; Dx=lambda f: x*sp.diff(f,x)
def show(n,e):
    global ok
    z=sp.simplify(sp.expand(sp.together(sp.expand(e)))); ok&=(z==0); print(n,'residual:',z,flush=True)
u0,u1=sp.symbols('u0 u1')                                                                    # u and u'
for s in (1,-1):
    pot=k**2-lam+2*I*s*Dx(k); D=lambda c:(Dx(c[0])-pot*c[1],c[0]+Dx(c[1]))                   # c = (c0,c1) stands for c0 u + c1 u'
    v=(lam-H(1,4)-2*k**2-I*s*Dx(k),2*I*s*k); v2=D(D(v)); pm=k**2-lam-2*I*s*Dx(k); show('J1 s=%2d'%s,(v2[0]+pm*v[0])*u0+(v2[1]+pm*v[1])*u1)
s=-1; pot=k**2-lam+2*I*s*Dx(k); D=lambda c:(Dx(c[0])-pot*c[1],c[0]+Dx(c[1])); lg=H(1,2)-2*I*w-I*d/x-I*w*x      # Phi = F u, F'/F = lg
P=lambda c:(D(c)[0]+lg*c[0],D(c)[1]+lg*c[1]); f0=(sp.Integer(1),sp.Integer(0)); mul=lambda a,c:(a*c[0],a*c[1])  # ' acting on F(c0 u+c1 u'), divided by F
b1=2*((2-2*I*w)*x-I*d-I*w*x**2); c1=H(9,4)-lam-6*I*w-6*I*w*x; dx=lambda c: mul(1/x,P(c))
e=[a-b+c for a,b,c in zip(dx(dx(mul(x**2,f0))),dx(mul(b1,f0)),mul(c1,f0))]; show('J2      ',e[0]*u0+e[1]*u1)
kp=2*I*w*(1+q); a2,a1,a0=q*(1+q),(1-4*I*w)*(1+q)+3*q,H(9,4)-lam-6*I*w+4*w*d*(1+q)                               # L = a2 d_q^2+a1 d_q+a0
show('J3      ',x**2*kp**2+b1*kp+c1-(a2*(2*I*w*x)**2+a1*2*I*w*x+a0))
G0,G1=sp.symbols('G0 G1'); Dq=lambda c:(q*(1+q)*(sp.diff(c[0],q)-c[1]*a0/a2),q*(1+q)*(c[0]+sp.diff(c[1],q)-c[1]*a1/a2)); lh=q-2*I*w*(1+q)   # Dh = F(D+lh), F = (1+q)q^(-2iw)
Hh=lambda c:(Dq(c)[0]+lh*c[0],Dq(c)[1]+lh*c[1]); V=4*w**2*(1+q)**2+4*w*d*q*(1+q)**2+(H(5,4)-lam)*q*(1+q)-q**2
e=Hh(Hh(f0)); show('J4      ',(e[0]+V*f0[0])*G0+(e[1]+V*f0[1])*G1)
hr,hi,pr,pi_,Vr,Vi,ar,ai=sp.symbols('h_r h_i p_r p_i V_r V_i a_r a_i',real=True); hh,pp,VV,ww=hr+I*hi,pr+I*pi_,Vr+I*Vi,ar+I*ai; cj=sp.conjugate      # p = h_rho, h_rhorho = -V h, w = a_r+i a_i
show('J4 (14.6)',sp.im(sp.expand(-VV*hh*cj(ww*hh)))+sp.im(sp.expand(pp*cj(ww*pp)))+sp.im(sp.expand(cj(ww)*VV))*(hr**2+hi**2)+ai*(pr**2+pi_**2))
n,mu,S=sp.symbols('n mu S'); show('J5 q=0  ',n*(n-1)+a1.subs(q,0)*n-n*(n-4*I*w))
t=sp.symbols('t',positive=True); W=t**(2*mu)*sp.exp(4*I*S*t); dq=lambda g: sp.diff(g,t)/(2*t); T=lambda g: sp.expand(sp.simplify(g/W))                       # q = t^2, S^2 = w d
r=sp.expand(sp.simplify(sp.expand(a2.subs(q,t**2)*T(dq(dq(W)))+a1.subs(q,t**2)*T(dq(W))+a0.subs(q,t**2)))); r=sp.expand(r.subs(w*m,2*w**2-S**2)); r=sp.expand(r.subs(m,(2*w**2-S**2)/w))
show('J5 inf t^2',r.coeff(t,2)); show('J5 inf t^1',sp.simplify(r.coeff(t,1)/S)-(4*I*mu+8*w+7*I)); print('   coefficient of t^1 vanishes for mu =',sp.solve(4*I*mu+8*w+7*I,mu))
La=sp.symbols('Lambda'); V2=w**2*(1+q)*(8*q**2+11*q+4)-2*m*w*q*(1+q)*(1+2*q)-La*q*(1+q)-q**2; show('J6 V    ',V.subs(lam,La+H(5,4)+w**2-2*m*w)-V2)
wr,mr,lr,li=sp.symbols('w_r m_r L_r L_i',real=True); wi=sp.symbols('w_i',positive=True); wc=wr+I*wi; Lc=lr+I*li
im=sp.im(sp.expand((wr-I*wi)*V2.subs({w:wc,m:mr,La:Lc}))); b=-sp.im(sp.expand((wr-I*wi)*Lc))/wi; show('J6 Im   ',im-wi*((wr**2+wi**2)*(1+q)*(8*q**2+11*q+4)+b*q*(1+q)+q**2))
A0,th,ss=sp.symbols('A_0 theta s'); show('J7 Lambda',(A0+w**2*sp.sin(th)**2+2*ss*w*sp.cos(th)-2*m*w)-H(5,4)-w**2+2*m*w-(A0-H(5,4)-w**2*sp.cos(th)**2+2*ss*w*sp.cos(th)))
wd=sp.expand(wc*(2*wc-mr)); show('J7 Im wd',sp.im(wd)-wi*(4*wr-mr)); print('   for w_r = m/4: wd =',sp.expand(wd.subs(wr,mr/4)))
def J8(wn,mn,ln):
    """Phi_yy-(1+2c)Phi_y+(q0+c+c^2-c')Phi = 0, y = log x, c = (log of the factor F x^(-1/2))' ; start from the series Phi = x(1+c1/x+...) at x = 400"""
    dn=2*wn-mn; al,be,ga=-2j*wn,1j*dn,-1j*wn; Ln=ln-.25; Kc={1:wn,0:2*wn,-1:dn}; cc={1:ga,0:al,-1:-be}; a1={1:2*ga,0:1+2*al,-1:-2*be}; b={}
    def add(e,v): b[e]=b.get(e,0)+v
    for e1,v1 in Kc.items():
        add(e1,2j*v1)
        for e2,v2 in Kc.items(): add(e1+e2,v1*v2)
    for e1,v1 in cc.items():
        add(e1,v1)
        for e2,v2 in cc.items(): add(e1+e2,v1*v2)
    add(1,-4j*wn-ga); add(0,-4j*wn-Ln); add(-1,-be); lead=abs(b.pop(2)); cs=[1.+0j]
    for n_ in range(1,14):
        S=0; tp=2-n_
        for j,cj in enumerate(cs): e=1-j; S+=cj*((e*e if e==tp else 0)-e*a1.get(tp-e,0)+b.get(tp-e,0))
        cs.append(-S/(b[1]-(1-n_)*a1[1]))
    ser=lambda c,p: sum(v*p**e for e,v in c.items()); y1,y0=np.log(400.),np.log(2e-3); p=np.exp(y1)
    so=solve_ivp(lambda y,Y:[Y[1],ser(a1,np.exp(y))*Y[1]-ser(b,np.exp(y))*Y[0]],[y1,y0],[sum(cj*p**(1-j) for j,cj in enumerate(cs)),sum(cj*(1-j)*p**(1-j) for j,cj in enumerate(cs))],method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
    Phi=lambda y: so.sol(y)[0]; e1,e2,e3=(Phi(y0+np.log(j)) for j in (1,2,4)); Ph0=(8*e1-6*e2+e3)/3; x0=2e-3; A=2j*wn; out=[]      # Phi(0) by extrapolation
    for Q in (.5,2.,5.):
        c2,c1,c0=Q*(1+Q),(1-4j*wn)*(1+Q)+3*Q,2.25-ln-6j*wn+4*wn*dn*(1+Q)
        F=lambda y: (c2*(A*np.exp(y))**2+c1*A*np.exp(y)+c0)*np.exp(A*(1+Q)*np.exp(y))*Phi(y)*np.exp(y)                              # L acting on the kernel, times Phi
        J=sum(fc*quad(lambda y: part(F(y)),u,v,limit=400,epsabs=1e-12,epsrel=1e-10)[0] for part,fc in ((np.real,1),(np.imag,1j)) for u,v in ((y0,-2),(-2,0),(0,2),(2,y1)))
        out.append(abs((J+c0*(Ph0+e1)/2*x0+(c1*A+c0*A*(1+Q))*Ph0*x0**2/2)/(2j*dn*Ph0)-1))                                           # last terms: the interval 0 < x < x0
    return lead,out
for a in ((.7+.4j,1,3.1-.4j),(.2+.5j,1,2.3-.7j),(-.3+.45j,2,6.5-1.1j)):
    lead,o=J8(*a); ok&=max(o)<1e-5 and lead<1e-12; print('J8 w=%s m=%d lam=%s: |LG/(2id Phi(0))-1| for q = 0.5, 2, 5:'%a,['%.1e'%v for v in o],flush=True)
for wn,mn,ln in ((.8,1,2.6),(-.4,2,7.),(1.7,2,1.1),(-.9,0,3.3)):
    dn=2*wn-mn; wdn=wn*dn; sg=np.sign(wn); qs=1e-3; c=[1.+0j]                                                                       # G = sum c_n q^n near q = 0
    for n_ in range(12): c.append(-((n_*(n_-1)+(4-4j*wn)*n_+2.25-ln-6j*wn+4*wdn)*c[n_]+(4*wdn*c[n_-1] if n_ else 0))/((n_+1)*(n_+1-4j*wn)))
    f=lambda Y,G:[G[1],-(((1-4j*wn)*(1+Y)+3*Y)*G[1]+(2.25-ln-6j*wn+4*wdn*(1+Y))*G[0])/(Y*(1+Y))]; QQ=1e4
    so=solve_ivp(f,[qs,QQ],[sum(v*qs**j for j,v in enumerate(c)),sum(j*v*qs**(j-1) for j,v in enumerate(c) if j)],method='DOP853',rtol=1e-12,atol=1e-22); g,g1=so.y[:,-1]
    h=(1+QQ)*QQ**(-2j*wn)*g; Dh=(QQ-2j*wn*(1+QQ))*h+QQ*(1+QQ)*(1+QQ)*QQ**(-2j*wn)*g1; J=(Dh*np.conj(wn*h)).imag; rt=np.sqrt(wdn)
    cp,cm=((h*QQ**.75+e*Dh*QQ**-.75/(2j*rt))/2 for e in (sg,-sg)); lhs=2*abs(wn)*rt*(abs(cp)**2-abs(cm)**2); r=(abs(J/(-2*wn**2)-1),abs(lhs/(-2*wn**2)-1)); ok&=max(r)<1e-6
    print('J9 w=%s m=%d lam=%s: |c_sig|^2 = %.4f, |c_-sig|^2 = %.4f, relative errors %.1e %.1e'%((wn,mn,ln,abs(cp)**2,abs(cm)**2)+r))
print('ALL PASS' if ok else 'FAIL: some check failed')
