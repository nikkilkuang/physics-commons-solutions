"""Uniform instability through the fat end for unequal common-speed concentric rings."""

import csv
from fractions import Fraction as F
from multiprocessing import Pool
from pathlib import Path

from flint import arb, arb_mat, ctx

from verify_isorotating_energy import Centered, interval, mean_intervals
from verify_thermal_diring import distance_rows


def constant(value):
    return Centered(arb(value),arb(value),arb(0),arb(0))


def geometry(e,f):
    k=1-f
    product=f*k
    v=product+e
    t=1+e
    kappa=product+2*e*t
    A=kappa*(v*v+2*product*e**2+e**3)
    B=t*kappa*(v*v+2*product*e**2+2*f*e**3)
    C=(e+k)*t*t*(f*f*(e+k)+3*v*e+2*e**3)
    R=2*C/(B+(B*B+4*e**2*A*C).sqrt())
    d=e**2*R
    h,b,c=d+1+e,d+e+k,d+k
    D=b*t*t/(e**2*t*t+h*k*kappa)
    third=h+e**2*D
    mass=third*(f*c+b*k)/(b*R)
    delta=mass+e**2*(b+d-2*h)
    P=(delta+(delta*delta+4*e**2*h*f*t/D).sqrt())/2
    Q=c*k/((third-c)*(P+e**2*(h-c)))
    return (P,f,1-e**2*Q,Q,k,R)


def charge_rows(e,f):
    units=geometry(e,f)
    P,_,U,Q,k,R=units
    ds,gs=distance_rows(e,(-2,0,1,3,0,2),units)
    z=e**5*Q/ds[5,1][1]
    y=e**2*Q*ds[3,1][1]/ds[4,1][1]
    mu=P+e**5*Q
    jt=e**7*ds[4,2][1]*Q/(ds[4,1][1]*mu)
    jr=e**2*ds[5,1][1]*Q/mu
    cols=[]
    for n in range(6):
        def g(i,j):
            return gs[i,j][n]
        a=(g(3,1)+g(5,1)+g(6,1)+g(7,1)-g(2,1))/2
        b=(g(4,3)+g(5,4)+g(6,4)+g(7,4)-g(4,2))/2
        X=(a-z*b)/(1-z)
        Y=(1-y)*(g(4,3)+a)+y*(g(3,1)+b)
        total=(1-jt)*(g(2,1)+a)+jt*(g(4,2)+b)-g(4,1)
        inner=g(4,1)+a+b-Y
        outer=(total-jr*inner)/(1-jr)
        sl=(3*g(3,2)+g(2,1)+g(4,2)+g(6,2))/2+X-g(4,1)-g(5,2)-g(7,2)
        sr=((3*g(6,5)+g(6,1)+g(6,2)+g(6,4)+g(7,1)+g(7,3)+g(7,4))/2
            -g(6,3)-g(7,2)-g(7,5))
        zl=(-(g(2,1)+g(4,2)+g(5,3)+g(6,2)+g(7,3)-g(3,1)-g(4,3))/2
            -Y+g(4,1)+g(5,2)+g(6,3)+g(7,2))
        zr=-(g(7,1)+g(7,3)+g(7,4)+g(7,6))/2+g(7,2)+g(7,5)
        cols.append((outer,inner,sl,sr,zl,zr))
    return [list(row) for row in zip(*cols)],(U,Q,R)


def solve_centered(matrix,rhs):
    def project(table,attr):
        return arb_mat([[getattr(val,attr) if isinstance(val,Centered) else (val if attr in ('c','v') else 0)
                         for val in row] for row in table])
    size=len(matrix)
    A,Ac=project(matrix,'v'),project(matrix,'c')
    pre=arb_mat([[Ac[i,j].mid() for j in range(size)] for i in range(size)]).inv()
    matching=pre*A
    def solve(b):
        return matching.solve(pre*b)
    v=solve(project(rhs,'v'))
    vc=(pre*Ac).solve(pre*project(rhs,'c'))
    du=solve(project(rhs,'du')-project(matrix,'du')*v)
    df=solve(project(rhs,'df')-project(matrix,'df')*v)
    return [[Centered.result(v[i,j],vc[i,j],du[i,j],df[i,j])
             for j in range(v.ncols())] for i in range(size)]


