"""(1) constants of 3.4, A.2, A.4, A.5;  (2) Lemma 3.5 for a radial example with slowly decaying large K;  (3) formula (3.7) for (E_eta,P_eta)."""
import numpy as np, sympy as sp
from scipy.integrate import quad, cumulative_simpson
PI = np.pi
# ---------------- (1)
assert 16*sp.Rational(5,4)*5*sp.Rational(5,4)*3*64 == 24000
assert 2*27**1.5*(24000*PI)**2 < 2e12 and sp.Rational(5,8)**3*4 < 1 and .75**1.5 > .5
M = sp.Matrix([[2,-1,-2],[-1,sp.Rational(3,4),0],[-2,0,6]]); assert M.det() == 0 and all(M[:k,:k].det() > 0 for k in (1,2)) and all(sp.simplify(e) >= 0 for e in M.eigenvals())
c2 = 32*PI*(0.9**3-0.45**3)/3; print('|c| of (A.4) <= %.3f pi (<= 8 pi)' % (c2/PI)); assert c2 < 8*PI
e = sp.symbols('e', positive=True); f = (1-e/8)*((1-e/8)*(1-e/16)-e/32) - (1-5*e/8); assert all(f.subs(e, sp.Rational(k,400)) > 0 for k in range(1,101))
assert sp.expand(12*((2*sp.Symbol('c1')+12)*sp.Symbol('A0')+4)+1 - (12*(2*sp.Symbol('c1')+12)*sp.Symbol('A0')+49)) == 0
ep = .1; t0 = (ep/8)**2/5; A0 = 2e12/t0**2; Ce = 12*(2*12+12)*A0+49; print('eps=.1, J=0: A_0=%.3e, C_eps=%.3e m_*^2, (1360 C_eps)^(-1/2)=%.2e/m_*' % (A0, Ce, (1360*Ce)**-.5))
# t_0 <= 1/80, V_0 condition: 3 V_0/R' <= 1 for R' >= .9 R >= 3.6 V_0
assert (0.25/8)**2/5 <= 1/80 and 3/3.6 < 1
# ---------------- (2) N = {|y|>=1}, g = psi^4 delta, |K| = A |y|^{-1-q}, q = .52
q, A, m = .52, 3., .8; q1 = min(q,.75); r = np.geomspace(1, 1e7, 400001); lr = np.log(r); psi = 1+m/(2*r); K = A*r**(-1-q); rho2 = r**(-2-2*q1); Th = 1+np.max(K**2/rho2)
ci = lambda f: cumulative_simpson(f*r, x=lr, initial=0)          # int_1^r f dr
S = ci(psi**6*r**2*rho2); G = ci(1/(psi**2*r**2)); T = ci(S/(psi**2*r**2))
Tinf = T[-1] + (S[-1]/r[-1] + 0*1) ; Ginf = G[-1] + 1/r[-1]         # tails (S grows like r^{1-2q1+...}: small error)
# w2 = B G - T with w2(inf)=0
B = Tinf/Ginf; w2 = B*G - T; w2p = (B - S)/(psi**2*r**2); c = 1 - G/Ginf; cp = -1/(psi**2*r**2*Ginf); N0 = 2*w2p[0]/abs(cp[0]) + 1
w1, w1p = w2+N0*c, w2p+N0*cp; w = (1-np.exp(-Th*w1))/Th; wp = np.exp(-Th*w1)*w1p; gradw = np.abs(wp)/psi**2; gradw1 = np.abs(w1p)/psi**2
lhs = np.exp(-Th*w1)*(rho2 + Th*gradw1**2) - K*gradw                # -Lap w - |K||grad w|   (exact formula of the text)
num = -np.gradient(psi**2*r**2*wp, lr, edge_order=2)/r/(psi**6*r**2) # -Lap w by differentiation
k = slice(50,-50); err = np.max(np.abs(num[k]-(np.exp(-Th*w1)*(rho2+Th*gradw1**2))[k])/rho2[k])
print('Lemma 3.5: Theta=%.1f, min(-Lap w-|K||Dw|)/rho_2 = %.3e at |y|=%.3g, -Lap w formula vs numerical: %.1e, w on dN %.4f, d_nu w = %.3e, sup |y|^.75 w = %.3f, w>0: %s' % (Th, np.min(lhs/rho2), r[np.argmin(lhs/rho2)], err, w[0], wp[0], np.max(r**.75*w), bool(np.all(w > 0))))
assert np.all(lhs > 0) and wp[0] < 0 and np.all(w[:-1] > 0)
print('           (without the exponential: min(-Lap w1 - |K||Dw1|)/rho_2 = %.3e, i.e. w_1 alone would fail)' % np.min((rho2-K*gradw1)/rho2))
# ---------------- (3) conformal change and chart y' = c^2 y, c = 1/(1+eta w0)
E, P, aw, w0, et = 0.7, np.array([.3,-.2,.1]), 1.3, .9, .4; cc = 1/(1+et*w0)          # w = aw/|y| near infinity, w0 = w|dX ; c_w = 4 pi aw
xt, wt = np.polynomial.legendre.leggauss(10); ph = 2*PI*np.arange(20)/20; n = np.stack([np.sqrt(1-xt[:,None]**2)*np.cos(ph), np.sqrt(1-xt[:,None]**2)*np.sin(ph), np.repeat(xt[:,None],20,1)],-1).reshape(-1,3); W = np.repeat(wt[:,None],20,1).ravel()*2*PI/20
def g(yp): y = yp/cc**2; s = np.linalg.norm(y,axis=-1); return (((1+E/(2*s))*(1+et*aw/s))**4)[:,None,None]*np.eye(3)       # components in y' chart: u^4 g dy dy = c^4(1+eta w)^4 psi^4 dy^2
def Kf(yp): y = yp/cc**2; s = np.linalg.norm(y,axis=-1)[:,None,None]; m_ = y/s[:,:,0]; Pn = (m_@P)[:,None,None]; k_ = 3/(2*s**2)*(P[:,None]*m_[:,None,:]+m_[:,:,None]*P-Pn*(np.eye(3)-m_[:,:,None]*m_[:,None,:])); return cc**2*(1+et*aw/s)**2*k_/cc**4
R_ = 1e4; h = 1.; ee = np.eye(3); dg = np.stack([(g(R_*n+h*ee[i])-g(R_*n-h*ee[i]))/(2*h) for i in range(3)],-1)
En = np.einsum('q,qijj,qi->', W, dg, n)*R_**2/(16*PI) - np.einsum('q,qjji,qi->', W, dg, n)*R_**2/(16*PI); k_ = Kf(R_*n); Pn = np.einsum('q,qij,qj->i', W, k_-np.trace(k_,axis1=1,axis2=2)[:,None,None]*np.eye(3), n)*R_**2/(8*PI)
print('(3.7): E_eta numeric %.5f formula %.5f;  P_eta numeric %s formula %s' % (En, cc**2*(E+et*4*PI*aw/(2*PI)), Pn, cc**2*P)); assert abs(En-cc**2*(E+et*2*aw)) < 2e-3 and np.allclose(Pn, cc**2*P, rtol=2e-3)
print('PASS')
