# "Other cases" of Lemma 4: exact check of the two symmetries on a general field (2.2),
# and an independent enumeration of the case analysis for all six sign cases.
from sympy import *
x, y, d, cc, X = symbols('x y d c X')
c = symbols('c1:4')
co = symbols('u0:40')
it = iter(co)
def gen(n):
    return sum(next(it)*x**k for k in range(n))
a1, b1, B1 = gen(3), gen(3), gen(2) + y*next(it)
a2, b2, B2 = gen(3), gen(3), gen(2) + y*next(it)
z = x*(x - d)
P = z**2*a1 + z*y*b1 + y**2*B1
Q = z**2*a2 + z*y*b2 + y**2*B2
def quad(F, x0):       # quadratic part at (x0,0) as polynomial in x (=x-x0) and y
    p = Poly(expand(F.subs(x, x0 + x)), x, y)
    return sum(cf*x**a*y**b for (a, b), cf in p.terms() if a + b == 2)
def np_nq(P, Q):
    # at p: c=-y/(d x): quadratic part (d^2x^2 G_p(c), d^2x^2 S(c));  at q: c=y/(d x')
    s = {x: 1, y: -d*cc}
    Gp, S = [expand(quad(F, 0).subs(s)/d**2) for F in (P, Q)]
    s = {x: 1, y: d*cc}
    Gq, Sq = [expand(quad(F, d).subs(s)/d**2) for F in (P, Q)]
    return expand(S + d*cc*Gp), expand(Sq - d*cc*Gq), Gp, Gq
n_p, n_q, Gp, Gq = np_nq(P, Q)
# T1: (x,t)->(d-x,-t)
P1, Q1 = P.subs(x, d - x), -Q.subs(x, d - x)
m_p, m_q, Gp1, Gq1 = np_nq(P1, Q1)
print('T1: n_p -> -n_q:', expand(m_p + n_q) == 0, ' n_q -> -n_p:', expand(m_q + n_p) == 0, ' G_p<->G_q:', expand(Gp1 - Gq) == 0, expand(Gq1 - Gp) == 0)
# derivative of h_i = y - c_i z along the flow
ci = symbols('ci')
hd = Q - ci*(2*x - d)*P
hd1 = Q1 - ci*(2*x - d)*P1
print('T1: hdot -> -hdot at the mirror point:', expand(hd1 + hd.subs(x, d - x)) == 0)
# T2: y->-y
P2, Q2 = P.subs(y, -y), -Q.subs(y, -y)
m_p, m_q, Gp2, Gq2 = np_nq(P2, Q2)
print('T2: n_p(c) -> -n_p(-c):', expand(m_p + n_p.subs(cc, -cc)) == 0, ' n_q(c) -> -n_q(-c):', expand(m_q + n_q.subs(cc, -cc)) == 0,
      ' G_p(c)->G_p(-c):', expand(Gp2 - Gp.subs(cc, -cc)) == 0)
hd2 = Q2 - (-ci)*(2*x - d)*P2      # new parabola coefficient -ci
print('T2: hdot -> -hdot at the mirror point:', expand(hd2 + hd.subs(y, -y)) == 0)

# ---------- enumeration, all six sign cases, tables generated from the interlacing -------------
from itertools import permutations, product
cyc_p = ['R3', 'R2', 'R1', 'L3', 'L2', 'L1']
cyc_q = ['r1', 'r2', 'r3', 'l1', 'l2', 'l3']           # small letters: separatrices of q
out_p = {'R1', 'R3', 'L2'}; out_q = {'l2', 'r1', 'r3'}
def table(i, sg):
    # rho_j vs c_i ;  rho_j<c_i for j<i, >c_i for j>i ; E1>0<=>rho1<c1, E2>0<=>rho2>c2, E3>0<=>rho3<c3
    def rho_less(j):
        if j != i: return j < i
        return (sg > 0) if j in (1, 3) else (sg < 0)
    # E1>0<=>sigma1>c1, E2>0<=>sigma2<c2, E3>0<=>sigma3>c3
    def sig_less(j):
        if j != i: return j < i
        return (sg < 0) if j in (1, 3) else (sg > 0)
    above = {}
    for j in (1, 2, 3):
        above['R%d' % j] = rho_less(j)            # R_j above iff rho_j<c_i
        above['L%d' % j] = not rho_less(j)
        above['r%d' % j] = not sig_less(j)        # R_j^q above iff sigma_j>c_i
        above['l%d' % j] = sig_less(j)
    return above
total = surv = 0
for i in (1, 2, 3):
    for sg in (1, -1):
        ab = table(i, sg)
        cnt = 0
        for mp in range(6):
            trip_p = [cyc_p[(mp + k) % 6] for k in (-1, 0, 1)]
            for mq in range(6):
                trip_q = [cyc_q[(mq + k) % 6] for k in (-1, 0, 1)]
                for flip in (0, 1):
                    q3 = trip_q if not flip else trip_q[::-1]
                    ok = True
                    good = True
                    for sp, sq in zip(trip_p, q3):
                        op, oq = sp in out_p, sq in out_q
                        if op == oq: good = False; break
                        st, en = (sp, sq) if op else (sq, sp)
                        # E_i>0: only from below to above (start above => end above); E_i<0: opposite
                        if sg > 0 and ab[st] and not ab[en]: ok = False
                        if sg < 0 and (not ab[st]) and ab[en]: ok = False
                    if not good: continue
                    total += 1; cnt += 1
                    if ok:
                        surv += 1; print('SURVIVOR', i, sg, trip_p, q3)
        print('sign case E_%d%s0: matchings %d' % (i, '>' if sg > 0 else '<', cnt))
print('total', total, 'survivors', surv)
