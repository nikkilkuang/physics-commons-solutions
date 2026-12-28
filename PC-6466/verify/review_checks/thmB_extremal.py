# Independent check: extremal Kerr-AdS4 (l=1, G=1) saturates 8 pi |J| = A sqrt((1+lam)(1+lam/3)), lam = -Lambda A/4pi = 3A/4pi
import mpmath as mp
mp.mp.dps = 30
for r in [mp.mpf('0.05'), mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.56')]:
    # extremality: Delta(r)=0 and Delta'(r)=0 with Delta=(r^2+a^2)(1+r^2)-2 m r  =>  solve for a^2, m
    f = lambda a2: 2*r*(1+r**2) + 2*r*(r**2+a2) - (r**2+a2)*(1+r**2)/r
    a2 = mp.findroot(f, r**2)
    a = mp.sqrt(a2); m = (r**2+a2)*(1+r**2)/(2*r); Xi = 1 - a2
    if Xi <= 0: print('r', r, 'a>=1, skip'); continue
    A = 4*mp.pi*(r**2+a2)/Xi; J = a*m/Xi**2; lam = 3*A/(4*mp.pi)
    print('r+ = %s  a = %s  8piJ / [A sqrt((1+lam)(1+lam/3))] = %s' % (mp.nstr(r, 4), mp.nstr(a, 8), mp.nstr(8*mp.pi*J/(A*mp.sqrt((1+lam)*(1+lam/3))), 20)))
