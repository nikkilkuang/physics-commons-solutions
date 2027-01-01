"""Section 8, M_III: exact speeds of zeros at integer t=n, where |f'| has narrow peaks that the grids of miii_pie.py miss.
At t=n the zeros of N(.,n) are s=j (j=1,2,...) and the zeros of R_n, among them s=0.  By (S2) f'(n)=-R_j(n)/R_n(j) at s=j; at s=0 f'(n)=-M_III(0,n)/R_n'(0).
Exact rational arithmetic; compared with a difference quotient of the zero of N.  Then the branch points next to (s,t)=(0,n), n even, and (2,n), n odd."""
import mpmath as mp
from fractions import Fraction as Fr
from multiprocessing import Pool
from ass_on_d import NV
mp.mp.dps = 30
P = lambda x: ((Fr(x)-Fr(3, 2))*(Fr(x)-Fr(5, 2)))**2
Q = lambda x: (Fr(x)+Fr(1, 2))**4
def g(n, t):                                        # [x^n]((1+x)/(1-x))^t
    a, b = Fr(1), Fr(2*t)
    for k in range(2, n+1): a, b = b, (2*t*b+(k-2)*a)/k
    return b
def r(n, x):                                        # x(x+1)...(x+n-1)/(n-1)!
    v = Fr(x)
    for k in range(1, n): v = v*(x+k)/k
    return v
def R(n, t): return P(n)*P(t)*n*g(n, t)+Q(n)*Q(t)*(r(n, Fr(t, 2))+(2*r(n//2, Fr(t)) if n % 2 == 0 else 0))
def speed(j, n):                                    # |f'(n)| at the zero s=j
    if j: return R(j, n)/R(n, j)
    dg = Fr(2, n) if n % 2 else Fr(0)               # g_n'(0)
    return (Fr(225, 16)*P(n)+Q(n)/8)/(P(n)*Fr(225, 16)*n*dg+Q(n)/16*(Fr(1, 2)+(0 if n % 2 else 2)))
def numeric(j, n):
    h = mp.mpf(10)**-10; d = mp.mpf(10)**-8
    def z(t):
        s = mp.mpf(j)
        for _ in range(60):
            ds = NV(s, t)*2*d/(NV(s+d, t)-NV(s-d, t)); s -= ds
            if abs(ds) < 1e-22: break
        return s
    return float(mp.re((z(n+h)-z(n-h))/(2*h)))
def branch(a):
    """zero of N and dN/ds next to (j,n): Newton's method with steps limited to 0.05 in s, stopped outside |s-j|<1, |t-n|<0.1"""
    j, n = a; d = mp.mpf(10)**-8; c = 1/NV(mp.mpc(j, 1), mp.mpf(n)); best = None
    F = lambda s, t: (c*NV(s, t), c*(NV(s+d, t)-NV(s-d, t))/(2*d), c*(NV(s+d, t)-2*NV(s, t)+NV(s-d, t))/d**2)
    L = mp.log(n)+1.3; starts = [(-1/(360*L), n+1.5e-5/L)] if j == 0 else [(j+x, n+mp.mpc(u, v)) for x in (-.4, -.25, .25, .4) for u in (-.01, .01) for v in (0, .004)]
    for s, t in starts:
        s, t = mp.mpmathify(s), mp.mpmathify(t); k = 0
        while k < 60:
            f, fs, fss = F(s, t); fp, fsp, _ = F(s, t+d); fm, fsm, _ = F(s, t-d); ft = (fp-fm)/(2*d); fst = (fsp-fsm)/(2*d)
            D = fs*fst-ft*fss
            if D == 0: break
            ds = (f*fst-ft*fs)/D; dt = (fs*fs-f*fss)/D; m = max(1, abs(ds)/mp.mpf('.05')); s -= ds/m; t -= dt/m; k += 1
            if abs(s-j) > 1 or abs(t-n) > .1: break
            if abs(ds)+abs(dt) < 1e-13:
                if best is None or abs(t-n) < abs(best[1]-n): best = (s, t)
                break
    return j, n, best
if __name__ == '__main__':
    with Pool(8) as p:
        big = [(0, n) for n in (6, 16, 50, 1000, 10000)]+[(2, n) for n in (7, 15, 41, 101, 1001, 10001)]
        ex = p.starmap(speed, big); nu = p.starmap(numeric, [a for a in big if a[1] < 2000]); nu = dict(zip([a for a in big if a[1] < 2000], nu))
        for a, v in zip(big, ex): print("s=%d, t=%5d: |f'| = %.5f%s" % (a[0], a[1], float(v), '   (difference quotient %.5f)' % -nu[a] if a in nu else ''))
        ok = all(speed(0, n) == 90*P(n)/Q(n)+Fr(4, 5) for n in range(2, 60, 2)) and all(speed(2, n) == (16*n*P(n)+625*(n+10)*Q(n))/(16*n*P(n)+2500*Q(n)) for n in range(1, 60, 2))
        print("closed forms 90P/Q+4/5 (s=0, n even; limit 90.8) and (16nP+625(n+10)Q)/(16nP+2500Q) (s=2, n odd; limit 641/16=40.0625): %s" % ok)
        tab = p.starmap(speed, [(j, n) for n in range(1, 121) for j in range(0, 41)], chunksize=40)
        tab = {(j, n): tab[(n-1)*41+j] for n in range(1, 121) for j in range(0, 41)}
        for j in range(0, 7): print("s=%d: max |f'(n)| over 3<=n<=120: even n %.3f, odd n %.3f" % (j, max(tab[j, n] for n in range(4, 121, 2)), max(tab[j, n] for n in range(3, 121, 2))))
        print("7<=s<=40, 3<=n<=120: max |f'(n)| = %.3f; largest values for n=1, 2: %.3f, %.3f" % (max(tab[j, n] for n in range(3, 121) for j in range(7, 41)), max(tab[j, 1] for j in range(41)), max(tab[j, 2] for j in range(41))))
        for j, n, b in p.imap(branch, [(0, n) for n in (6, 16, 50, 1000)]+[(2, n) for n in (15, 41, 101, 401)]):
            print("next to s=%d, t=%4d: branch point t*-n = %s, s*-%d = %s, |f'(n)| |t*-n|^(1/2) = %.3f" % (j, n, mp.nstr(b[1]-n, 4), j, mp.nstr(b[0]-j, 4), float(speed(j, n))*float(abs(b[1]-n))**.5) if b else "next to s=%d, t=%d: none found" % (j, n))
