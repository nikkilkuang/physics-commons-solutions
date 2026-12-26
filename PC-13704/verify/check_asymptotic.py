"""(1) Symbolic: large-boundary limit of the DHL lapse exponent is the cubic k*W(rho).
   (2) Numeric: the cubic integrals, continued k -> K e^{-+ i pi}, versus the Airy closed forms."""
import sympy as sp, mpmath as mp
print('== (1) limit of the lapse exponent')
e, rho, b, k = sp.symbols('epsilon rho b k')           # epsilon = 1/sqrt(u)
u = 1/e**2
n = -sp.I*(1-rho*e)/sp.sqrt(1+u)
sq = sp.symbols('q')                                    # q = sqrt(1+e^2) ; sqrt(1+u)=q/e
n = -sp.I*(1-rho*e)*e/sq
s = ((3*u+4)*u*b*n**4 - 8*sp.pi*sp.I*(u+1)*n**3 - 6*u*b*n**2 + 8*sp.pi*sp.I*n - b)/(n**2*(u*b*n - 2*sp.pi*sp.I))
expo = u*k/8*sp.I*b*s - k*b*u*sq/e
ser = sp.series(sp.simplify(expo.subs(sq, sp.sqrt(1+e**2))), e, 0, 2).removeO()
W = sp.pi*rho**2 - b/2*(rho+rho**3)
print('order e^0 minus k W :', sp.simplify(ser.coeff(e, 0) - k*W), '| lower orders:', [sp.simplify(ser.coeff(e, -j)) for j in (1, 2, 3)])
print('order e^1           :', sp.factor(ser.coeff(e, 1)))

print('== (2) Airy closed forms')
mp.mp.dps = 30
def Wf(r, b): return mp.pi*r**2 - b/2*(r+r**3)
def ray_int(k, b, th0, th1):
    """int from e^{i th0} oo to e^{i th1} oo of exp(k W), through rho=0 (integrand entire)."""
    f = lambda th: (lambda s: mp.exp(k*Wf(s*mp.expj(th), b))*mp.expj(th))
    pts = [0, 0.5, 1, 2, 4, 8, 16, 32]
    return mp.quad(f(th1), pts) - mp.quad(f(th0), pts)
def closed(k, b):
    """returns prefactor and Airy argument for k (complex, principal branches along the path)"""
    return None
def adsC(K, phi, b, which):
    """AdS cycles at k = K e^{i phi} (phi continuous): valleys rotate by -phi/3.  'a': e^{2pi i/3}oo -> oo, 'b': e^{-2 pi i/3}oo -> oo."""
    k = K*mp.expj(phi); th = {'a': 2*mp.pi/3, 'b': -2*mp.pi/3, 'c': mp.pi/3}[which]
    return ray_int(k, b, th-phi/3, -phi/3)
def pref(K, b, sgn):   # |2/(3 K b)|^{1/3} exp( sgn K (8 pi^3/(27 b^2) - pi/3) )
    return (2/(3*K*b))**(mp.mpf(1)/3)*mp.exp(sgn*K*(8*mp.pi**3/(27*b**2)-mp.pi/3))
def zeta(K, b): return K**(mp.mpf(2)/3)*(2/(3*b))**(mp.mpf(1)/3)*(4*mp.pi**2-3*b**2)/(6*b)
for K, b in [(3, 2.0), (3, 5.0), (7, 3.2), (5, 9.0)]:
    K, b = mp.mpf(K), mp.mpf(b); z = zeta(K, b); A, B = mp.airyai(z), mp.airybi(z)
    r = lambda x, y: mp.nstr(abs(x-y)/abs(y), 3)
    P, M = pref(K, b, +1), pref(K, b, -1)
    print(f'K={K} b={b} zeta={mp.nstr(z,6)}')
    print('  AdS  C_a = pi P (Bi - i Ai):', r(adsC(K, 0, b, 'a'), mp.pi*P*(B-1j*A)), ' C_b = pi P (Bi + i Ai):', r(adsC(K, 0, b, 'b'), mp.pi*P*(B+1j*A)))
    print('  dS (arg k: 0->-pi)  C_b = -2 pi i M Ai * (-1):', mp.nstr(adsC(K, -mp.pi, b, 'b')/(2j*mp.pi*M*A), 12), '  C_a/(pi M (Bi + i Ai)):', mp.nstr(adsC(K, -mp.pi, b, 'a')/(mp.pi*M*(B+1j*A)), 12))
    print('  dS (arg k: 0->+pi)  C_a/(-2 pi i M Ai):', mp.nstr(adsC(K, mp.pi, b, 'a')/(-2j*mp.pi*M*A), 12), '  C_b/(pi M (Bi - i Ai)):', mp.nstr(adsC(K, mp.pi, b, 'b')/(mp.pi*M*(B-1j*A)), 12))
    sym = (adsC(K, -mp.pi, b, 'a')+adsC(K, -mp.pi, b, 'b'))/2
    print('  symmetric cycle / [ (pi/2) M (Bi + 3 i Ai) ]:', mp.nstr(sym/(mp.pi/2*M*(B+3j*A)), 12))
