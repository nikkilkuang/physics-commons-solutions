"""Referee's independent verification of (4.7), (4.8), (4.11) on cells of centers.json.  Nothing is imported or copied from the authors' code.

Arithmetic: own midpoint-radius arithmetic on numpy float64 arrays (class MR) with a-priori rounding error bounds; exponentials from mpmath (150 bits).
Method (deliberately different from the text):
  * t in [0,1] is split into q pieces; on a piece about t_i with half width del = 1/(2q) a function F satisfies
        |F(t)| <= |F(t_i)| + del*sup|F'|           with a crude termwise bound of the derivative (no power series, explicit derivative formulas),
    and for the residual |F(t)| <= |F(t_i)| + del|F'(t_i)| + del^2/2 sup|F''|.
  * nonlinear terms: D_xH(x)-D_xH(xbar) = D^2H(xbar)[xh,.] + (1/2)D^3H[xh,xh,.];  the bilinear part is bounded by the maximum over PAIRS of coordinates of
        |A D^2H[e_c',e_c]|/(w_c w_c'),  the cubic part by M r^2/32.
  * derivative condition: Phi(x) = d_omega H + D_xH vbar;  D_x Phi(xbar(t)) = D'(t)/d, so the linear part is bounded by sup_c |A D'(t) e_c|/(d w_c).
  * A is not symmetrised: uniqueness in the COMPLEX ball + mirror symmetry of centre and equation gives a symmetric zero.
  * last cell: s > 0 for omega < pi/2 from s(pi/2) = 0 and s' <= vbar_s + rho/8 < 0 (not from Q).
usage: python3 ind_midrad.py centers.json first stop processes out.json [qH qD]"""
import json, sys, math
import numpy as np
from mpmath import mp, mpf, mpc
mp.prec = 150
U = 2.0**-53; INFL = 1+4e-12; TINY = 1e-280
W_TAU, W_S = 16.0, 8.0

class MR:
    """array of discs: |x - m| <= r"""
    __slots__ = ('m', 'r')
    __array_ufunc__ = None                                  # numpy arrays on the left defer to this class
    def __init__(self, m, r=None):
        self.m = np.asarray(m); self.r = np.zeros(self.m.shape) if r is None else np.broadcast_to(np.asarray(r, float), self.m.shape).copy()
    def __add__(a, b): b = mr(b); m = a.m+b.m; return MR(m, (a.r+b.r+2*U*(abs(a.m)+abs(b.m)))*INFL+TINY)
    __radd__ = __add__
    def __neg__(a): return MR(-a.m, a.r)
    def __sub__(a, b): return a+(-mr(b))
    def __rsub__(a, b): return mr(b)+(-a)
    def __mul__(a, b):
        b = mr(b); A, B = abs(a.m), abs(b.m); return MR(a.m*b.m, (A*b.r+a.r*(B+b.r)+6*U*A*B)*INFL+TINY)
    __rmul__ = __mul__
    def __getitem__(a, i): return MR(a.m[i], a.r[i])
    def up(a): return (abs(a.m)+a.r)*INFL+TINY               # upper bound of |x|
    @property
    def shape(a): return a.m.shape
def mr(x): return x if isinstance(x, MR) else MR(x)
def inv(a):                                                  # reciprocal of a disc not containing 0
    A = abs(a.m); assert np.all(A > 2*a.r); m = 1/a.m; return MR(m, (a.r/(A*(A-a.r))+8*U/A)*INFL+TINY)
def dot(A, B):
    n = A.m.shape[-1]; Aa, Ba = abs(A.m), abs(B.m)
    return MR(A.m@B.m, (Aa@B.r+A.r@(Ba+B.r)+8*(n+4)*U*(Aa@Ba))*INFL+TINY)
