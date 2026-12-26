"""Directed fixed-charge energy tests on the two-dimensional common-speed di-ring family."""

import csv
from fractions import Fraction
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

from flint import arb, arb_mat, ctx


ROOT = Path(__file__).parent


def point(x):
    return arb(x.numerator) / x.denominator


def interval(a, b):
    return point(a).union(point(b))


def shape(u, f):
    """The variable u is sqrt((l+k)/g). All returned ratios are regular at u=0."""
    s = u*u
    x, y = f*s, (1-f)*s
    t = 1+s
    z = x*y
    vbar = 1+f*y
    kappa = 2*t+z
    # Quadratic for rho=d*u/g. Here abar=A/s, bbar=B/u.
    abar = kappa*(s*vbar*vbar+2*f*y+1)
    bbar = u*t*kappa*(s*vbar*vbar+2*f*y+2*f)
    C = (1+y)*t*t*(x*x*(1+y)+3*s*vbar+2)
    rho = 2*C/(bbar+(bbar*bbar+4*abar*C).sqrt())
    w = u/rho
    h, b, c = rho+u*t, rho+u*(1+y), rho+u*y
    diff = b/(1+h*(1-f)*u*kappa/(t*t))
    third = h+diff
    normalized_mass = third*(c+u*(1-f))/(b*rho)
    delta = -1-s*(1+f)+s*normalized_mass
    half_product = h*t/diff
    up = 2*half_product/((delta*delta+4*x*half_product).sqrt()-delta)
    vq = c/((diff+u*(1+x))*(1+x*(1+up)))
    L, K = f*rho*rho, (1-f)*rho*rho
    return w, L, K, up, vq, rho*rho


def equilibrium_column(sh, f, velocities, X):
    """Differentiate at equal strengths and retain the relative-strength derivative."""
    w, L, K, ap, aq, rho2 = sh
    t = 1-f
    vp, vl, vq, vk = velocities
    w2, w3 = w*w, w*w*w
    P, Q = ap*L, aq*K
    pg,lg,qg,kg = [w2*a for a in (P,L,Q,K)]
    # Derivatives divided by the fraction of the ring under consideration.
    dp = rho2*ap*(w2*t*vp-w*X)
    dl = rho2*(w2*t*vl-w*X)
    dq = rho2*aq*(w2*f*vq-w*X)
    dk = rho2*(w2*f*vk-w*X)
    z43,z51,z52,z63 = 1-qg,1+pg+lg,1+lg,1+kg
    z41=z51-qg
    z42=z43+lg
    dz43=-t*dq
    dz51=f*(dp+dl)
    dz52=f*dl
    dz63=t*dk
    h=1+w+w3*rho2
    hp=h+w3*P
    b=h-w3*L
    c=1+w3*K
    a74=c+w3*Q
    h1=X+w3*f*rho2*(vl+vk)
    hp1=h1+w3*P*vp
    c2=-X+w3*K*vk
    a742=c2+w3*Q*vq
    lg_f=w2*rho2
    qg_t=lg_f*aq
    # Each ratio is written as a numerator containing a small ring thickness
    # divided by a positive long distance. Its differentiated prefactor is exact.
    def dlog_ratio(small, normalized, rate, base, dbase):
        return (rate-normalized*dbase/base)/(base+small)

    left_strength=(-(vp-vl)/(1+ap)+hp1/hp
                   +dlog_ratio(kg,lg_f,dk,z51,dz51))/2
    right_strength=(-(vq-vk)/(1+aq)+a742/a74
                    -dlog_ratio(lg,lg_f,dl,z43,dz43))/2
    relative=f*right_strength-t*left_strength
    n=ap-(1+ap)*qg
    coeff=-qg_t/z41*(1+(1+ap)*z42/n+(1+ap)*lg)
    jl=vl+left_strength+(ap*(vp-vl)*(1-qg)-(1+ap)*dq)/n+coeff*relative
    jr=vq+right_strength+(dl+dp)/z51-lg_f*qg*(1+ap)/z41*relative
    sl=(2*vl+left_strength+(vp-vl)/2-h1/h-qg_t/z41*relative
        +(dlog_ratio(-qg,-qg_t,-dq,z52,dz52)
          +dlog_ratio(kg,lg_f,dk,z52,dz52))/2)
    nl=w3*rho2
    sr=(2*vk-c2/c
        +((vq-vk)*aq/(1+aq)+a742/a74
          +dlog_ratio(pg+lg,(1+ap)*lg_f,dp+dl,z63,dz63)
          +dlog_ratio(lg,lg_f,dl,z63,dz63)
          +dlog_ratio(w3*P,nl*ap,nl*ap*t*vp,h,t*h1)
          +dlog_ratio(-w3*L,-nl,-nl*t*vl,h,t*h1))/2)
    common=rho2*(ap*(vp-h1/h)/hp-(vl-h1/h)/b)
    small_right=rho2*(aq*(vq-c2/c)/a74-(vk+X)/c)
    # At equal strength the left period is the product of three factors
    # 1+xi_l*xi_k*G, plus the contribution of a relative-strength variation.
    factors=((aq/(z43*z52), f*(vq-vk)-dz43/z43-dz52/z52),
             (-1/(z52*z63), -dz52/z52-dz63/z63),
             (-(1+ap)/(z51*z63), t*ap*(vp-vl)/(1+ap)-dz51/z51-dz63/z63))
    interaction=sum(rho2*rho2*G*(-2*X+w*(t*vl+f*vk+lograte))/(1+lg*kg*G)
                    for G,lograte in factors)
    interaction+=2*w*rho2*rho2*(1+ap)*aq/z41*relative
    return jl,jr,sl,sr,-(common+interaction)/2,-(common+small_right)/2


