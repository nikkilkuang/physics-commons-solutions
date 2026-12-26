"""Independent check of the fixed-spin mechanical form B for common-speed di-rings.

Written from scratch by the reviewer from Iguchi-Mishima, arXiv:1008.4290, Appendix B
(di-ring II), not from the run's code. Units G5=1, c0=pi/2.

Spacings x = (a21, a32, a43, a54, a65, a76) = (p, l, g-q, q, k, d).
"""
import sys
import mpmath as mp

mp.mp.dps = 50
C0 = mp.pi / 2


def positions(x):
    a = [mp.mpf(0)]
    for s in x:
        a.append(a[-1] + s)
    return a  # a[0]=a1,...,a[6]=a7


def phys(x, sign=(1, 1)):
    a = positions(x)
    A = lambda i, j: a[i - 1] - a[j - 1]
    bL = sign[0] * mp.sqrt(2 * A(3, 1) * A(6, 1) * A(7, 1) / (A(2, 1) * A(5, 1)))
    bR = sign[1] * mp.sqrt(2 * A(4, 3) * A(6, 4) * A(7, 4) / (A(4, 2) * A(5, 4)))
    M = 3 * mp.pi / 4 * (A(3, 1) + A(6, 4))
    den = A(4, 3) * A(5, 1) * bL + A(3, 1) * A(5, 4) * bR
    JL = -mp.pi / 2 * (A(5, 1) * bL - A(5, 4) * bR) * (A(2, 1) * A(4, 3) * A(5, 1) * bL - A(3, 1) * A(4, 2) * A(5, 4) * bR) / (A(4, 1) * den)
    JR = mp.pi / 2 * A(4, 1) * A(5, 1) * A(5, 4) * bL * bR / den
    J = -mp.pi / 2 * (A(2, 1) * A(5, 1) * bL + A(4, 2) * A(5, 4) * bR) / A(4, 1)
    OmL = -A(4, 1) / (A(5, 1) * bL - A(5, 4) * bR)
    OmR = -(A(3, 1) / bL + A(4, 3) / bR) / A(4, 1)
    SL = A(2, 1) * A(3, 2) * A(4, 2) * A(6, 2) * (A(5, 1) * bL - A(5, 4) * bR) ** 2 / (A(4, 1) * A(5, 2) * A(7, 2)) ** 2
    SR = 2 * A(6, 1) * A(6, 2) * A(6, 4) * A(6, 5) * A(7, 1) * A(7, 3) * A(7, 4) / (A(6, 3) * A(7, 2) * A(7, 5)) ** 2
    AL = 4 * mp.pi ** 2 * A(3, 2) * mp.sqrt(SL)
    AR = 4 * mp.pi ** 2 * A(6, 5) * mp.sqrt(SR)
    TL = 1 / (2 * mp.pi * mp.sqrt(SL))
    TR = 1 / (2 * mp.pi * mp.sqrt(SR))
    perL2 = A(2, 1) * A(4, 2) * A(5, 3) * A(6, 2) * A(7, 3) / (2 * A(3, 1) * A(4, 3)) * (den / (A(4, 1) * A(5, 2) * A(6, 3) * A(7, 2))) ** 2
    perR2 = A(7, 1) * A(7, 3) * A(7, 4) * A(7, 6) / (A(7, 2) ** 2 * A(7, 5) ** 2)
    return dict(M=M, JL=JL, JR=JR, J=J, OmL=OmL, OmR=OmR, AL=AL, AR=AR, TL=TL, TR=TR,
                perL2=perL2, perR2=perR2, l=x[1], k=x[4], g=x[2] + x[3], d=x[5])


def jac(fun, x, h=mp.mpf('1e-20')):
    """Central differences at 50 digits; error O(h^2) ~ 1e-40."""
    base = fun(x)
    cols = []
    for i in range(len(x)):
        xp = list(x); xm = list(x)
        xp[i] += h; xm[i] -= h
        fp, fm = fun(xp), fun(xm)
        cols.append([(a - b) / (2 * h) for a, b in zip(fp, fm)])
    return base, mp.matrix([[cols[j][i] for j in range(len(x))] for i in range(len(base))])


def charges(x, sign=(1, 1)):
    """Physical functions with Komar J_R sign corrected so that J_L+J_R = J_ADM."""
    P = phys(x, sign)
    return dict(jL=P['JL'] / C0, jR=-P['JR'] / C0, logsL=mp.log(P['AL']), logsR=mp.log(P['AR']),
                UL=-mp.log(P['perL2']) / 2, UR=-mp.log(P['perR2']) / 2, OmL=P['OmL'], OmR=P['OmR'],
                M=P['M'], J=P['J'], TL=P['TL'], TR=P['TR'], AL=P['AL'], AR=P['AR'])


def background(s, f, guess, sign=(1, 1)):
    s, f = mp.mpf(s), mp.mpf(f)
    l, k = f * s, (1 - f) * s

    def eqs(p, q, d):
        x = [p, l, 1 - q, q, k, d]
        P = phys(x, sign)
        return [mp.log(P['perL2']), mp.log(P['perR2']), P['OmL'] - P['OmR']]
    p, q, d = mp.findroot(eqs, guess, tol=mp.mpf(10) ** (-40), maxsteps=200)
    return [p, l, 1 - q, q, k, d]


def Bform(x, sign=(1, 1)):
    keys = ['jL', 'jR', 'logsL', 'logsR', 'UL', 'UR']

    def F(y):
        c = charges(y, sign)
        return [c[k] for k in keys] + [y[1], y[4], y[2] + y[3], y[5]]
    base, Jm = jac(F, x)
    # null space of spin rows
    S = mp.matrix([[Jm[i, j] for j in range(6)] for i in range(2)])
    # basis: solve for first two coordinates (p, q) in terms of the other four
    A = mp.matrix([[S[i, j] for j in (0, 3)] for i in range(2)])
    Bm = mp.matrix([[S[i, j] for j in (1, 2, 4, 5)] for i in range(2)])
    X = -(mp.inverse(A) * Bm)  # 2x4
    N = mp.zeros(6, 4)
    for c in range(4):
        N[0, c] = X[0, c]; N[3, c] = X[1, c]
    for c, j in enumerate((1, 2, 4, 5)):
        N[j, c] = 1
    D = Jm * N  # rows: jL,jR,logsL,logsR,UL,UR,l,k,g,d
    Bmat = mp.zeros(4, 4)
    for a in range(4):
        for b in range(4):
            Bmat[a, b] = (D[8, a] * D[4, b] + D[9, a] * D[5, b] - D[6, a] * D[2, b] - D[7, a] * D[3, b])
    asym = max(abs(Bmat[a, b] - Bmat[b, a]) for a in range(4) for b in range(4))
    scale = max(abs(Bmat[a, b]) for a in range(4) for b in range(4))
    Bs = (Bmat + Bmat.T) / 2
    ev = mp.eigsy(Bs)[0]
    spin_check = max(abs(D[i, c]) for i in range(2) for c in range(4))
    return [ev[i] for i in range(4)], asym / scale, spin_check, Bs
