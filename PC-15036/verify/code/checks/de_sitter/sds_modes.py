"""Radial determinants on Schwarzschild-de Sitter strictly in D=4 (xi=1), order M^n h^k, n<=3, k<=2.   f = 1-2M/r-h r^2 ,  f psi'' + f' psi' = (1/f + v) psi , v = V/f:
minimal scalar  L/r^2 + 2M/r^3 - 2h ;  photon L/r^2 ;  Regge-Wheeler L/r^2 - 6M/r^3 ;  Zerilli with Lambda: Kodama-Ishibashi (hep-th/0305147), scalar type, n=2.       L = l(l+1).
ln W[u, psi] with u = regular (Frobenius) solution, psi = decaying solution; both normalised by their local expansions without a constant term.  Ball arithmetic."""
import sys
from math import comb
from flint import arb, fmpq, ctx
NN, KK = 3, 2; ORD = [(n, k) for k in range(KK+1) for n in range(NN+1)]; P = 9; Z = arb(0)
def potential(kind, l):
    """v = sum M^i h^j v_ij r^(-2-i+2j)"""
    L = l*(l+1); v = {(0, 0): fmpq(L)}
    if kind == 'scalar': v[(1, 0)] = fmpq(2); v[(0, 1)] = fmpq(-2)
    if kind == 'RW': v[(1, 0)] = fmpq(-6)
    if kind == 'Zerilli':        # V/f = [16m^3+32m^2+48m^2 x+144m x^2+144x^3-288x^2 h r^2]/(16 r^2 (m+3x)^2) , x = 2M/r , m = L-2
        m = fmpq(L-2); inv = [fmpq((i+1)*(-3)**i)/m**(i+2) for i in range(NN+1)]; n0 = [16*m**3+32*m**2, 48*m**2, 144*m, fmpq(144)]; n1 = [fmpq(0), fmpq(0), fmpq(-288), fmpq(0)]
        for i in range(NN+1):
            for j, nu in ((0, n0), (1, n1)): v[(i, j)] = sum((nu[a]*inv[i-a] for a in range(i+1)), fmpq(0))*fmpq(2)**i/16
        assert v[(0, 0)] == L
    return {k: x for k, x in v.items() if x != 0}
cs = lambda i, j: comb(i+j, i)*2**i                                   # 1/f = sum cs(i,j) M^i h^j r^(-i+2j)
def regular(l, v, KM, R):
    """u_nk = sum_p ln^p r sum_s a[p][s] r^(l+1-n+2k+s) ; returns {(n,k): (u, u')} at R"""
    a = {}; vv = {k: arb(x) for k, x in v.items() if k != (0, 0)}
    for (n, k) in ORD:
        A = [[Z]*(KM+1) for _ in range(P+2)]; e0 = l+1-n+2*k
        for s in range(KM+1):
            e = e0+s; S = [Z]*P
            for p in range(P):
                t = A[p][s-2] if s >= 2 else Z
                def dd(B, q, c2, c1): return c2*(B[p][s]*(q*(q-1))+B[p+1][s]*((2*q-1)*(p+1))+B[p+2][s]*((p+1)*(p+2)))+c1*(B[p][s]*q+B[p+1][s]*(p+1)) if p+2 < P+2 else Z
                if n: t = t+dd(a[(n-1, k)], e+1, 2, -2)
                if k: t = t+dd(a[(n, k-1)], e-2, 1, 2)
                for i in range(n+1):
                    for j in range(k+1):
                        if i+j == 0: continue
                        B = a[(n-i, k-j)][p]
                        if s >= 2: t = t+B[s-2]*cs(i, j)
                        if (i, j) in vv: t = t+B[s]*vv[(i, j)]
                S[p] = t
            D = e*(e-1)-l*(l+1)
            if D:
                for p in range(P-1, -1, -1): A[p][s] = (S[p]-A[p+1][s]*((2*e-1)*(p+1))-A[p+2][s]*((p+1)*(p+2)))/D
            else:                                                     # resonance: logarithm; free constant 0
                for p in range(P-2, -1, -1): A[p+1][s] = (S[p]-A[p+2][s]*((p+1)*(p+2)))/((2*e-1)*(p+1))
                A[0][s] = arb(1) if (n, k) == (0, 0) and e == l+1 else Z
        a[(n, k)] = A
    return {nk: value(a[nk], lambda s: l+1-nk[0]+2*nk[1]+s, KM, R) for nk in ORD}
def value(A, ex, KM, R):
    lg = arb(R).log(); s0 = s1 = Z
    for s in range(KM+1):
        c = dc = Z
        for p in range(P-1, -1, -1): c = c*lg+A[p][s]
        for p in range(P-1, 0, -1): dc = dc*lg+A[p][s]*p
        w = arb(R)**ex(s); s0 = s0+c*w; s1 = s1+(c*ex(s)+dc)*w/R
    return s0, s1
