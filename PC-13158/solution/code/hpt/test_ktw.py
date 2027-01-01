"""tests of ktw.py (coefficients of x_sigma in the twisted sector).   usage: test_ktw.py > data/tests/ktw.txt   (a few minutes)
 1. second order O,O and V,V against the closed forms (crossb.py)
 2. free massive Dirac fermion: a vertex operator of dimension 1 (h=1/2) is the mass term; in the twisted sector the third order must vanish and the fourth order is zeta(3)/4 (in the limit h->1/2, taken from h=(1+-d)/2, d=.01,.02,.04, polynomial in d^2)
 3. third order: independence of the direction in which the regulator is removed"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import ktw,crossb,time
print('1. second order')
for x in (.14,.18,.3):
    v,p=ktw.coef(x,'OO',(1.,)); ab,mm=crossb.second('s','O',x); print(f"  x_p={x} O,O row {-v['row'].real:.9f} diag {-v['diag'].real:.9f}; closed form {ab+mm:.9f} {-ab+mm:.9f}")
    v,p=ktw.coef(x,'VV',(1.,)); print(f"  x_p={x} V,V {-v['row'].real:.9f}; closed form {crossb.second('s','V',x):.9f}",flush=True)
print('2. free massive fermion, twisted boundary condition'); x=.14; z=1.2020569031595942/4; r={}
for d in (.01,.02):
    a=[]
    for s in (-1,1): c=((1+s*d)/x)**.5; v,p=ktw.coef(x,(c,c,c),(1.,.55)); a.append(v['row'].real)
    print(f"  third order, h=(1+-{d})/2: {a[0]:+.3e} {a[1]:+.3e}, mean {(a[0]+a[1])/2:+.1e} (exact 0)",flush=True)
for d in (.01,.02,.04):
    a=[]
    for s in (-1,1): c=((1+s*d)/x)**.5; v,p=ktw.coef(x,(c,c,c,c),(1.,1.,1.),eta=(.6,.6,.6,-.7)); a.append(v['row'].real)
    r[d]=(a[0]+a[1])/2; print(f"  fourth order, h=(1+-{d})/2: {a[0]:.7f} {a[1]:.7f}, mean {r[d]:.7f}",flush=True)
print(f"  fourth order extrapolated {(64*r[.01]-20*r[.02]+r[.04])/45:.7f}; exact zeta(3)/4 = {z:.7f}")
print('3. regulator directions, x_p=.14')
for ops,D in (('OOV',((1.,.55),(1.,1.),(1.,-.4))),('OOO',((1.,.55),(1.,1.)))):
    for d in D: v,p=ktw.coef(x,ops,d); print(f"  {ops} directions {d}: row {v['row'].real:.10f} diag {v['diag'].real:.10f}, largest coefficient of 1/r^k {max(p['row'].max(),p['diag'].max()):.0e}",flush=True)
