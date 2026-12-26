import sys, random
sys.path.insert(0, '.')
from indep_B import *
random.seed(1)
for trial in range(4):
    x = [mp.mpf(random.uniform(0.2, 2.0)) for _ in range(6)]
    for sign in [(1,1),(1,-1),(-1,1)]:
      for sR in (1,-1):
        def F(y):
            P = phys(y, sign)
            return [P['M'], P['AL']/4, P['AR']/4, P['JL'], sR*P['JR'], mp.log(P['perL2']), mp.log(P['perR2'])]
        P = phys(x, sign)
        base, Jm = jac(F, x)
        R = [Jm[0,i] - P['TL']*Jm[1,i] - P['TR']*Jm[2,i] - P['OmL']*Jm[3,i] - P['OmR']*Jm[4,i] for i in range(6)]
        A = mp.matrix([[Jm[5,i], Jm[6,i]] for i in range(6)])
        b = mp.matrix(R)
        # least squares
        AtA = A.T*A; Atb = A.T*b
        sol = mp.lu_solve(AtA, Atb)
        resid = mp.norm(A*sol - b)
        print(sign, sR, 'alpha/(C0 g/2)=', mp.nstr(sol[0]/(C0*P['g']/2),8), 'beta/(C0 d/2)=', mp.nstr(sol[1]/(C0*P['d']/2),8), 'resid', mp.nstr(resid,3), 'J-sum', mp.nstr(P['J']-P['JL']-sR*P['JR'],3))