def usum(x): return float(np.sum(x))*INFL+TINY               # upper bound for a sum of nonnegative floats
def umax(*xs): return max(float(np.max(x)) for x in xs)
def mp2mr(vals):                                             # list of mpc/mpf -> MR; the conversion error of each part is below 2^-53 relative
    m = np.array([complex(v) for v in vals]); return MR(m, 4*U*abs(m)+TINY)

def load(path):
    d = json.load(open(path)); out = []
    for c in d['nodes']:
        om = mp.pi/2 if c['omega'] == 'pi/2' else mpf(float.fromhex(c['omega']))
        zz = [complex(float.fromhex(a), float.fromhex(b)) for a, b in c['z']]; assert zz[0] == 1
        out.append((om, float.fromhex(c['tau']), float.fromhex(c['s']), zz))
    return out, d['N']

def full(zz, n):                                             # array index k+n, k = -n..n, zero mode 0
    v = np.zeros(2*n+1, complex)
    for k, a in enumerate(zz, 1): v[n+k] = a; v[n-k] = a.conjugate()
    return v

def verify(na, nb, N, last, qH=48, qD=16):
    (oa, ta, sa, za), (ob, tb, sb, zb) = na, nb
    n = max(len(za), len(zb), 2); assert N >= n; J = N+n; K2 = J+n
    Za, Zb = full(za, n), full(zb, n); ks = np.arange(-n, n+1); odd = (ks % 2 != 0)
    d_mp = ob-oa; assert d_mp > 0; d = mp2mr([d_mp])[0]; dU = float(d.up()); dL = (abs(d.m)-float(d.r))*(1-1e-14)
    Dt, Ds, Dz = MR(tb)-MR(ta), MR(sb)-MR(sa), MR(Zb)-MR(Za)            # increments, as discs
    Zm = np.maximum(abs(Za), abs(Zb))*INFL                               # bound of |zbar_k(t)|
    Dzu, Dtu, Dsu = Dz.up(), float(Dt.up()), float(Ds.up()); Dzu[Zm == 0] = 0.0
    S = max(abs(sa), abs(sb)); ak = abs(ks).astype(float)
    zeta0, zeta1 = max(usum(abs(Za)), usum(abs(Zb))), max(usum(ak*abs(Za)), usum(ak*abs(Zb)))
    def at(t_num, t_den, top):
        """centre and exponentials e^{-ij omega}, |j| <= top, at t = t_num/t_den"""
        t = mpf(t_num)/t_den; om = oa+t*d_mp; tt = MR(t_num/t_den, U)
        base = mp.expj(-om); p = [mpc(1)]
        for j in range(top): p.append(p[-1]*base)
        e = mp2mr([p[-j].conjugate() if j < 0 else p[j] for j in range(-top, top+1)])
        return MR(ta)+tt*Dt, MR(sa)+tt*Ds, MR(Za)+tt*Dz, e, om
    def conv(a, b):
        """sum_{j+l=k} a_j b_l, |k| <= 2n; a, b on -n..n"""
        k = np.arange(-2*n, 2*n+1)[:, None]; l = k-ks[None, :]; ok = abs(l) <= n; li = np.where(ok, l+n, 0)
        return dot(MR(np.where(ok, b.m[li], 0), np.where(ok, b.r[li], 0)), MR(a.m[:, None], a.r[:, None]))[:, 0]
    def part(a, q): return MR(np.where(odd == q, a.m, 0), np.where(odd == q, a.r, 0))
    def oo(a, b): return conv(part(a, True), part(b, True))
    def rest(a, b): return conv(part(a, True), part(b, False))+conv(part(a, False), part(b, True))+conv(part(a, False), part(b, False))
    def wide(a):                                                         # -n..n  ->  -2n..2n
        m = np.zeros(4*n+1, complex); r = np.zeros(4*n+1); m[n:3*n+1] = a.m; r[n:3*n+1] = a.r; return MR(m, r)
    kk = np.arange(-2*n, 2*n+1)
    def h_and_dh(t_num, t_den):
        tau, s, z, e, om = at(t_num, t_den, n)
        p = e*z; dp = e*(Dz+(-1j*ks)*(d*z))
        R = rest(p, z); dR = rest(dp, z)+rest(p, Dz)
        h = wide((1j*ks)*(tau*z)+p)+oo(p, z)+s*R
        dh = wide((1j*ks)*(Dt*z+tau*Dz)+dp)+oo(dp, z)+oo(p, Dz)+Ds*R+s*dR
        return h, dh
    # crude termwise bound of |h''_k| for all t in [0,1]
    P0 = Zm; P1 = (Dzu+ak*dU*Zm)*INFL; P2 = (2*ak*dU*Dzu+ak**2*dU**2*Zm)*INFL
    cc = lambda a, b: np.convolve(a, b)*INFL
    po = lambda a, q: np.where(odd == q, a, 0.0)
    ooa = lambda a, b: cc(po(a, True), po(b, True)); rea = lambda a, b: cc(po(a, True), po(b, False))+cc(po(a, False), po(b, True))+cc(po(a, False), po(b, False))
    w1 = np.zeros(4*n+1); w1[n:3*n+1] = 2*ak*Dtu*Dzu+P2
    h2 = (w1+ooa(P2, Zm)+2*ooa(P1, Dzu)+2*Dsu*(rea(P1, Zm)+rea(P0, Dzu))+S*(rea(P2, Zm)+2*rea(P1, Dzu)))*INFL**3+TINY
    # --- D_x H at a point: rows k = -K2..K2, columns tau, s, j = -J..J (columns -1,0,1 are dropped later)
    kr = np.arange(-K2, K2+1); jc = np.arange(-J, J+1); L = kr[:, None]-jc[None, :]; okL = (abs(L) <= n) & (L != 0); Li = np.where(okL, L+n, 0)
    bothodd = (jc[None, :] % 2 != 0) & (L % 2 != 0)
    def take(v, i, ok): return MR(np.where(ok, v.m[i], 0), np.where(ok, v.r[i], 0))
    keep = np.r_[0, 1, 2+np.nonzero(abs(jc) >= 2)[0]]; wcol = np.r_[W_TAU, W_S, abs(jc[abs(jc) >= 2])].astype(float)
    def pad(v, m):                                                       # vector on -m..m to -K2..K2
        a = np.zeros(2*K2+1, complex); r = np.zeros(2*K2+1); a[K2-m:K2+m+1] = v.m; r[K2-m:K2+m+1] = v.r; return MR(a, r)
    def assemble(ct, cs, M_):
        m = np.concatenate([ct.m[:, None], cs.m[:, None], M_.m], 1)[:, keep]; r = np.concatenate([ct.r[:, None], cs.r[:, None], M_.r], 1)[:, keep]
        m = m[kr != 0]; r = r[kr != 0]; return MR(m, r)
    def D_at(t_num, t_den, both=False):
        tau, s, z, e, om = at(t_num, t_den, J); en = e[J-n:J+n+1]
        zl = take(z, Li, okL); el = take(en, Li, okL); ej = MR(np.broadcast_to(e.m[None, :], L.shape), np.broadcast_to(e.r[None, :], L.shape))
        c = MR(np.where(bothodd, 1, s.m), np.where(bothodd, 0, s.r)); es = (ej+el)
        M_ = c*(es*zl); M_ = MR(np.where(okL, M_.m, 0), np.where(okL, M_.r, 0)); dg = (1j*jc)*tau+e
        ii = jc+K2, np.arange(len(jc)); M_.m[ii] = dg.m; M_.r[ii] = dg.r
        p = en*z; D = assemble(pad((1j*ks)*z, n), pad(rest(p, z), 2*n), M_)
        if not both: return D, tau
        dp = en*(Dz+(-1j*ks)*(d*z)); dzl = take(Dz, Li, okL)
        dc = MR(np.where(bothodd, 0, Ds.m), np.where(bothodd, 0, Ds.r))
        des = (-1j*jc[None, :])*(d*ej)+(-1j*L)*(d*el)
        M1 = dc*(es*zl)+c*(des*zl+es*dzl); M1 = MR(np.where(okL, M1.m, 0), np.where(okL, M1.r, 0)); dg = (1j*jc)*Dt+(-1j*jc)*(d*e); M1.m[ii] = dg.m; M1.r[ii] = dg.r
        return D, tau, assemble(pad((1j*ks)*Dz, n), pad(rest(dp, z)+rest(p, Dz), 2*n), M1)
    # --- approximate inverse (own LU solve, not symmetrised); index sets
    Dm, taum = D_at(1, 2); kn = kr[kr != 0]; lowr = abs(kn) <= N; jj = jc[abs(jc) >= 2]; lowc = np.r_[True, True, abs(jj) <= N]
    A = np.linalg.solve(Dm.m[np.ix_(lowr, lowc)], np.eye(2*N, dtype=complex)); wrow = wcol[lowc]
    tm = MR(taum.m, taum.r); tmL = float(abs(tm.m)-tm.r)*(1-1e-14); assert tm.m.real > 0 and tmL > 0
    colA = np.full(2*K2+1, 1/tmL*INFL); colA[K2-N:K2+N+1] = np.insert((wrow@abs(A))*INFL, N, 0.0)     # |A e_k|, index k+K2; k = 0 is no coordinate
    M = umax(colA); hiK = kn[~lowr]; itm = inv(tm)
    def norm_A_times(B):
        """upper bounds of the X-norm of A times the columns of B (rows kn)"""
        lo = dot(MR(A), B[lowr, :]); hi = B[~lowr, :]
        return lo, hi
    def colnorms(lo, hi): return ((wrow @ lo.up())+hi.up().sum(0)/tmL)*INFL**2          # |k|*1/(|k| tau_m) = 1/tau_m on the high rows
    # --- residual
    ck = colA[kk+K2].copy(); ck[2*n] = 0.0                                # |A e_k| for |k| <= 2n; the k = 0 component does not belong to H
    h2n = usum(ck*h2); Y0 = 0.0; G = 0.0; dH_ = 0.5/qH
    def vec(v):
        q = pad(v, 2*n) if 2*n <= K2 else None; return q[kr != 0]
    for i in range(qH):
        h, dh = h_and_dh(2*i+1, 2*qH); B = MR(np.stack([vec(h).m, vec(dh).m], 1), np.stack([vec(h).r, vec(dh).r], 1)); nh, ndh = colnorms(*norm_A_times(B))
        Y0 = max(Y0, (nh+dH_*ndh+dH_**2/2*h2n)*INFL); G = max(G, (ndh+dH_*h2n)*INFL)
    # --- I - A D(t) on the columns tau, s, 2 <= |j| <= J, and |A D'(t)|
    ZL = np.where(okL, Zm[Li], 0.0); DZL = np.where(okL, Dzu[Li], 0.0)
    D1 = np.where(bothodd, 0.0, 2*Dsu*ZL)+np.where(bothodd, 1.0, S)*((abs(jc[None, :])+abs(L))*dU*ZL+2*DZL)       # crude bound of |D'_kj|
    D1[jc+K2, np.arange(len(jc))] = abs(jc)*(Dtu+dU)
    c1 = np.zeros(2*K2+1); c1[K2-n:K2+n+1] = ak*Dzu; c2 = np.zeros(2*K2+1); c2[K2-2*n:K2+2*n+1] = rea(P1, Zm)+rea(P0, Dzu)
    D1 = np.concatenate([c1[:, None], c2[:, None], D1], 1)[:, keep]; D1n = (colA*(kr != 0))@D1*INFL**3                          # bound of |A D'(t) e_c|
    # crude bound of |D''_kj|, for the variation of A D'(t)
    D2 = np.where(bothodd, 0.0, 2*Dsu*((abs(jc[None, :])+abs(L))*dU*ZL+2*DZL))+np.where(bothodd, 1.0, S)*((jc[None, :].astype(float)**2+L.astype(float)**2)*dU**2*ZL+2*(abs(jc[None, :])+abs(L))*dU*DZL)
    D2[jc+K2, np.arange(len(jc))] = jc.astype(float)**2*dU**2; c2 = np.zeros(2*K2+1); c2[K2-2*n:K2+2*n+1] = rea(P2, Zm)+2*rea(P1, Dzu)
    D2 = np.concatenate([np.zeros((2*K2+1, 1)), c2[:, None], D2], 1)[:, keep]; D2n = (colA*(kr != 0))@D2*INFL**3
    Z0 = 0.0; DD = 0.0; dD = 0.5/qD; pos = {('c', c): i for i, c in enumerate(np.nonzero(lowc)[0])}
    for i in range(qD):
        D, tau, Dp = D_at(2*i+1, 2*qD, True)
        lo, hi = norm_A_times(D); lo = MR(lo.m.copy(), lo.r)
        lo2 = lo.m; ci = np.nonzero(lowc)[0]; lo2[np.arange(2*N), ci] -= 1; lo = MR(lo2, (lo.r+4*U*(abs(lo2)+1))*INFL)
        # high rows: for the columns N < |j| <= J the entry (j, j) of A D is D_jj/(i j tau_m); its defect 1 - D_jj/(i j tau_m) = (i j tau_m - D_jj)/(i j tau_m)
        him, hir = hi.m.copy(), hi.r.copy()
        for c in np.nonzero(~lowc)[0]:
            j = jj[c-2]; r_ = int(np.nonzero(hiK == j)[0][0]); x = MR(1j*j)*tm-MR(him[r_, c], hir[r_, c]); him[r_, c] = x.m; hir[r_, c] = x.r
        a = colnorms(lo, MR(him, hir)); lo1, hi1 = norm_A_times(Dp); b = colnorms(lo1, hi1)
        Z0 = max(Z0, umax((a+dD*np.minimum(D1n, (b+dD*D2n)*INFL))*INFL/wcol)); DD = max(DD, umax((b+dD*D2n)*INFL/wcol))
    tailZ = (0.5*Dtu+(1+2*zeta0)/(J+1))/tmL*INFL**3                       # all columns |j| > J
    tailD = (Dtu+dU+dU*zeta0+(2*Dsu*zeta0+2*usum(Dzu)+dU*zeta1)/(J+1))/tmL*INFL**3
    Z0 = max(Z0, tailZ); DD = max(DD, tailD)
    # --- bilinear part: maximum over pairs of coordinates (valid if |s| <= 1 in the ball)
    ck_all = colA.copy(); ck_all[K2] = 0.0
    Kt = M/16                                                             # pairs (tau, j)
    sj = [2*usum(np.where((j % 2 != 0) & odd, 0.0, Zm)*np.where((j+ks != 0), ck_all[np.clip(j+ks+K2, 0, 2*K2)], 0.0))/(8*abs(j)) for j in jj]    # pairs (s, j), |j| <= J
    Ks = max(max(sj), 2*zeta0/tmL/(8*(J+1)))
    a_ = np.abs(jj)[:, None]*np.abs(jj)[None, :]; su = jj[:, None]+jj[None, :]; ck2 = np.where(abs(su) > K2, 1/tmL*INFL, ck_all[np.clip(su+K2, 0, 2*K2)]); ck2 = np.where(su == 0, 0.0, ck2)
    cpair = np.where((jj[:, None] % 2 != 0) & (jj[None, :] % 2 != 0), 1.0, S); Kz = max(umax(2*cpair*ck2/a_), M/(J+1))
    K = max(Kt, Ks, Kz)*INFL**4
    # --- radius: Y0 + Z0 r + K r^2 + M r^3/32 < r
    r = Y0/(1-Z0) if Z0 < 1 else float('nan')
    for _ in range(60): r = Y0/(1-Z0-K*r-M*r*r/32) if Z0+K*r+M*r*r/32 < 1 else float('nan')
    r = r*1.02; Z = (Z0+K*r+M*r*r/32)*INFL; okC = bool(Z < 1 and (Y0+Z*r)*INFL < r and S+r/8 <= 1)
    # --- derivative
    vt = Dt*inv(d); vtL = float(vt.m.real-vt.r)*(1-1e-14) if vt.m.real > 0 else -1.0; V0 = usum(Dzu)/dL*INFL; vsU = Dsu/dL*INFL
    Rq = (r*DD/dL+M*r*r*(0.5+(zeta0+zeta1/2+r/2+V0)/32+vsU/4))*INFL**3; rho = ((G/dL+Rq)/(1-Z))*INFL**3
    oaL, obL = float(oa)*(1-1e-15), float(ob)*(1-1e-15)
    m1 = oaL*(vtL-rho/16)-(ta+r/16); m2 = obL*(vtL-rho/16)-(tb+r/16); okD = bool(m1 > 1e-10 and m2 > 1e-10)
    okS = bool(ta-r/16 > 0 and tb-r/16 > 0 and (last or (sa-r/8 > 0 and sb-r/8 > 0))); extra = {}
    if last:
        ex = np.zeros(2*n+1, complex); ex[n+2], ex[n-2] = (2-1j)/5, (2+1j)/5; ex[n+1] = ex[n-1] = 1
        dist = 16*abs(tb-1)+8*abs(sb)+usum(ak*(abs(Zb-ex)+4*U)); vsm = (Ds*inv(d)); sp = float(vsm.m.real+vsm.r)+rho/8
        okS = bool(okS and dist*INFL < r and sp < 0); extra = dict(dist_to_exact=float(dist), upper_bound_of_ds=float(sp))
    a1 = (vtL*0+float(vt.m.real)); Tlo, Thi = min(ta, tb)-r/16, max(ta, tb)+r/16; T1lo, T1hi = a1-float(vt.r)-rho/16, a1+float(vt.r)+rho/16
    dal = [(Tlo-obL*T1hi*(1+1e-14))/Tlo**2 if Tlo-obL*T1hi < 0 else None, None]
    return dict(n=n, N=N, Y0=Y0, Z0=Z0, K=K, M=M, r=r, Z=Z, rho=rho, tailZ=tailZ, DD=DD/dL, margin=min(m1, m2), rel_margin=float(min(m1/ta, m2/tb)), okC=okC, okD=okD, okS=okS, **extra)

def job(a):
    path, i, qH, qD = a; nodes, N = load(path)
    try: return dict(cell=i, **verify(nodes[i], nodes[i+1], N[i], i == len(N)-1, qH, qD))
    except Exception as e:
        import traceback; return dict(cell=i, okC=False, okD=False, okS=False, error=traceback.format_exc())
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    path, first, stop, procs, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    qH, qD = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (48, 16)
    with ProcessPoolExecutor(procs) as ex: res = list(ex.map(job, [(path, i, qH, qD) for i in range(first, stop)]))
    json.dump(res, open(out, 'w'), indent=0)
    bad = [r for r in res if not (r['okC'] and r['okD'] and r['okS'])]
    print('cells', first, '..', stop-1, 'verified:', len(res)-len(bad), 'of', len(res)); print('failed:', bad[:4])
    good = [r for r in res if 'Z' in r]
    if good: print('max Z %.4f  max r %.3e  max M %.2f  max rho %.3f  min rel. margin of (4.11) %.4f' % tuple([max(r[q] for r in good) for q in ('Z', 'r', 'M', 'rho')]+[min(r['rel_margin'] for r in good)]))
