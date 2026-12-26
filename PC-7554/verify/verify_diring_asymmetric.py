"""Common-speed rings with a disappearing horizon, using symmetric soliton coordinates."""

import csv
from fractions import Fraction as F
from multiprocessing import Pool
from pathlib import Path

from flint import arb,ctx
from verify_isorotating_energy import Centered, interval, quadrature_cells
from verify_isorotating_shapes import solve_centered, constant


def stationary(s,f):
    x,y=f*s,(1-f)*s
    t=1+s; z=x*y
    v=s+z
    kappa=2*t+z
    A=kappa*(v*v+2*z+s)
    B=t*kappa*(v*v+2*z+2*x)
    C=(1+y)*t*t*(x*x*(1+y)+3*v+2)
    d=2*C/(B+(B*B+4*A*C).sqrt())
    h,b,c=d+t,d+1+y,d+y
    diff=b/(1+h*y*kappa/(t*t))
    U=h*t/diff
    inner=c/(diff+1+x)
    outer=(h+y+U)/(diff+1+x)
    return x,y,d,outer,inner


def column(geometry, v, X, Y):
    l,k,d,a,beta=geometry
    va,vl,vb,vk=v
    t=1+l+k
    c=d+k; b=c+1; h=d+t
    theta=l*a+k*beta
    S=1+l+theta
    U=(1+l)*a+k*beta
    B=h+k+U
    Q=k*beta
    T=c*c+c*S+Q
    C=c*k+(c+k)*a-Q+B*S
    dl,dk=l*vl,k*vk
    dtheta=l*a*(vl+va)+Q*(vk+vb)
    dS=X+dl+dtheta
    dU=a*(X+dl)+(1+l)*a*va+Q*(vk+vb)
    dc=Y+dk; db=dc+X; dh=db+dl; dB=dh+dk+dU
    dQ=Q*(X+vk+vb)
    dT=(2*c+S)*dc+c*dS+dQ
    dC=dc*k+c*dk+(dc+dk)*a+(c+k)*a*(X+va)-dQ+dB*S+B*dS
    slope=(dC/C-dU/U)/2
    drift=(dc*a+c*a*va-dB*beta-B*beta*vb)/(2*C)
    jl=vl+va+slope-(1+a)*k*drift/a
    jr=vk+vb+slope+(S/beta-k)*drift
    dt=dl+dk+X
    sl=2*vl+slope+(dU/U+dt/t)/2-(X+dl)/(1+l)-dh/h
    sr=(2*vk+((dk+dS+beta*(X+vb))/(k+S+beta)
              +dt/t+dT/T+db/b)/2-(X+dk)/(1+k)-dh/h-dc/c)
    zl=-(dC/C-(X+a*va/(1+a))+3*X+dt/t+db/b+2*k*drift
         -2*(X+dl)/(1+l)-2*(X+dk)/(1+k)-2*dh/h)/2
    zr=-(dT/T+db/b+Y/d-2*dh/h-2*dc/c)/2
    return jl,jr,sl,sr,zl,zr


def trace_means(geometry,panels):
    l,k,d,*_=geometry
    h=d+1+l+k;b=d+1+k;c=d+k
    scale=(h*b*c*d).sqrt()/h
    L=[constant(0) for _ in range(4)]
    R=[constant(0) for _ in range(4)]
    for sn,cs in quadrature_cells(panels):
        dl=1/((1+l*cs)*(1+k+l*cs)).sqrt()
        dr=1/((1+k*sn)*(1+l+k*sn)).sqrt()
        av=(l*sn)/(b+l*cs)
        bv=(1+l+k*sn)/(d+k*cs)
        for i,v in enumerate((dl,dl*cs,dl*av,dl*av*cs)):
            L[i]+=v
        for i,v in enumerate((dr,dr*sn,dr*cs,dr*bv*cs)):
            R[i]+=v
    ml=L[1]/L[0]; mr=R[1]/R[0]
    return [[ml,scale*(ml*L[2]-L[3])/panels],
            [mr,scale*(R[3]-L[2]/L[0]*R[2])/panels]]


def physical_energy(s,f,panels=24):
    ss=Centered(s,s.mid(),s.rad(),arb(0))
    ff=Centered(f,f.mid(),arb(0),f.rad())
    geom=stationary(ss,ff)
    means=trace_means(geom,panels)
    cols=[column(geom,[int(i==j) for i in range(4)],0,0) for j in range(4)]
    cols.append(column(geom,[0,0,0,0],1,-ff))
    rows=[list(row) for row in zip(*cols)]
    for i in range(2):
        for j in range(5):
            rows[2+i][j]+=means[i][0]*rows[4][j]+means[i][1]*rows[5][j]
    v=[row[0] for row in solve_centered([row[:4] for row in rows[:4]],
                                        [[-row[4]] for row in rows[:4]])]
    zl,zr=(sum((r[j]*v[j] for j in range(4)),r[4]) for r in rows[4:])
    ml,mr=(r[0]*zl+r[1]*zr for r in means)
    return zl-ff*zr+geom[0]*ml*v[1]+geom[1]*mr*v[3]


def examine(s,f,mode):
    result=physical_energy(s,f,40)
    if mode=='left':
        return result.df
    if mode=='right':
        return -result.df
    return result.v


def cover(bounds):
    ctx.prec=100
    a,b,c,d,mode=bounds
    stack=[(a,b,c,d,0)]
    count=deepest=0
    upper=None
    while stack:
        l,h,p,q,depth=stack.pop()
        try:
            val=examine(interval(l,h),interval(p,q),mode)
        except (ValueError,ArithmeticError,ZeroDivisionError):
            val=arb('nan')
        if val.is_finite() and val<0:
            count+=1
            deepest=max(deepest,depth)
            upper=val.upper() if upper is None else max(upper,val.upper())
            continue
        if depth>38:
            raise ArithmeticError((l,h,p,q,mode,val))
        if h-l>(1+l)*(q-p)*2:
            m=(l+h)/2
            stack.extend((lo,hi,p,q,depth+1) for lo,hi in ((l,m),(m,h)))
        else:
            m=(p+q)/2
            stack.extend((l,h,lo,hi,depth+1) for lo,hi in ((p,m),(m,q)))
    row=[mode,*[str(x) for x in bounds[:4]],count,deepest,upper.str(12)]
    print(row,flush=True)
    return row


def main():
    sgrid=[F(9,16),F(1),F(2),F(3),F(4)]
    fgrid=[(F(0),F(1,64),'left'),(F(1,64),F(1,10),'value'),
           (F(9,10),F(63,64),'value'),(F(63,64),F(1),'right')]
    jobs=[(a,b,c,d,mode) for a,b in zip(sgrid,sgrid[1:]) for c,d,mode in fgrid]
    with Pool(4) as pool:
        rows=pool.map(cover,jobs,chunksize=1)
    with Path(__file__).with_name('isorotating_diring_asymmetric.csv').open('w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(('test','total_horizon_to_gap_lo','total_horizon_to_gap_hi','outer_fraction_lo',
                         'outer_fraction_hi','certified_boxes','maximum_depth','strict_upper'))
        writer.writerows(rows)
    print('All finite extreme-fraction cells certified:',sum(row[5] for row in rows))


if __name__=='__main__':
    main()
