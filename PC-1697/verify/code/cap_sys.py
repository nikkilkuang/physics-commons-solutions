"""ODE systems used in the computer-assisted proof, written once with overloaded operators (floats, power series, Taylor models, sympy).
Region A (axis): t=s^2, k1=s K1, k2=s K2, k3=1/s+s K3, e=s eh, w=s wh, Z=t Zh.   v=(K1,K2,K3,e1,e2,w,f1,f2,u,Y,Zh)
   singular equations 2 t v_i'+LAM_i v_i = S_i (i<6), regular ones 2 v_i' = S_i (i>=6)
Region C: y=exp(-(s-s0)), k_i=1+y^2 kap_i, Y=y^2 Yh, f=y phi, e=y^2 eh, w=y wh; kap=kap1+kap2+kap3, kap3=Yh/2+y tau.   v=(Yh,phi1,phi2,e1,e2,u,w,Z,kap,tau);  dv/dy = rhsC
Core (large amplitudes): the Riccati variable w=(R/(nu z)-1)/(R/(nu z)+1) on the exact vacuum solution k2^2=h(z)=1-z^2+C0 z^3, z=delta x.   v=(w1,w2,1/sqrt(h),N1,N2,C0);  dv/dx = rhs0"""
LAM = (2, 2, 3, 2, 2, 2)
def rhsA(t, v, q):
    K1, K2, K3, e1, e2, w, f1, f2, u, Y, Z = v; K = K1+K2+K3; ff = f1*f1+f2*f2; uu = u*u; E1 = (1+q*q*uu)*(ff*Y); ee = e1*e1+e2*e2; wwY = w*(w*Y); Yf1, Yf2 = Y*f1, Y*f2; k23 = K2+K3
    return (3-Y+E1+t*(ee+wwY-K*K1), 3-Y+E1-t*(ee+wwY+K*K2), 3-E1-K1-K2+t*(wwY-ee-K*K3), q*q*(uu*Yf1)+q*(u*Yf2)-t*(k23*e1), q*q*(uu*Yf2)-q*(u*Yf1)-t*(k23*e2),
            -q*q*(u*ff)+t*((K2-K1-K3)*w), e1-K1*f1, e2-K1*f2, w, -2*(K2*Y), 2*((K3-K2)*Z))
def rhsC(y, v, q, dl=1, d2=1):
    """dl=1: region C.  dl=delta=1/a, d2=delta^2: the same system for u=U/delta, w=W/delta, Y=delta^2 Y (used for a -> infinity)"""
    S = (lambda x: x) if isinstance(dl, int) else (lambda x: dl*x); S2 = (lambda x: x) if isinstance(d2, int) else (lambda x: d2*x)
    Y, f1, f2, e1, e2, u, w, Z, k, tau = v; qq = q*q; wY = w*Y; k3 = S2(Y*0.5)+y*tau; P = f1*e1+f2*e2+u*wY; h = (k-k3)*0.5; yP = y*P; k1 = h+yP; k2 = h-yP
    ff = f1*f1+f2*f2; uu = u*u; E1 = (d2+qq*uu)*(ff*Y); E2 = e1*e1+e2*e2; B = w*wY; S_ = k1*k1+k2*k2+k3*k3; k2Y = k2*Y; Yf1, Yf2 = Y*f1, Y*f2; k23 = k2+k3
    return (2*(y*k2Y), y*(k1*f1)-e1, y*(k1*f2)-e2, y*(k23*e1)-qq*(uu*Yf1)-q*S(u*Yf2), y*(k23*e2)-qq*(uu*Yf2)+q*S(u*Yf1), -w, qq*(u*ff)-y*((k2-k1-k3)*w), -2*(y*((k3-k2)*Z)),
            y*(E1-E2+B+S_), 1.5*E1+0.5*E2-0.5*B-0.25*(k*k-S_)+k*k3-S2(k2Y))
def rhs0(x, v, q, dl):
    w1, w2, p, N1, N2, C0 = v; d2 = dl*dl; hx = -2*(d2*x)+3*(C0*((d2*dl)*(x*x))); pp = p*p; g = hx*pp; z = 0*w1
    return (2*(p*(N1*w1-N2*w2))-.25*(g*(1-w1*w1+w2*w2)), 2*(p*(N1*w2+N2*w1))+.5*(g*(w1*w2)), -.5*(g*p), z, z, z)
