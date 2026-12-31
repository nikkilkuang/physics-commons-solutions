"""Section 5 of solution.md: every numerical inequality, with Arb balls.   usage: python3 check_tail.py

Part 1: the inequalities 1 to 8 of the table in Section 5.1, for all a >= 3: the value at a = 3 and the sign of the derivative that makes a = 3 the worst case.
Part 2: the chain (5.15) and the lower bound after (5.16), with the rounded decimals printed in the text and eps = 0.0498 > e^{-3}.  Every bound of the chain
increases with eps (it is built from eps by sums, products with positive factors and 1/(1 - .)), so one evaluation covers all a >= 3.
Part 3: the same chain without using this monotonicity and without rounding: all eps in [0, e^{-3}], divided into 2000 intervals.
Every line is a test; the program stops at the first failure."""
import sys
from flint import arb, ctx
ctx.prec = 100
D = arb                                                      # D('0.06') is a ball around the decimal number
def test(name, value, op, bound, show=True):
    ok = value < bound if op == '<' else value > bound
    if show or not ok: print('%-66s %14s %s %-10s %s' % (name, value.str(8, radius=False), op, bound.str(8, radius=False), 'ok' if ok else 'FAILED'))
    if not ok: sys.exit('NOT VERIFIED: '+name)

kappa, lam, d1, eta1, eta2, q = D('0.06'), D('0.616'), D('0.07'), D('0.0054'), D('0.0081'), D('0.0498')
c, c1 = kappa.exp(), d1.exp(); ea, eps = arb(3).exp(), arb(-3).exp(); zero = arb(0)
print('Part 1: constants, table in Section 5.1')
test('e^{-3}', eps, '<', q); test('c = e^{0.06}', c, '<', D('1.0619')); test('c_1 = e^{0.07}', c1, '<', D('1.0726'))
test('1: (1-e^{-c})/c', (1-(-c).exp())/c, '>', lam)
test('2: 2a-lambda(e^a-e^{-a}) at a = 3', 6-lam*(ea-eps), '<', zero); test('   its derivative 2-lambda(e^a+e^{-a}) <= 2-lambda e^3', 2-lam*ea, '<', zero)
test('3: a e^{2a-lambda(e^a-e^{-a})} at a = 3', 3*(6-lam*(ea-eps)).exp(), '<', eta1); test('   derivative of the logarithm <= 1/3+2-lambda e^3', arb(1)/3+2-lam*ea, '<', zero)
test('4: a e^{-3.3a} at a = 3 (decreases for a > 1/3.3)', 3*D('-9.9').exp(), '<', eta1)
test('5: (1-e^{-c(e^a-e^{-a})})/c at a = 3 (increases)', (1-(-c*(ea-eps)).exp())/c, '>', D('0.941'))
test('6: 0.941 e^a/a at a = 3 (increases for a > 1)', D('0.941')*ea/3, '>', D('6.3'))
test('7: delta_1-eta_1-c_1 eps at a = 3 (increases)', d1-eta1-c1*eps, '>', zero)
test('8: eta_1+c_1 eps^2 at a = 3 (decreases)', eta1+c1*eps**2, '<', eta2); test('(5.3): c_1 eps', D('1.0726')*q, '<', D('0.054')); test('0.054', D('0.054'), '<', kappa)

