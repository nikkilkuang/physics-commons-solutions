"""Two-soliton temporal covector: exact identities and direct inverse-metric checks."""

import csv
from pathlib import Path

import mpmath as mp
import sympy as sp


def algebra():
    r,m,n,x,y,eps=sp.symbols('r m n x y eps',nonzero=True)
    h,k=-r**2/m,-r**2/n
    alpha=(r*r+h*h)*(r*r+k*k)
    beta=(r*r+h*k)**2
    T=r*(n-m)/(r*r+m*n)
    assert sp.factor((alpha-beta)/beta-T**2)==0
    ratio=((1+eps*x*x)*(1+eps*y*y)*beta-(1+eps*x*y)**2*alpha)/(beta-alpha)
    for sign in (-1,1):
        assert sp.factor(ratio.subs(eps,sign)-(1+sign*x*y)**2+sign*(x-y)**2/T**2)==0
    z=sp.symbols('z',nonzero=True)
    theta=(1-z)/(1+T*T*z)
    assert sp.factor(z+theta+T*T*z*theta-1)==0

    mu=sp.symbols('m1:8',nonzero=True)
    def a(i,j):
        m,n=mu[i-1],mu[j-1]
        return (m-n)*(r*r+m*n)/(2*m*n)
    signed_product=lambda i,j:mu[i-1]*(mu[j-1]-mu[i-1])/(r*r+mu[i-1]*mu[j-1])
    prod=lambda items:sp.prod(items)
    for i,other,up,dn in ((1,4,(3,6,7),(2,5)),(4,1,(3,6,7),(2,5))):
        # The orientation signs in a(3,4) and a(2,4) cancel for i=4.
        g=mu[i-1]
        bz2=2*prod(a(j,i) for j in up)/prod(a(j,i) for j in dn)
        X2=(bz2*r**4*g**2*prod((mu[j-1]-g)**2 for j in dn)
            *prod(mu[j-1] for j in up)
            /(prod(mu[j-1] for j in dn)*prod((r*r+g*mu[j-1])**2 for j in up)))
        y2=g*g*X2/r**2
        factored=prod(signed_product(i,j) for j in (2,3,5,6,7))/signed_product(i,other)**2
        assert sp.factor(y2/T.subs({m:mu[0],n:mu[3]})**2-factored)==0
    print('Kernel determinant lemma, soliton angles and both product cancellations verified.')


def pole(rod,rho,z):
    delta=rod-z
    root=mp.sqrt(rho**2+delta**2)
    return root+delta if delta>=0 else rho**2/(root-delta)


def check(s,rho,z,sigma,multiplier=1):
    a=[-sum(s[j:]) for j in range(6)]+[mp.mpf(0)]
    mu=[pole(ai,rho,z) for ai in a]
    anti=[-rho**2/q for q in mu]
    def d(i,j):
        return a[i-1]-a[j-1]
    bz=[multiplier*mp.sqrt(2*d(3,1)*d(6,1)*d(7,1)/(d(2,1)*d(5,1))),
        sigma*mp.sqrt(2*d(4,3)*d(6,4)*d(7,4)/(d(4,2)*d(5,4)))]
    G=mp.diag([1/(mu[2]*mu[5]),-mu[0]*mu[2]*mu[3]*mu[5]/(rho**2*mu[1]*mu[4]*mu[6]),
               -mu[1]*mu[4]*mu[6]/rho**4])
    vectors=mp.matrix(2,3)
    h=[anti[0],anti[3]]
    for i in range(2):
        vectors[i,0]=(mu[2]-h[i])*(mu[5]-h[i])
        vectors[i,2]=-bz[i]*(anti[1]-h[i])*(anti[4]-h[i])/(mu[6]-h[i])
    raw=vectors*G*vectors.T
    gamma=mp.matrix([[raw[i,j]/(rho**2+h[i]*h[j]) for j in range(2)] for i in range(2)])
    update=mp.diag([1/v for v in h])*vectors*G
    gram=-rho**4/(mu[0]*mu[3])*(G-update.T*(gamma**-1)*update)
    assert abs(mp.det(gram)/(-rho**2)-1)<mp.mpf('1e-54')
    direct=(gram**-1)[0,0]

    T=rho*(mu[3]-mu[0])/(rho*rho+mu[0]*mu[3])
    def pp(i,j):
        return mu[i]*(mu[j]-mu[i])/(rho*rho+mu[i]*mu[j])
    v=[mp.sqrt(mp.fprod(abs(pp(i,j)) for j in (1,2,4,5,6)))/abs(pp(i,3-i)) for i in (0,3)]
    v[0]*=multiplier
    eta=[T*v[0],-sigma*T*v[1]]
    x=[-rho*e/u for e,u in zip(eta,(mu[0],mu[3]))]
    num=(1+eta[0]*eta[1])**2-((eta[0]-eta[1])/T)**2
    den=(1-x[0]*x[1])**2+((x[0]-x[1])/T)**2
    value=-mu[2]*mu[5]*num/(mu[0]*mu[3]*den)
    discrepancy=abs(value/direct-1)
    assert discrepancy<mp.mpf('1e-53')
    if multiplier==1:
        assert direct<0 and v[0]+v[1]+T*T*v[0]*v[1]<1
    return direct,1-v[0]-v[1]-T*T*v[0]*v[1],discrepancy


def main():
    algebra()
    mp.mp.dps=115
    s=list(map(mp.mpf,('0.08','0.06','0.20','0.04','0.05','1')))
    positions=[-sum(s[k:]) for k in range(6)]+[mp.mpf(0)]
    radial=[('bulk','0.12','-0.97'),('far','20','9')]
    for index in (0,1,2,3,4,5,6):
        radial.append((f'rod {index+1}','1e-7', str((positions[index-1]+positions[index])/2
                         if index else positions[0]-1)))
    for i in (0,3,6):
        radial.append((f'endpoint {i+1}','1e-7',str(positions[i])))
    rows=[]
    for sign in (1,-1):
        for region,r,z in radial:
            v=check(s,mp.mpf(r),mp.mpf(z),sign)
            rows.append([sign,region,r,z,1,*[mp.nstr(a,17) for a in v[:2]]])
    for amp in (2,4,8,16,32,64):
        v=check(s,mp.mpf('.018'),positions[0],1,amp)
        if v[0]>0:
            rows.append([1,'unregularized control','.018',mp.nstr(positions[0]),amp,
                         mp.nstr(v[0],17),mp.nstr(v[1],17)])
            break
    else:
        raise AssertionError('failed to find reversed off-regularity control')
    with Path(__file__).with_name('diring_causal_metric.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('relative_spin_sign','region','rho','z','outer_BZ_multiplier','inverse_time_metric',
                    'strict_algebraic_margin'))
        w.writerows(rows)
    print(len(rows)-1,'original BZ inversions. Reversed control:',rows[-1],flush=True)


if __name__=='__main__':
    main()
