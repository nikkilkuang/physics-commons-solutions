"""Uniform negative index three at large and intermediate di-ring separation."""

import csv
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path

from flint import arb, ctx
from verify_diring_asymmetric import column, stationary
from verify_isorotating_energy import Centered, equilibrium_column, interval, shape
from verify_isorotating_shapes import solve_centered


def minors(parameter, fraction, thin):
    t = Centered(parameter,parameter.mid(),parameter.rad(),arb(0))
    f = Centered(fraction,fraction.mid(),arb(0),fraction.rad())
    geom = shape(t,f) if thin else stationary(t,f)
    cols = []
    # First eliminate the two rotation controls at fixed individual spins.
    for j in range(5):
        left,right,vl,vk,X = (int(i==j) for i in range(5))
        vel = [left,vl,right,vk]
        if thin:
            jl,jr,sl,sr,zl,zr = equilibrium_column(geom,f,vel,X)
        else:
            jl,jr,sl,sr,zl,zr = column(geom,vel,X,-f*X)
        cols.append((jl,jr,sl,sr,f*zr-zl))
    rows = [list(row) for row in zip(*cols)]
    rot = [r[:2] for r in rows[:2]]
    spin = rot[0][0]*rot[1][1]-rot[0][1]*rot[1][0]
    sol = solve_centered(rot,[[-x for x in r[2:]] for r in rows[:2]])
    a,b,c = [[row[j+2]+row[0]*sol[0][j]+row[1]*sol[1][j] for j in range(3)]
             for row in rows[2:]]
    two = a[0]*b[1]-a[1]*b[0]
    three = two*c[2]+(a[1]*b[2]-a[2]*b[1])*c[0]+(a[2]*b[0]-a[0]*b[2])*c[1]
    return [spin.v,a[0].v,two.v],three


def cover(bounds):
    thin,a0,b0,c0,d0 = bounds
    stack = [(a0,b0,c0,d0,0)]
    lower = None
    accepted = edge = deepest = 0
    ctx.prec = 102
    while stack:
        a,b,c,d,depth = stack.pop()
        try:
            f = interval(c,d)
            values,three = minors(interval(a,b),f,thin)
            if not thin and c==0:
                values.append(three.df/f.rad())
            elif not thin and d==1:
                values.append(-three.df/f.rad())
            else:
                values.append(three.v)
        except (ArithmeticError,ValueError,ZeroDivisionError):
            values = [arb('nan')]
        if all(v.is_finite() and v>0 for v in values):
            accepted += 1
            edge += int(not thin and (c==0 or d==1))
            deepest = max(deepest,depth)
            lower = ([v.lower() for v in values] if lower is None else
                     [min(x,y.lower()) for x,y in zip(lower,values)])
            continue
        if depth>=37:
            raise ArithmeticError((bounds,a,b,c,d,values))
        if (b-a) > (d-c)*(1+a):
            z=(a+b)/2
            stack.extend((lo,hi,c,d,depth+1) for lo,hi in ((a,z),(z,b)))
        else:
            z=(c+d)/2
            stack.extend((a,b,lo,hi,depth+1) for lo,hi in ((c,z),(z,d)))
    row = [('thin_u' if thin else 'finite_s'),*map(str,bounds[1:]),accepted,deepest,edge,
           *[x.str(12) for x in lower]]
    print(row,flush=True)
    return row


def main():
    fgrid = [Fraction(j,4) for j in range(5)]
    jobs = []
    for thin,grid in [(True,[Fraction(i,4) for i in range(4)]),
                      (False,[Fraction(9,16),Fraction(1),Fraction(2),Fraction(4)])]:
        jobs.extend((thin,a,b,c,d) for a,b in zip(grid,grid[1:])
                    for c,d in zip(fgrid,fgrid[1:]))
    with Pool(4) as pool:
        rows = pool.map(cover,jobs,chunksize=1)
    with Path(__file__).with_name('isorotating_diring_three_directions.csv').open('w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(('coordinate','lower','upper','outer_fraction_low','outer_fraction_high',
                         'boxes','maximum_depth','derivative_boxes','spin_minor_lower','first_minor_lower',
                         'second_minor_lower','third_value_or_inward_derivative_lower'))
        writer.writerows(rows)
    print('Thin and intermediate fixed-spin Hessians certified:',sum(r[5] for r in rows))


if __name__=='__main__':
    main()
