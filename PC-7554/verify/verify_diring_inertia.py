"""Four negative fixed-spin directions on the fat isorotating vacuum di-rings.

All spacings are in units of the gap g.  Variables with a scaling factor in
their definition below are multiplied by that factor only at the background.
The six physical derivatives keep the scaling factors fixed.
"""

import csv
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path

from flint import arb, ctx
from verify_isorotating_energy import Centered, interval
from verify_isorotating_shapes import solve_centered


def columns(w, m, short_outer):
    # 1/(1+l) = w*L and 1/(1+k) = w*K.  One of L,K equals one.
    L, K = (1, m) if short_outer else (m, 1)
    u = w*m
    X, Y = 1-w*L, 1-w*K
    xu, yu = X*K, Y*L
    su, tu = xu+yu, 1+m-u
    zu = X*Y
    vu, kap = w*su+zu, 2*w*tu+zu
    base = vu**2+2*zu*w*u
    A = kap*(base+su*w**2*u)
    B = tu*kap*(base+2*xu*w**2*u)
    C = tu**2*(X**2+3*w*L*vu+2*w**2*L*u)
    R = 2*C/(B+(B**2+4*w*u*A*C).sqrt())  # d/w

    cs, bs, hs = w**2*K*R+Y, 1+w**2*K*R, tu+w*u*R
    diff = bs*tu**2/(w**2*K*tu**2+hs*Y*kap)  # (xi-h)/w
    Ut = hs*tu/diff                         # U*w*u^2
    denominator = 1+w**2*L*diff
    aa = (Ut+w*u*(hs+yu))/denominator       # a*u^2/L
    bb = cs/denominator                      # beta*K/L

    scale = w*u**2
    xscale, cscale = w**2*L*K**2, w**2*L**2*K
    xt, kt, ct = X*xscale, Y*cscale, cs*cscale
    at, bt = w*L*aa, w**3*L**3*K*bb
    la, kb = X*aa, Y*w**2*L**3*bb           # l*a*scale, k*beta*scale
    St = xscale+la+kb
    Bt = Ut+w*u*(hs+yu)
    C1 = ct*kt+(ct+kt)*at-scale*kb+Bt*St    # C1*scale^2
    T = cscale*cs**2+cs*St+w*K*kb           # T*scale*w*K
    cka = w**2*L**3*Y*cs*aa                 # c*k*a*scale^2
    out = []
    # The physical coordinate order is log(a,beta,l,k,d,g).
    for j in range(6):
        va, vb, vl, vk, vd, vg = (int(i == j) for i in range(6))
        dt = xu*vl+yu*vk+u*vg
        dc = w**2*K*R*vd+Y*vk
        db = dc+w*K*vg
        dh = w*u*R*vd+dt
        dtheta_inner = kb*(vk+vb)
        dq = dtheta_inner+kb*vg
        dS = scale*vg+xt*vl+la*(vl+va)+dtheta_inner
        dU = at*vg+la*vl+aa*va+dtheta_inner
        dB = w*u*dh+kt*vk+dU
        dct = cscale*dc
        dC = (dct*kt+ct*kt*vk+(dct+kt*vk)*at+(ct+kt)*at*(va+vg)
              -scale*dq+dB*St+Bt*dS)
        dT = 2*cscale*cs*dc+dc*St+cs*dS+w*K*dq
        slope = (dC/C1-dU/Ut)/2
        drift = (dc/cs+va-dB/Bt-vb)/2
        jl = vl+va+slope-(ct*kt+cka)*drift/C1
        jr = vk+vb+slope+(Bt*St-cka)*drift/C1
        left = w*L*vg+X*vl
        right = w*K*vg+Y*vk
        sl = 2*vl+slope+(dU/Ut+dt/tu)/2-left-dh/hs
        sr = (2*vk+((kt*vk+dS+bt*(vb+vg))/(kt+St+bt)+dt/tu+dT/T+db/bs)/2
              -right-dh/hs-dc/cs)
        minus_zr = (dT/T+db/bs+vd-2*dh/hs-2*dc/cs)/2
        minus_zl = (dC/C1-aa*va/(xscale+aa)+2*vg+dt/tu+db/bs
                    +2*cka*drift/C1-2*left-2*right-2*dh/hs)/2
        out.append((jl, jr, sl, sr, minus_zr, minus_zl))
    return [list(row) for row in zip(*out)]


