"""d1: Change 1 (Prop. 4.6 with (4.13) = {gamma_d >= gamma_0/Lam, H_d <= Lam}).  Everything is recomputed from the two remaining hypotheses only.

(A) Pointwise facts, tested on extreme and random 2x2 matrices G = gamma_d (coordinates with 0.9 <= gamma_0 <= 1.1):
    G >= I/(2 Lam);  J = sqrt(det G) >= 1/(2 Lam);  J <= 1.1 exp(Lam d) <= 2 Lam if d <= 1/(4 Lam);
    area density of a graph:  J sqrt(1+p^T G^-1 p) <= 2 Lam sqrt(1+2 Lam |p|^2);     excess density J (sqrt(1+p^T G^-1 p)-1) <= 2 Lam^2 |p|^2;
    euclidean length <= sqrt(2 Lam) * G-length;                                       euclidean area of a projection <= (1/J) * area <= 2 Lam * area.
    Only the bound for J uses d <= 1/(4 Lam); every other line uses the lower bound of gamma_d only.
(B) The dropped inequality is nearly a consequence of the others: the eigenvalues l1 <= l2 of gamma_d relative to gamma_0 satisfy l1 l2 = (J_d/J_0)^2 <= exp(2 Lam d) and l1 >= 1/Lam,
    so gamma_d <= Lam exp(2 Lam d) gamma_0 <= sqrt(e) Lam gamma_0 for d <= 1/(4 Lam).
    So the new proposition also follows from the OLD one (with gamma_d <= Lam' gamma_0), used as a black box: Lam' = sqrt(e) Lam, h_0' = min(h_0, 1/(4 Lam)), C_new(Lam) = 4 Lam C_old(sqrt(e) Lam).
(C) The chain of (b), (c) with these constants, exact in p_j = sup|d phi| = 2^(j+3) k/rho (no simplification 4^j, 8^j), high precision, for many Lam, rho, j:
    b_{j+1}/(k rho^2) <= C_5 8^(3j/2) beta_j^(3/2);  |U_sigma| <= half of D_{rho_{j+1}};  phi <= k <= 1/(4 Lam), k <= rho, rho_j <= 1/2;  A_0 >= (3/2) A_0 at the end.
(D) C_5(Lam), delta_1(Lam), C_*(Lam) of the text."""
import numpy as np, mpmath as mp, sys
ok = True
def rep(name, good, extra=''):
    global ok; ok &= bool(good); print(('ok   ' if good else 'FAIL ')+name+('   '+extra if extra else ''))
rng = np.random.default_rng(5)
# ---------- (A), (B)
worst = dict(J_low=9e9, J_up=9e9, graph=9e9, exc=9e9, length=9e9, proj=9e9, upper=9e9); viol_old = 0.; cnt = 0
for Lam in (1., 1.5, 3., 10., 1e3):
    for _ in range(4000):
        # gamma_0 with 0.9 <= gamma_0 <= 1.1
        t = rng.uniform(0, np.pi); Q = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); g0 = Q@np.diag(rng.choice([.9, 1.1, rng.uniform(.9, 1.1)], 2))@Q.T
        d = rng.choice([1/(4*Lam), rng.uniform(0, 1/(4*Lam))])
        # relative eigenvalues: l1 >= 1/Lam, l1 l2 <= exp(2 Lam d); extreme cases preferred
        l1 = np.exp(rng.choice([-np.log(Lam), rng.uniform(-np.log(Lam), Lam*d)])); l2 = np.exp(2*Lam*d)/l1*(1 if rng.random() < .6 else rng.uniform(1/Lam*l1/np.exp(2*Lam*d), 1))
        l2 = max(l2, 1/Lam)
        w, E = np.linalg.eigh(g0); r = E@np.diag(np.sqrt(w))@E.T; t = rng.uniform(0, np.pi); R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        G = r@R@np.diag([l1, l2])@R.T@r; Gi = np.linalg.inv(G); J = np.sqrt(np.linalg.det(G)); p = rng.normal(size=2)*10**rng.uniform(-3, 3); v = rng.normal(size=2); p2 = p@p
        cnt += 1; q = p@Gi@p
        worst['J_low'] = min(worst['J_low'], J*2*Lam); worst['J_up'] = min(worst['J_up'], 2*Lam/J)
        worst['graph'] = min(worst['graph'], 2*Lam*np.sqrt(1+2*Lam*p2)/(J*np.sqrt(1+q)))
        worst['exc'] = min(worst['exc'], 2*Lam**2*p2/(J*q/(1+np.sqrt(1+q))))                  # sqrt(1+q)-1 = q/(1+sqrt(1+q))
        worst['length'] = min(worst['length'], np.sqrt(2*Lam)*np.sqrt(v@G@v)/np.sqrt(v@v)); worst['proj'] = min(worst['proj'], 2*Lam*J)
        worst['upper'] = min(worst['upper'], np.sqrt(np.e)*Lam/max(l1, l2)); viol_old = max(viol_old, max(l1, l2)/Lam)