@lru_cache(maxsize=None)
def quadrature_cells(panels):
    def endpoint(i):
        if i==0:
            return arb(0)
        if i==panels:
            return arb(1)
        return (arb.pi()*i/(2*panels)).sin()**2
    values = [endpoint(i) for i in range(panels+1)]
    return [(values[i].union(values[i+1]), values[panels-i].union(values[panels-1-i]))
            for i in range(panels)]


def mean_intervals(u, f, sh, panels=16):
    s = u*u
    x, y = f*s, (1-f)*s
    rho = sh[5].sqrt()
    h, b, c = rho+u*(1+s), rho+u*(1+y), rho+u*y
    scale = (h*b*c*rho).sqrt()/h
    left = [arb(0) for _ in range(4)]
    right = [arb(0) for _ in range(4)]
    for sn, cs in quadrature_cells(panels):
        al = 1/( (1+x*cs)*(1+y+x*cs) ).sqrt()
        ar = 1/( (1+y*sn)*(1+x+y*sn) ).sqrt()
        small = x*sn/(b+u*x*cs)
        large = (1+x+y*sn)/(rho+u*y*cs)
        for i, v in enumerate((al,cs*al,small*al,cs*small*al)):
            left[i] += v
        for i, v in enumerate((ar,sn*ar,cs*ar,cs*large*ar)):
            right[i] += v
    a, b1 = left[1]/left[0], right[1]/right[0]
    ar = scale*(a*left[2]-left[3])/panels
    br = scale*(right[3]-left[2]/left[0]*right[2])/panels
    half = arb(0).union(arb(1)/2)
    unit = arb(0).union(arb(1))
    # The first two weighted means of the decreasing-density variable do not exceed 1/2.
    return [[a.intersection(half), ar.intersection(unit)],
            [b1.intersection(half), br.intersection(unit)]]