def check_box(e,f,method):
    ee=Centered(e,e.mid(),e.rad(),arb(0))
    ff=Centered(f,f.mid(),arb(0),f.rad())
    D,(U,Q,R)=charge_rows(ee,ff)
    k=1-ff
    if method=='middle':
        # The perturbation has dot g = g and dot d = -f*g.
        # Use the harmonic-trace rectangle formulas in the units g=1.
        means=mean_intervals(1/e.sqrt(),f,[0,0,0,0,0,(ee*R*R).v],40)
        rows=[r.copy() for r in D[:4]]
        for n in range(2):
            for j in range(6):
                rows[2+n][j]+=D[4][j]*means[n][0]+D[5][j]*means[n][1]
        rows.extend([[0,0,U,ee**2*Q,0,0],[0,0,0,0,0,ee*R]])
        v=[row[0] for row in solve_centered(rows,[[0],[0],[0],[0],[1],[-ff]])]
        zs=[sum(a*b for a,b in zip(row,v)) for row in D[4:]]
        ml,mr=[zs[0]*z[0]+zs[1]*z[1] for z in means]
        return [(zs[0]-ff*zs[1]+(ff*ml*v[1]+k*mr*v[4])/ee).v]
    rhs=[[0,0,0],[0,0,0],[0,-1,0],[0,0,-1],[1,0,0],[0,0,0]]
    v=solve_centered(D,rhs)
    gap=[U*v[2][i]+ee**2*Q*v[3][i] for i in range(3)]
    linear=[ee*gap[1]+ff*v[1][0],ee*gap[2]+k*v[4][0]]
    quadratic=[ff*v[1][1],ff*v[1][2]+k*v[4][1],k*v[4][2]]
    # gap[0] is the constant coefficient divided by e. The linear
    # coefficients vanish identically at e=0, at every horizon fraction.
    if method=='endpoint':
        linear_checks=[a.du for a in linear]
    else:
        linear_checks=[a.v for a in linear]
    return [gap[0].v,*linear_checks,*[a.v for a in quadratic]]


def cover_piece(bounds):
    ctx.prec=104
    a0,b0,c0,d0,mode=bounds
    stack=[(a0,b0,c0,d0,0)]
    count=depth_max=0
    maximum=None
    while stack:
        a,b,c,d,depth=stack.pop()
        try:
            checks=check_box(interval(a,b),interval(c,d),mode)
            val=max(z.upper() for z in checks) if all(z.is_finite() for z in checks) else arb('nan')
        except (ValueError,ZeroDivisionError,ArithmeticError):
            val=arb('nan')
        if val.is_finite() and val<0:
            count+=1
            depth_max=max(depth_max,depth)
            maximum=val if maximum is None else max(maximum,val)
            continue
        if depth>=42:
            raise ArithmeticError((mode,a,b,c,d,val))
        if (b-a)>(d-c)*(1+a)/2:
            mid=(a+b)/2
            stack.extend((l,h,c,d,depth+1) for l,h in ((a,mid),(mid,b)))
        else:
            mid=(c+d)/2
            stack.extend((a,b,l,h,depth+1) for l,h in ((c,mid),(mid,d)))
    row=[mode,*[str(x) for x in bounds[:4]],count,depth_max,maximum.str(12)]
    print(row,flush=True)
    return row


def main():
    intervals=[(F(0),F(1,64),'endpoint'),(F(1,64),F(1,8),'cone'),(F(1,8),F(1,4),'cone'),
               (F(1,4),F(1,2),'middle'),(F(1,2),F(1),'middle'),(F(1),F(16,9),'middle')]
    frac=[F(1,10),F(1,4),F(1,2),F(3,4),F(9,10)]
    pieces=[(a,b,c,d,mode) for a,b,mode in intervals for c,d in zip(frac,frac[1:])]
    with Pool(4) as pool:
        rows=pool.map(cover_piece,pieces,chunksize=1)
    with Path(__file__).with_name('isorotating_diring_shape_cover.csv').open('w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(('method','gap_to_total_horizon_lo','gap_to_total_horizon_hi','outer_fraction_lo',
                         'outer_fraction_hi','interval_boxes','maximum_depth','maximum_certified_upper'))
        writer.writerows(rows)
    print('All unequal-size shape rectangles passed:',sum(row[5] for row in rows))


if __name__=='__main__':
    main()