rep(f'(A) all pointwise bounds on {cnt} matrices; smallest quotient bound/value: '+', '.join(f'{k} {v:.3f}' for k, v in worst.items()), min(worst.values()) >= 1-1e-9)
rep(f'(B) the test matrices violate the dropped bound gamma_d <= Lam gamma_0 by a factor up to {viol_old:.4f} (at most sqrt(e) = {np.sqrt(np.e):.4f})', 1.6 < viol_old <= np.sqrt(np.e)+1e-9)
# ---------- (C), (D)
mp.mp.dps = 60
def constants(L):
    L = mp.mpf(L); M = 2*L
    ca = 4*M*(1+32*M)                                       # |T n V| <= ca 8^j b_j/k       (sqrt(1+x) <= 1+x/2, |d phi|^2 <= 64 M 4^j (k/rho)^2, k <= rho)
    ce = 128*M**2+M                                         # Exc <= ce 8^j k rho^-2 b_j
    C5 = mp.sqrt(M*ca)*mp.sqrt(mp.pi/8)*mp.sqrt(M)*mp.sqrt(2*ca*ce); d1 = 1/(C5**2*mp.mpf(8)**6); return C5, d1, 12*L**3/d1
good_rec = good_half = good_par = good_end = good_ind = True; tight = mp.mpf(10)**9
for L in (1, mp.mpf('1.3'), 2, 3, 10, 1000, mp.mpf(10)**6):
    L = mp.mpf(L); m = 2*L; jM = mp.mpf('1.1')*mp.exp(mp.mpf(1)/4); C5, d1, Cs = constants(L)
    good_par &= jM <= 2*L
    for f in (1, mp.mpf('.5'), mp.mpf(10)**-3, mp.mpf(10)**-12):
        rho = f/(2*L); k = L*rho**2; good_par &= k <= rho and k <= 1/(4*L)*(1+mp.mpf(10)**-50) and rho <= mp.mpf(1)/2     # equality k = 1/(4 Lam) for rho = 1/(2 Lam): tolerance for rounding only
        for j in range(60):
            for beta in (mp.mpf(8)**(-3*j)*d1, mp.mpf(10)**-40):
                b = beta*k*rho**2; pj = mp.mpf(2)**(j+3)*k/rho; Up = mp.mpf(2)**(j+2)*b/k; s = mp.sqrt(1+m*pj**2)
                TV = jM*s*Up; Exc = jM*(s-1)*Up+L*jM*b; Per = mp.sqrt(m)*mp.sqrt(2*TV*Exc); sup = m*TV; r1 = rho*(mp.mpf(1)/2+mp.mpf(2)**(-j-2))
                bn = mp.sqrt(sup)*mp.sqrt(mp.pi/8)*Per; rhs = C5*mp.mpf(8)**(mp.mpf(3)*j/2)*beta**(mp.mpf(3)/2)
                good_rec &= bn/(k*rho**2) <= rhs; tight = min(tight, rhs*(k*rho**2)/bn); good_half &= sup <= mp.pi*r1**2/2 or beta > mp.mpf(8)**(-3*j)*d1
            good_ind &= C5*mp.mpf(8)**(mp.mpf(3)*j/2)*(mp.mpf(8)**(-3*j)*d1)**(mp.mpf(3)/2) <= mp.mpf(8)**(-3*(j+1))*d1*(1+mp.mpf(10)**-50)
    for h0 in (mp.mpf(10)**-9, mp.mpf('.01'), 1, 100):      # part (c): largest allowed A_0
        A0 = min(h0, 1)/Cs; rho = mp.sqrt(3*L*A0/d1); good_end &= rho <= 1/(2*L)*(1+mp.mpf(10)**-50) and L*rho**2 < h0 and d1*rho**2/(2*L) >= mp.mpf('1.4999')*A0
rep('(C) 1.1 e^(1/4) <= 2 Lam, k <= rho, k <= 1/(4 Lam), rho_j <= 1/2 (so phi_tau <= tau < k_j <= k <= 1/(4 Lam): (a) may be applied)', good_par)
rep('(C) recursion beta_{j+1} <= C_5 8^(3j/2) beta_j^(3/2) with J <= 1.1 e^(1/4) (new hypotheses only), j < 60', good_rec, f'smallest reserve factor {mp.nstr(tight,5)}')
rep('(C) |U_sigma| <= half of the disc whenever beta_j <= 8^(-3j) delta_1', good_half)
rep('(C) induction step beta_j <= 8^(-3j) delta_1', good_ind)
rep('(C) part (c): rho <= 1/(2 Lam), Lam rho^2 < h_0, A_0 >= (3/2) A_0', good_end)
for L in (1, 3, 10):
    C5, d1, Cs = constants(L); print(f'(D) Lam = {L}: C_5 = {mp.nstr(C5,4)}, delta_1 = {mp.nstr(d1,4)}, C_* = {mp.nstr(Cs,4)};   black-box version (B): 4 Lam C_*(sqrt(e) Lam) = {mp.nstr(4*L*constants(mp.sqrt(mp.e)*L)[2],4)}')
rep('(D) C_*(3) is about 2.4e20', abs(constants(3)[2]/mp.mpf('2.4e20')-1) < .02)
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