def decaying(l, v, KM, R):
    """psi = e^-r g , g_nk = sum_p ln^p r sum_s b[p][s] r^(3k-s)"""
    b = {}; vv = {k: arb(x) for k, x in v.items() if k != (0, 0)}; L = l*(l+1)
    for (n, k) in ORD:
        B = [[Z]*(KM+1) for _ in range(P+2)]
        for s in range(KM+1):
            e = 3*k-s; S = [Z]*P                                      # equation at r^(e-1):  g'' - 2 g' - L g/r^2 = source
            for p in range(P):
                def g(C, top, q, d):                                  # d-th derivative (d=0,1,2) of g: coefficient from the term with exponent q
                    i = top-q
                    if not 0 <= i <= KM: return Z
                    if d == 0: return C[p][i]
                    if d == 1: return C[p][i]*q+C[p+1][i]*(p+1)
                    return C[p][i]*(q*(q-1))+C[p+1][i]*((2*q-1)*(p+1))+C[p+2][i]*((p+1)*(p+2))
                t = g(B, 3*k, e+1, 0)*L-g(B, 3*k, e+1, 2) if s else Z
                # c2 r^al psi'' + c1 r^(al-1) psi' with psi'' = g''-2g'+g , psi' = g'-g
                def dd(C, top, al, c2, c1): q = e-1-al; return c2*(g(C, top, q, 0)-2*g(C, top, q+1, 1)+g(C, top, q+2, 2))+c1*(g(C, top, q+2, 1)-g(C, top, q+1, 0))
                if n: t = t+dd(b[(n-1, k)], 3*k, -1, 2, -2)
                if k: t = t+dd(b[(n, k-1)], 3*k-3, 2, 1, 2)
                for i in range(n+1):
                    for j in range(k+1):
                        if i+j == 0: continue
                        C, top = b[(n-i, k-j)], 3*(k-j); t = t+g(C, top, e-1+i-2*j, 0)*cs(i, j)
                        if (i, j) in vv: t = t+g(C, top, e+1+i-2*j, 0)*vv[(i, j)]
                S[p] = t
            if e:
                for p in range(P-1, -1, -1): B[p][s] = (S[p]+B[p+1][s]*(2*(p+1)))/(-2*e)
            else:
                for p in range(P-2, -1, -1): B[p+1][s] = S[p]/(-2*(p+1))
                B[0][s] = arb(1) if (n, k) == (0, 0) else Z
        b[(n, k)] = B
    ex = (-arb(R)).exp(); val = {}
    for nk in ORD: g0, g1 = value(b[nk], lambda s: 3*nk[1]-s, KM, R); val[nk] = (ex*g0, ex*(g1-g0))
    ser = {(n, k, 3*k-s, p): b[(n, k)][p][s] for (n, k) in ORD for s in range(3*k+3*KK+5) for p in range(P) if not b[(n, k)][p][s] == 0}
    return val, ser
def pmul(A, B, ok):
    C = {}
    for x, u in A.items():
        for y, w in B.items():
            z = tuple(i+j for i, j in zip(x, y))
            if ok(z): C[z] = C.get(z, Z)+u*w
    return C
def plog(Y, ok):                                                      # ln(1+Y), Y of order M or h
    T = dict(Y); p = dict(Y)
    for j in range(2, NN+KK+1):
        p = pmul(p, Y, ok)
        for z, c in p.items(): T[z] = T.get(z, Z)+c*fmpq((-1)**(j+1), j)
    return T
def constant(ser):
    """coefficient of r^0 ln^0 r in ln g at order (3,2): removed, so that ln psi contains only the local terms"""
    ok = lambda z: z[0] <= NN and z[1] <= KK and z[2] >= -(3*KK+4)+3*z[1]-3*KK
    inv = {(0, 0, 0, 0): arb(1)}; u = {z: -c for z, c in ser.items() if z[:2] == (0, 0) and z != (0, 0, 0, 0)}; p = dict(inv)
    for _ in range(3*KK+5):
        p = pmul(p, u, ok)
        for z, c in p.items(): inv[z] = inv.get(z, Z)+c
    return plog(pmul({z: c for z, c in ser.items() if z[:2] != (0, 0)}, inv, ok), ok).get((3, 2, 0, 0), Z)
def lndet(kind, l, order=(3, 2), R=50, KM=420, KA=118, prec=420):
    ctx.prec = prec; v = potential(kind, l); u = regular(l, v, KM, R); w, ser = decaying(l, v, KA, R); ok = lambda z: z[0] <= NN and z[1] <= KK
    A = pmul({k: x[1] for k, x in u.items()}, {k: x[0] for k, x in w.items()}, ok); B = pmul({k: x[0] for k, x in u.items()}, {k: x[1] for k, x in w.items()}, ok)
    W = pmul({k: A[k]-B[k] for k in A}, {(0, 0): arb(1), (1, 0): arb(-2)/R, (0, 1): -arb(R)**2}, ok)
    T = plog({k: x/W[(0, 0)] for k, x in W.items() if k != (0, 0)}, ok)
    return T[order]-(constant(ser) if order == (3, 2) else 0)
if __name__ == '__main__':
    for kind, l0 in (('scalar', 0), ('photon', 1), ('RW', 2), ('Zerilli', 2)):
        print(kind, [(l, (lndet(kind, l)-4*l*(l+1)).mid().str(24, radius=False)) for l in range(l0, l0+4)], flush=True)