def minor_enclosures(w, m, short_outer):
    ww = Centered(w, w.mid(), w.rad(), arb(0))
    mm = Centered(m, m.mid(), arb(0), m.rad())
    rows = columns(ww, mm, short_outer)
    rot = [row[:2] for row in rows[:2]]
    det_rot = rot[0][0]*rot[1][1]-rot[0][1]*rot[1][0]
    spin_solve = solve_centered(rot, [[-v for v in row[2:]] for row in rows[:2]])
    matrix = [[row[2+j]+row[0]*spin_solve[0][j]+row[1]*spin_solve[1][j]
               for j in range(4)] for row in rows[2:]]
    a,b,c,d = matrix
    two = a[0]*b[1]-a[1]*b[0]
    def minor(i,j,k):
        return ((a[i]*b[j]-a[j]*b[i])*c[k]+(a[j]*b[k]-a[k]*b[j])*c[i]
                +(a[k]*b[i]-a[i]*b[k])*c[j])
    three = minor(0,1,2)
    four = d[3]*three-d[2]*minor(0,1,3)+d[1]*minor(0,2,3)-d[0]*minor(1,2,3)
    return [v.v for v in (det_rot,a[0],two,three)], four


def negative_minors(w,m,short_outer):
    leading, four = minor_enclosures(w,m,short_outer)
    return [*leading, four.v]


def cover(bounds):
    short_outer, wlow, whigh, mlow, mhigh = bounds
    stack = [(wlow, whigh, mlow, mhigh, 0)]
    ctx.prec = 100
    accepted = skipped = deepest = edge_boxes = 0
    lower = None
    while stack:
        a,b,c,d,depth = stack.pop()
        # s>=4 iff 1+m-6*w*m>=0.  The maximum of a bilinear
        # function on a closed rectangle occurs at a corner.
        if max(1+m-6*w*m for w in (a,b) for m in (c,d)) < 0:
            skipped += 1
            continue
        try:
            ww = interval(a,b)
            values, fourth = minor_enclosures(ww, interval(c,d), short_outer)
            # This derivative is tested only on a full rectangle touching w=1.
            # The fourth determinant vanishes identically on that face.
            values.append(-fourth.du/ww.rad() if b==1 else fourth.v)
        except (ArithmeticError, ValueError, ZeroDivisionError):
            values = [arb('nan')]
        if all(v.is_finite() and v>0 for v in values):
            accepted += 1
            edge_boxes += int(b==1)
            deepest = max(deepest, depth)
            lower = ([v.lower() for v in values] if lower is None else
                     [min(x,y.lower()) for x,y in zip(lower, values)])
            continue
        if depth >= 38:
            raise ArithmeticError((bounds,a,b,c,d,values))
        if b-a >= d-c:
            mid = (a+b)/2
            stack.extend((lo,hi,c,d,depth+1) for lo,hi in ((a,mid),(mid,b)))
        else:
            mid = (c+d)/2
            stack.extend((a,b,lo,hi,depth+1) for lo,hi in ((c,mid),(mid,d)))
    row = [('outer' if short_outer else 'inner'), *map(str,bounds[1:]),
           accepted, skipped, deepest, edge_boxes, *([v.str(12) for v in lower] if lower else ['']*5)]
    print(row,flush=True)
    return row


def main():
    grid = [Fraction(i,4) for i in range(5)]
    jobs = [(outer,w0,w1,m0,m1) for outer in (True,False)
            for w0,w1 in zip(grid,grid[1:]) for m0,m1 in zip(grid,grid[1:])]
    with Pool(4) as pool:
        rows = pool.map(cover,jobs,chunksize=1)
    path = Path(__file__).with_name('isorotating_diring_inertia.csv')
    with path.open('w', newline='') as out:
        writer = csv.writer(out)
        writer.writerow(('short_horizon','w_lo','w_hi','m_lo','m_hi','accepted_boxes',
                         'outside_boxes','maximum_depth','fourth_minor_derivative_boxes','spin_minor_lower','first_minor_lower',
                         'second_minor_lower','third_minor_lower','fourth_value_or_inward_derivative_lower'))
        writer.writerows(rows)
    print('Fat fixed-spin Hessians certified:',sum(r[5] for r in rows))


if __name__ == '__main__':
    main()
