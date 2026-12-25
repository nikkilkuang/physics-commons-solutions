"""D-dim stationary vacuum background: point mass + MAGNETIC quadrupole tide.
ds^2 = -e^{2U}(dt+om_i dx^i)^2 + e^{-2U/(d-2)} gam_ij dx dx,  f=d om :
  d_i(sqrt(gam) e^{2cU} f^{ij})=0 ,  Lap U = -(1/4) e^{2cU} f^2 ,  R_ij = c U_i U_j - (1/2) e^{2cU}( f_ia f_j^a - gam_ij f^2/(2(d-2)) ).
om0_i = w_{i|jk} x_j x_k (hook, traceless), B^2 := M_{ij|k}M_{ij|k}/8 with f0_ij = M_{ij|k} x_k  (= B_ijB_ij at d=3).
Solution (isotropic): gam=(1+h)delta ; om = G(r) om0 ; averages over orientations of B:
  <om0_i om0_j> = 4B^2/(3d(d+2)(d-1)) r^2 (r^2 delta - x x) ;  <f0_ia f0_ja> = B^2( al r^2 delta + be x x ).
Then a radial diffeo x -> x F(r), F = 1 + aa m^2R^2 + bb B^2 r^4 + kk m R B^2 r^4 gives a 3-parameter family of gauges."""
import sympy as sp, os
d,m,r,B2,t,s = sp.symbols('d m r B2 t s', positive=True)     # t: order in m, s: order in B
aa,bb,kk = sp.symbols('aa bb kk')
F_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mag_background_solution.txt')
c = (d-1)/(d-2)
def solve():
    R = lambda k: r**(k*(2-d))
    al = 4*(2*d+1)/(d*(d+2)*(d-1)); be = 4*(d-4)/(d*(d+2)*(d-1)); o2 = 4/(3*d*(d+2))      # <om0^2> = o2 B^2 r^4
    g1,g2,u02,u12,u22,h20,h02,h12,h22 = sp.symbols('g1 g2 u02 u12 u22 h20 h02 h12 h22')
    U = -t*m*R(1)+s**2*B2*r**4*(u02+t*m*u12*R(1)+t**2*m**2*u22*R(2))
    h = t**2*m**2*h20*R(2)+s**2*B2*r**4*(h02+t*m*h12*R(1)+t**2*m**2*h22*R(2))
    G = 1+t*m*g1*R(1)+t**2*m**2*g2*R(2)
    ph = h/2-h**2/4                                                      # exp(2 phi)=1+h
    D1 = lambda f: sp.diff(f, r); D2 = lambda f: sp.diff(f, r, 2)
    def ser(e, a, b):   # coefficient t^a s^b
        e = sp.series(sp.expand(e), s, 0, b+1).removeO() if False else e
        e = sp.diff(e, s, b).subs(s, 0)/sp.factorial(b); return sp.simplify(sp.diff(e, t, a).subs(t, 0)/sp.factorial(a))
    E = sp.exp(2*c*U); sol = {}
    # Ricci of e^{2phi} delta : delta part and xx/r^2 part
    p1, p2 = D1(ph), D2(ph)
    Rd = -(d-2)*p1/r-(p2+(d-1)*p1/r+(d-2)*p1**2)
    Rx = -(d-2)*(p2-p1/r-p1**2)
    w = o2*B2*r**4/(d-1)                                                   # <om0_i om0_j> = w (delta - nn)
    # <f_ia f_ja> = delta*Fd + nn*Fx
    Gp = D1(G)/r
    Fd = G**2*al*B2*r**2+G*Gp*6*w+Gp**2*r**2*w
    Fx = G**2*be*B2*r**2+G*Gp*(6*o2*B2*r**4-6*w)+Gp**2*(r**2*o2*B2*r**4-r**2*w)
    ff = d*Fd+Fx
    e2p = sp.exp(-2*ph)
    Eqd = Rd+sp.Rational(1,2)*s**2*E*e2p*(Fd-ff/(2*(d-2)))
    Eqx = Rx-c*D1(U)**2+sp.Rational(1,2)*s**2*E*e2p*Fx
    P = sp.exp((d-4)*ph+2*c*U)
    EqG = D2(G)+(d+3)*D1(G)/r+D1(sp.log(P))*(3*G/r+D1(G))
    W = sp.exp((d-2)*ph)
    EqU = D1(r**(d-1)*W*D1(U))/r**(d-1)+sp.Rational(1,4)*s**2*W*e2p*E*ff      # sqrt(gam) g^ij = e^{(d-2)phi}; f^2 -> e^{-4phi} f f, sqrt(gam)=e^{d phi}
    def one(eqs, x):
        eqs = [sp.simplify(q.subs(sol)) for q in eqs]; v = None
        for q in eqs:
            if q == 0: continue
            if q.has(x): v = sp.factor(sp.solve(q, x)[0]); break
        for q in eqs: assert sp.simplify(q.subs(x, v)) == 0, (x, q)
        sol[x] = v; print(x, '=', v, '   d=3:', v.subs(d, 3), flush=True)
    one([ser(Eqd,2,0), ser(Eqx,2,0)], h20)
    one([ser(EqG,1,0)], g1); one([ser(EqG,2,0)], g2)
    one([ser(EqU,0,2)], u02); one([ser(Eqd,0,2), ser(Eqx,0,2)], h02)
    one([ser(EqU,1,2)], u12); one([ser(Eqd,1,2), ser(Eqx,1,2)], h12)
    one([ser(EqU,2,2)], u22); one([ser(Eqd,2,2), ser(Eqx,2,2)], h22)
    return sol