print('Part 2: the chain (5.15) with the rounded constants of the text')
C, C1, J0, J1, J2 = D('1.0619'), D('1.0726'), D('1.6234'), D('2.7164'), D('8.8231')
test('J_0 = 1/lambda', 1/lam, '<', J0); test('J_1', 1/lam**2+q/lam, '<', J1); test('J_2', 2/lam**3+2*q/lam**2+q**2/lam, '<', J2)
m = D('0.3868'); test('eps sup F <= e^{-1+eps}', (-1+q).exp(), '<', m)
den = 1-eta2-C1*q; b0, b1 = D('3.34'), D('2.15')
test('eps B: coefficient of theta', (C*J1+C*q/2*J2+eta2*m+C1*q**2)/den, '<', b0); test('eps B: coefficient of N_1', (C*q+C*J0+C*q/2*J2)/den, '<', b1)
r = D('2.0559'); test('1+1/(1-c eps)', 1+1/(1-C*q), '<', r)
n30, n31 = D('6.92'), D('4.43'); test('eps N_3: coefficient of theta', q+r*b0, '<', n30); test('eps N_3: coefficient of N_1', r*b1, '<', n31)
n20, n21 = D('0.45'), D('0.2501'); test('N_2: coefficient of theta', q*(C+C1*n30)/(1-C1*q), '<', n20); test('N_2: coefficient of N_1', q*C1*n31/(1-C1*q), '<', n21)
N1, N2 = D('0.079'), D('0.48'); test('N_1 for theta = 1', (C*q+n20*C1*q)/(1-n21*C1*q), '<', N1); test('N_2 for theta = 1', n20+n21*N1, '<', N2)
g = C*(1+q); test('gamma', g, '<', D('1.1148')); test('1/gamma^2+eps/gamma', 1/g**2+q/g, '>', D('0.8493'))
w = ea-eps; test('gamma V >= c(e^3-e^{-3})', c*w, '>', arb(21)); test('e^{-w}(w+2) at w = 21', arb(-21).exp()*23, '<', D('0.0001'))
test('first integral: 0.8493-0.0001', D('0.8493')-D('0.0001'), '>', D('0.849'))
test('the bracket', C*(q+N1)*J0+C*(1+N1)*q/2*J2, '<', D('0.476')); test('the other terms of (5.16)', eta2*(m+b0+b1*N1)+q*(C*N1+C1*q*N2), '<', D('0.038'))
test('0.849-0.476-0.038', D('0.849')-D('0.476')-D('0.038'), '>', D('0.33')); test('0.33 e^3', D('0.33')*ea, '>', D('6.6'))

print('Part 3: the unrounded chain for all eps in [0, e^{-3}]')
def chain(e):
    J0, J1, J2 = 1/lam, 1/lam**2+e/lam, 2/lam**3+2*e/lam**2+e**2/lam; fm = (-1+e).exp(); den = 1-eta2-c1*e
    b0 = (c*J1+c*e/2*J2+eta2*fm+c1*e**2)/den; b1 = (c*e+c*J0+c*e/2*J2)/den; r = 1+1/(1-c*e); n30, n31 = e+r*b0, r*b1
    n20, n21 = e*(c+c1*n30)/(1-c1*e), e*c1*n31/(1-c1*e); N1 = (c*e+c1*e*n20)/(1-c1*e*n21); N2 = n20+n21*N1; g = c*(1+e)
    low = 1/g**2+e/g-D('0.0001')-(c*(e+N1)*J0+c*(1+N1)*e/2*J2)-(eta2*(fm+b0+b1*N1)+e*(c*N1+c1*e*N2))       # 0.0001: see the last lines of Part 2
    return dict(b0=b0, b1=b1, n30=n30, n31=n31, n20=n20, n21=n21, N1=N1, N2=N2), low
limit = dict(b0='3.34', b1='2.15', n30='6.92', n31='4.43', n20='0.45', n21='0.2501', N1='0.079', N2='0.48'); cuts = 2000; worst, lowest = {}, 9.0
for i in range(cuts):
    v, low = chain((eps*i/cuts).union(eps*(i+1)/cuts))
    for k in limit: test('coefficient '+k, v[k], '<', D(limit[k]), False); worst[k] = max(worst.get(k, 0), float(v[k].upper()))
    test('lower bound for eps Pi_1 (1-F(-2a))', low, '>', D('0.33'), False); lowest = min(lowest, float(low.lower()))
print('largest values:', {k: round(v, 4) for k, v in worst.items()}, '; smallest lower bound for eps Pi_1: %.4f > 0.33' % lowest)
print('ALL INEQUALITIES OF SECTION 5 VERIFIED')