def A_to_C(s0, t0, v):
    """data at s=s0 (y=1) from region A"""
    K1, K2, K3, e1, e2, w, f1, f2, u, Y, Z = v; k1, k2, k3 = s0*K1, s0*K2, s0*K3+1/s0; return (Y, f1, f2, s0*e1, s0*e2, u, s0*w, t0*Z, k1+k2+k3-3, k3-1-Y*0.5)
# Kretschmann scalar R_abcd R^abcd = 4 [sum_i (k_i'+k_i^2)^2+(Y+k1 k2)^2+(k1 k3)^2+(k2 k3)^2]+8 Y (k1-k2)^2.  With the field equations and the constraint H the six sectional
# curvatures follow from D=Y+k1 k2, g=(k1-k2) k3 and the energies E1, E2, B (no large cancelling terms next to the axis, where k3 ~ 1/s)
def _kr(D, g, E1, E2, B, YdK):
    h = 3+E1-E2+B-D; k13 = (h+g)*0.5; k23 = (h-g)*0.5; a = 3+E1+E2+B-D-k13; b = 3+E1-E2-B-D-k23; c = D-2*E1; return 4*(a*a+b*b+c*c+D*D+k13*k13+k23*k23)+8*YdK
def kretA(t, v, q):
    K1, K2, K3, e1, e2, w, f1, f2, u, Y, Z = v; dK = K1-K2; return _kr(Y+t*K1*K2, dK*(1+t*K3), (1+q*q*u*u)*(f1*f1+f2*f2)*Y, t*(e1*e1+e2*e2), t*w*w*Y, Y*t*dK*dK)
def kretC(y, v, q, d2=1):
    Y, f1, f2, e1, e2, u, w, Z, k, tau = v; y2 = y*y; y4 = y2*y2; k3 = d2*Y*0.5+y*tau; P = f1*e1+f2*e2+u*w*Y; h = (k-k3)*0.5; k1, k2 = 1+y2*(h+y*P), 1+y2*(h-y*P); Yt = d2*Y*y2; dK = 2*y2*y*P
    return _kr(Yt+k1*k2, dK*(1+y2*k3), y4*((d2+q*q*u*u)*(f1*f1+f2*f2)*Y), y4*(e1*e1+e2*e2), y4*(w*w*Y), Yt*dK*dK)