def gauge(sol):
    """apply x -> x F(r); returns coefficients including the nn parts g_nm"""
    R = lambda k: r**(k*(2-d)); S = {str(k): v for k, v in sol.items()}
    F = 1+aa*t**2*m**2*R(2)+s**2*B2*r**4*(bb+kk*t*m*R(1))
    rp = r*F
    def trunc(e, orders):
        out = {}
        for (a, b) in orders:
            q = sp.diff(e, s, b).subs(s, 0)/sp.factorial(b); q = sp.diff(q, t, a).subs(t, 0)/sp.factorial(a)
            out[a, b] = sp.factor(sp.simplify(q/(m**a*R(a)*(B2*r**4)**(b//2))))
        return out
    Rk = lambda k: rp**(k*(2-d))
    U = -t*m*Rk(1)-t**3*m**3*0+s**2*B2*rp**4*(S['u02']+t*m*S['u12']*Rk(1)+t**2*m**2*S['u22']*Rk(2))
    A = 1+t**2*m**2*S['h20']*Rk(2)+s**2*B2*rp**4*(S['h02']+t*m*S['h12']*Rk(1)+t**2*m**2*S['h22']*Rk(2))
    Fp = sp.diff(F, r)
    iso, nn = A*F**2, A*(2*F*Fp*r+Fp**2*r**2)
    G = (1+t*m*S['g1']*Rk(1)+t**2*m**2*S['g2']*Rk(2))*F**3
    u = trunc(U, [(0,2),(1,2),(2,2)]); h = trunc(iso, [(2,0),(0,2),(1,2),(2,2)]); g = trunc(nn, [(2,0),(0,2),(1,2),(2,2)]); gg = trunc(G, [(1,0),(2,0)])
    out = {'g1': gg[1,0], 'g2': gg[2,0]}
    for k, v in u.items(): out['u%d%d' % k] = v
    for k, v in h.items(): out['h%d%d' % k] = v
    for k, v in g.items(): out['k%d%d' % k] = v
    return out
def load():
    if not os.path.exists(F_):
        s_ = gauge(solve()); open(F_, 'w').write('\n'.join('%s = %s' % (k, v) for k, v in s_.items()))
    loc = {'d': d, 'aa': aa, 'bb': bb, 'kk': kk}
    return {l.split(' = ')[0]: sp.sympify(l.split(' = ')[1], locals=loc) for l in open(F_) if l.strip()}
if __name__ == '__main__':
    x = load()
    for k, v in x.items(): print(k, ':', v.subs(d, 3))