class Centered:
    """Enclose a smooth function and its two normalized coordinate derivatives."""

    __slots__ = ('v','c','du','df')

    def __init__(self, v, c, du, df):
        self.v, self.c, self.du, self.df = v, c, du, df

    @classmethod
    def result(cls, v, c, du, df):
        if v.is_finite() and du.is_finite() and df.is_finite():
            radius=(abs(du)+abs(df)).upper()
            v=v.intersection(c+arb(0,radius))
        return cls(v,c,du,df)

    def __add__(self, y):
        if isinstance(y,Centered):
            return self.result(self.v+y.v,self.c+y.c,self.du+y.du,self.df+y.df)
        return Centered(self.v+y,self.c+y,self.du,self.df)

    __radd__=__add__

    def __neg__(self):
        return Centered(-self.v,-self.c,-self.du,-self.df)

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return -self+y

    def __mul__(self,y):
        if isinstance(y,Centered):
            return self.result(self.v*y.v,self.c*y.c,self.du*y.v+self.v*y.du,
                               self.df*y.v+self.v*y.df)
        return Centered(self.v*y,self.c*y,self.du*y,self.df*y)

    __rmul__=__mul__

    def inverse(self):
        val=1/self.v
        mult=-val*val
        return self.result(val,1/self.c,mult*self.du,mult*self.df)

    def __truediv__(self,y):
        if isinstance(y,Centered):
            return self*y.inverse()
        return Centered(self.v/y,self.c/y,self.du/y,self.df/y)

    def __rtruediv__(self,y):
        return self.inverse()*y

    def sqrt(self):
        val=self.v.sqrt()
        return self.result(val,self.c.sqrt(),self.du/(2*val),self.df/(2*val))

    def __pow__(self,n):
        if n==0:
            return Centered(arb(1),arb(1),arb(0),arb(0))
        if n==1:
            return self
        if n<0:
            return (self**(-n)).inverse()
        squared=self*self
        return (squared**(n//2))*self if n%2 else squared**(n//2)


def centered_energy(u, f, panels):
    uf=Centered(u,u.mid(),u.rad(),arb(0))
    ff=Centered(f,f.mid(),arb(0),f.rad())
    geometry=shape(uf,ff)
    sh=[a.v for a in geometry]
    w,L,K,_,_,rho2=sh
    w3=w**3
    means=mean_intervals(u,f,sh,panels)
    cols=[equilibrium_column(geometry,ff,[int(k==j) for k in range(4)],0) for j in range(4)]
    cols.append(equilibrium_column(geometry,ff,[0,0,0,0],1))
    middle=[list(row) for row in zip(*[[a.c for a in col] for col in cols])]
    # Any point seed works. Only the subsequent enclosures prove the sign.
    for i, factor in enumerate((f.mid(),1-f.mid())):
        for j in range(5):
            middle[2+i][j]+=geometry[0].c**3*factor*(middle[4][j]*means[i][0].mid()+middle[5][j]*means[i][1].mid())
    pre=arb_mat([r[:4] for r in middle[:4]]).solve(arb_mat([[-middle[i][4]] for i in range(4)]))
    leading=[pre[i,0].mid() for i in range(4)]
    cols[-1]=equilibrium_column(geometry,ff,leading,1)
    a=[list(row) for row in zip(*cols)]
    for i,factor in enumerate((ff,1-ff)):
        for j in range(5):
            a[2+i][j]+=geometry[0]**3*factor*(a[4][j]*means[i][0]+a[5][j]*means[i][1])
    def matrices(name):
        return (arb_mat([[getattr(a[i][j],name) for j in range(4)] for i in range(4)]),
                arb_mat([[-getattr(a[i][4],name)] for i in range(4)]))
    A,rhs=matrices('v')
    Ac,bc=matrices('c')
    precond=arb_mat([[Ac[i,j].mid() for j in range(4)] for i in range(4)]).inv()
    Av=precond*A
    def solve(b):
        return Av.solve(precond*b)
    vc=(precond*Ac).solve(precond*bc)
    vv=solve(rhs)
    Au,bu=matrices('du')
    Af,bf=matrices('df')
    vu=solve(bu-Au*vv)
    vf=solve(bf-Af*vv)
    variation=[Centered.result(vv[i,0],vc[i,0],vu[i,0],vf[i,0]) for i in range(4)]
    zL,zR=(sum((a[i][j]*variation[j] for j in range(4)),a[i][4]) for i in (4,5))
    ml,mr=(zL*t[0]+zR*t[1] for t in means)
    answer=zL-ff*zR+geometry[0]**3*ff*(1-ff)*geometry[5]*(
        (variation[1]+leading[1])*ml+(variation[3]+leading[3])*mr)
    return answer.v



def cover(bounds):
    ctx.prec=104
    ul,uh,fl,fh=bounds
    stack=[(ul,uh,fl,fh,0)]
    leaves=deepest=0
    upper=None
    while stack:
        a,b,c,d,depth=stack.pop()
        u,f=interval(a,b),interval(c,d)
        try:
            value=centered_energy(u,f,24)
        except (ValueError,ZeroDivisionError,ArithmeticError):
            value=arb('nan')
        if value.is_finite() and value<0:
            leaves+=1
            deepest=max(deepest,depth)
            v=value.upper()
            upper=v if upper is None else max(upper,v)
        elif depth>=39:
            raise ArithmeticError((a,b,c,d,value))
        elif b-a>(d-c)/2:
            mid=(a+b)/2
            stack.extend((l,h,c,d,depth+1) for l,h in ((a,mid),(mid,b)))
        else:
            mid=(c+d)/2
            stack.extend((a,b,l,h,depth+1) for l,h in ((c,mid),(mid,d)))
    row = [str(v) for v in bounds]+[leaves,deepest,upper.str(12)]
    print(row,flush=True)
    return row


def main():
    pieces=[(Fraction(i,8),Fraction(i+1,8),Fraction(j,4),Fraction(j+1,4))
            for i in range(6) for j in range(4)]
    with Pool(4) as pool:
        rows=pool.map(cover,pieces,chunksize=1)
    with (ROOT/'isorotating_diring_energy.csv').open('w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(('u_lo','u_hi','fraction_lo','fraction_hi','interval_boxes','maximum_depth',
                         'scaled_mechanical_hessian_upper'))
        writer.writerows(rows)
    print('All shape rectangles passed:',sum(row[4] for row in rows))


if __name__=='__main__':
    main()