if __name__ == "__main__":
    import sympy as sp
    q, y, s, t = sp.symbols('q y s t', positive=True); R = sp.Rational
    k1, k2, k3, Y, f1, f2, e1, e2, w, u, Z = V = sp.symbols('k1 k2 k3 Y f1 f2 e1 e2 w u Z'); K = k1+k2+k3; E1 = (1+q**2*u**2)*(f1**2+f2**2)*Y; E2 = e1**2+e2**2; B = w**2*Y
    F = {k1: -K*k1-Y+3+E1+E2+B, k2: -K*k2-Y+3+E1-E2-B, k3: -K*k3+3-E1-E2+B, Y: -2*k2*Y, f1: e1-k1*f1, f2: e2-k1*f2, e1: -(k2+k3)*e1+Y*(q**2*u**2*f1+q*u*f2), e2: -(k2+k3)*e2+Y*(q**2*u**2*f2-q*u*f1), u: w, w: (k2-k1-k3)*w-q**2*u*(f1**2+f2**2), Z: 2*(k3-k2)*Z}
    H = k1*k2+k1*k3+k2*k3+Y-3-E1+E2-B; G = q*(f1*e2-f2*e1)-w*Y; M = k1-k2-2*((f1*e1+f2*e2)+q*u*(f1*e2-f2*e1)); D = lambda x: sum(sp.diff(x, v)*F[v] for v in F); nz = lambda x: sp.simplify(sp.nsimplify(sp.expand(x)))
    # region A: d/ds of the original variables against 2 s d/dt of the new ones
    a = sp.symbols('K1 K2 K3 g1 g2 wh p1 p2 uu Yy Zh'); sub = {k1: s*a[0], k2: s*a[1], k3: 1/s+s*a[2], e1: s*a[3], e2: s*a[4], w: s*a[5], f1: a[6], f2: a[7], u: a[8], Y: a[9], Z: s**2*a[10]}
    S = rhsA(s**2, a, q); lhs = [sp.expand(D(x)).subs(sub, simultaneous=True) for x in (k1, k2, k3, e1, e2, w, f1, f2, u, Y, Z)]
    dv = [(S[i]-LAM[i]*a[i])/(2*s**2) if i < 6 else S[i]/2 for i in range(11)]; rec = [a[0]+2*s**2*dv[0], a[1]+2*s**2*dv[1], -1/s**2+a[2]+2*s**2*dv[2], a[3]+2*s**2*dv[3], a[4]+2*s**2*dv[4], a[5]+2*s**2*dv[5], 2*s*dv[6], 2*s*dv[7], 2*s*dv[8], 2*s*dv[9], 2*s*a[10]+s**2*2*s*dv[10]]
    print("region A:", [nz(x-z) for x, z in zip(lhs, rec)])
    # region C: d/dy = -(1/y) d/ds; the constraints G, M, H eliminate w Y, k1-k2 and k1 k2
    hat = [Y/y**2, f1/y, f2/y, e1/y**2, e2/y**2, u, w/y, Z, (K-3)/y**2, ((k3-1)/y**2-Y/(2*y**2))/y]; g = rhsC(y, hat, q); res = [sp.expand(sp.nsimplify(sp.expand(-(D(h_)-y*sp.diff(h_, y))/y-g_))) for h_, g_ in zip(hat, g)]
    w_ = q*(f1*e2-f2*e1)/Y; d_ = 2*(f1*e1+f2*e2)+2*u*w_*Y; c = sp.symbols('c'); red = {k1: c+d_/2, k2: c-d_/2, w: w_}; k3_ = sp.solve((H.subs({k1: c+d_/2, k2: c-d_/2})).subs(w, w_), k3)[0]
    on = lambda x: sp.simplify(sp.together(x.subs(red, simultaneous=True).subs(k3, k3_)))
    print("region C:", [on(r) for r in res])
    dd = sp.symbols('dd', positive=True); sc = [Y/dd**2, f1, f2, e1, e2, u*dd, w*dd, Z, K, k3]; gs = rhsC(y, sc, q, dd, dd**2); g1 = rhsC(y, [Y, f1, f2, e1, e2, u, w, Z, K, k3], q); ff = [dd**-2, 1, 1, 1, 1, dd, dd, 1, 1, 1]
    print("scaled system:", [nz(a_-b*c_) for a_, b, c_ in zip(gs, g1, ff)])
    # Kretschmann scalar in the variables of both regions
    f = lambda k: F[k]+k**2; Kr = 4*(f(k1)**2+f(k2)**2+f(k3)**2+(Y+k1*k2)**2+(k1*k3)**2+(k2*k3)**2)+8*Y*(k1-k2)**2
    inv = {v: x for v, x in zip(a, (k1/s, k2/s, (k3-1/s)/s, e1/s, e2/s, w/s, f1, f2, u, Y, Z/s**2))}
    print("Kretschmann:", on(sp.nsimplify(Kr-kretA(s**2, [inv[z] for z in a], q))), on(sp.nsimplify(Kr-kretC(y, hat, q))), nz(kretC(y, sc, q, dd**2)-kretC(y, [Y, f1, f2, e1, e2, u, w, Z, K, k3], q)))
    # vacuum core: Riccati variable
    x, w1, w2, p, N1, N2, C0, de = sp.symbols('x w1 w2 p N1 N2 C0 delta'); r0 = rhs0(x, (w1, w2, p, N1, N2, C0), q, de); W = w1+sp.I*w2; N = N1+sp.I*N2; hx = sp.diff(1-(de*x)**2+C0*(de*x)**3, x)
    print("core:", nz(r0[0]+sp.I*r0[1]-(2*N*p*W-hx*p**2/4*(1-W**2))), nz(r0[2]+hx*p**3/2))
