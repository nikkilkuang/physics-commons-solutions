# Model of Prop. 6 (3)-(5): x_{j+1} = C (x_j - eps)^lam, count the zeros eps_n > eps of x_n(eps)-eps.
# mpmath numbers have an unlimited exponent range, so ln(1/eps) can be huge.
# nu(eps) is computed as (number of steps until x_j <= eps) up to a bounded shift; compare nu'/nu with ln lam/ln lam'.
from mpmath import mp, mpf, log, exp
mp.dps = 40
def steps(lam, C, x0, eps):
    x = x0; n = 0
    while x > eps:
        x = C*(x-eps)**lam
        n += 1
        if n > 10**6: return None
    return n
cases = [
  ("l=(3,1,4)", mpf(16)/3, mpf(9)/4),
  ("l=(4,1,3)", mpf(9)/4, mpf(16)/3),
  ("l=(3/2,1,17/10)", mpf('2.89')/mpf('1.5'), mpf('2.25')/mpf('1.7')),
]
for name, lam, lamp in cases:
    phi = log(lam)/log(lamp)
    print(name, "phi =", mp.nstr(phi, 8))
    for k in (3, 10, 30, 100, 300, 1000):
        eps = exp(-mpf(10)**k)
        n  = steps(lam,  mpf('1.7'), mpf('0.01'), eps)
        np = steps(lamp, mpf('0.6'), mpf('0.02'), eps)
        LL = log(-log(eps))
        print("  ln(1/eps)=1e%d: nu=%d nu'=%d ratio=%.5f   lnln/lnlam - nu = %.3f   lnln/lnlam' - nu' = %.3f"
              % (k, n, np, np/float(n), float(LL/log(lam)-n), float(LL/log(lamp)-np)))
