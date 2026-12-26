"""Independent original-spacing charge derivatives and nonlinear mass differences."""

import csv
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import root

from flint import arb, ctx
from check_diring_cluster import source
from check_isorotating_diring import initial_ratios
from check_thermal_diring import adjusted, Traces
from verify_diring_asymmetric import column
from verify_diring_inertia import negative_minors
from verify_diring_three_directions import minors as three_minors

ROOT = Path(__file__).parent


def original(s, f):
    l, k = s*f, s*(1-f)
    pper, qper, rr = initial_ratios(mp.sqrt(s), f)
    p,q,d = pper*l, qper*k, rr/mp.sqrt(s)
    rods = [p,l,1-q,q,k,d]
    a = (p*(1-q)/l-q)
    beta = (1+l+p)*q/k
    return rods, [l,k,d,a,beta]


def log_source(rods):
    p,l,u,q,k,d = rods
    ch,z,_,_ = source(p,l,u+q,q,k,d,1)
    return mp.matrix([mp.log(val) for val in ch]+list(z))


def original_derivatives(rods):
    step = mp.mpf('1e-65')
    matrix = mp.matrix(6)
    for j in range(6):
        v = rods.copy()
        v[j] *= mp.exp(1j*step)
        matrix[:,j] = log_source(v).apply(mp.im)/step
    return matrix


def map_to_rods(a,beta,l,k,g,d):
    theta = l*a+k*beta
    U = (g+l)*a+k*beta
    diff = g+l-theta
    radical = mp.sqrt(diff**2+4*l*U)
    p = 2*l*U/(diff+radical) if mp.re(diff)>0 else (radical-diff)/2
    q = g*k*beta/(g+l+p)
    return [p,l,g-q,q,k,d]


def test_derivatives(st, ft):
    s,f = mp.mpf(st),mp.mpf(ft)
    rods,geom = original(s, f)
    l,k,d,a,beta = geom
    vals = log_source(rods)
    balance = max(abs(vals[i]) for i in (4,5))
    assert balance < mp.mpf('1e-85')
    D = original_derivatives(rods)
    step = mp.mpf('1e-65')
    coordinates = [a,beta,l,k,mp.mpf(1),d]
    checked = mp.matrix(6)
    for j in range(6):
        v = coordinates.copy()
        v[j] *= mp.exp(1j*step)
        rates = mp.matrix([mp.im(mp.log(r))/step for r in map_to_rods(*v)])
        checked[:,j] = D*rates
    columns = []
    for j in range(6):
        va,vb,vl,vk,vg,vd = [int(i==j) for i in range(6)]
        columns.append(column(geom,[va,vl,vb,vk],vg,d*vd))
    test = mp.matrix(columns).T
    col_error = max(abs(a-b)/(1+abs(a)) for a,b in zip(checked,test))
    assert col_error < mp.mpf('1e-62'), (st,ft,col_error)
    # At fixed physical g a q displacement moves the complementary gap u=g-q.
    p,_,u,q,_,_ = rods
    spin = mp.matrix(6,2)
    spin[:,0] = D[:,0]
    spin[:,1] = D[:,3]-q/u*D[:,2]
    shapes = mp.matrix(6,4)
    for j,i in enumerate((1,4,5)):
        shapes[:,j] = D[:,i]
    shapes[:,3] = D[:,2]/u
    fixed = shapes-spin*(spin[:2,:]**-1)*shapes[:2,:]
    H = mp.matrix(4)
    # Actual forces on q=(l,k,d,g), with the sign for negative energy.
    weights = [l,k,d,1]
    for i,num in enumerate((2,3,5,4)):
        H[i,:] = (1 if i<2 else -1)*fixed[num,:]
    form = mp.diag(weights)*H
    symmetry = mp.mnorm(form-form.T)/max(1,mp.mnorm(form))
    assert symmetry < mp.mpf('1e-69'), (st,ft,symmetry)
    minors = [mp.det(H[:i,:i]) for i in range(1,5)]
    if s>=4:
        assert min(minors)>0
        w = 1/(1+min(l,k))
        m = (1+min(l,k))/(1+max(l,k))
        values = negative_minors(arb(mp.nstr(w,110)),arb(mp.nstr(m,110)),l<=k)
        for ref, val in zip(minors,values[1:]):
            assert abs(mp.mpf(val.mid().str(95,radius=False))-ref)<mp.mpf('1e-65'),(st,ft,val,ref)
    restricted = mp.matrix([[1,0,0],[0,1,0],[0,0,-f/d],[0,0,1]])
    sect = restricted.T*form*restricted
    thin = s<=mp.mpf(9)/16
    if thin:
        w = 1/d
        rho2 = s/w**2
        rescale = mp.diag([1-f,f,1/w])
        sect = rescale*sect*rescale/(w**2*f*(1-f))
        sect = mp.diag([1/(rho2*(1-f)),1/(rho2*f),1])*sect
    else:
        sect = mp.diag([1/l,1/k,1])*sect
    three = [mp.det(sect[:i,:i]) for i in range(1,4)]
    if s<=4:
        parameter = mp.sqrt(s) if thin else s
        checks,last = three_minors(arb(mp.nstr(parameter,115)),arb(mp.nstr(f,115)),thin)
        for ref,val in zip(three,[*checks[1:],last.v]):
            assert abs(mp.mpf(val.mid().str(95,radius=False))-ref)<mp.mpf('1e-65'),(st,ft,val,ref)
        assert min(three)>0
    return [st,ft,*[mp.nstr(t,18) for t in (balance,col_error,symmetry,*minors,*three)]]


def mass_difference(st, ft, control):
    s,f = map(mp.mpf,(st,ft))
    rods,_ = original(s,f)
    D = np.array(original_derivatives(rods)).reshape(6,6).astype(float)
    spac = np.array(rods,dtype=float).ravel()
    base = np.log(spac)
    tr = Traces(104)
    ch0,_,m0 = adjusted(base,tr)
    p,l,u,q,k,d = spac
    g = u+q
    means = np.array([tr.evaluate(spac,z)[0]@tr.av for z in np.eye(2)]).T
    physical = D[:4].copy()
    physical[2:] += means@D[4:]
    factors = np.array([[0,0,u/g,q/g,0,0],[0,0,0,0,0,1]])
    direction = [1,-float(f)*g/d] if control=='gap' else [0,1]
    v = np.linalg.solve(np.vstack([physical,factors]),[*[0.]*4,*direction])
    z = D[4:]@v
    trace,_ = tr.evaluate(spac,z)
    av = trace@tr.av
    variance = ((trace-av[:,None])**2)@tr.av
    prediction = z@([g*direction[0],d*direction[1]])+av@(spac[[1,4]]*v[[1,4]])-variance@spac[[1,4]]
    def stencil(h):
        masses, errors = [], []
        for off in (-2,-1,1,2):
            def residual(params):
                ch,_,_ = adjusted(params,tr)
                r = np.exp(params)
                return np.r_[np.log(ch/ch0),(r[2]+r[3])/g-1-off*h*direction[0],
                             r[5]/d-1-off*h*direction[1]]
            ans = root(residual,base+off*h*v,tol=1e-12)
            err = max(abs(residual(ans.x)))
            assert err<4e-11, (st,ft,err)
            masses.append(adjusted(ans.x,tr)[2]-m0)
            errors.append(err)
        return np.dot([-1,16,16,-1],masses)/(12*h*h),max(errors)
    coarse,ec = stencil(.002)
    fine,ef = stencil(.001)
    ext = (16*fine-coarse)/15
    rel = abs(ext/prediction-1)
    assert prediction<0 and rel<2e-4,(st,ft,prediction,ext,rel)
    return [st,ft,control,prediction,coarse,fine,ext,rel,max(ec,ef)]


def main():
    mp.mp.dps = 145
    ctx.prec = 395
    tests = [('1e-8','1e-14'),('0.5','0.1'),('0.5625','0.99999999999999999999'),('0.7','1e-25'),('0.72','1e-25'),('0.75','0.9999999999999999999'),
             ('1','0.02'),('1','0.98'),('4','1e-20'),('4','0.5'),
             ('4','0.99999999999999999999'),('20','0.001'),('20','0.999'),
             ('1e8','1e-13'),('1e8','0.99'),('1e8','0.9999999999999')]
    rows = [test_derivatives(s,f) for s,f in tests]
    masses = [mass_difference(s,f,c) for s,f,c in
              [('1.2','0.025','gap'),('1.2','0.975','gap'),('4','0.02','inner_axis'),
               ('4','0.98','inner_axis'),('12','0.05','inner_axis'),('12','0.95','inner_axis')]]
    for dest,header,entries in [
        ('isorotating_diring_original_minors.csv',
         ('horizons_over_gap','outer_fraction','max_log_period_error','largest_scaled_jacobian_error',
          'relative_maxwell_error','minor_1','minor_2','minor_3','minor_4',
          'restricted_minor_1','restricted_minor_2','restricted_minor_3'),rows),
        ('isorotating_diring_asymmetric_mass.csv',
         ('horizons_over_gap','outer_fraction','control','original_hessian','coarse_mass_hessian',
          'fine_mass_hessian','extrapolated_mass_hessian','relative_difference','max_charge_residual'),masses)]:
        with (ROOT/dest).open('w',newline='') as out:
            writer=csv.writer(out)
            writer.writerow(header)
            writer.writerows(entries)
    print('Compared all six source rows and both physical axis velocities at',len(rows),'shapes.')
    print('Largest scaled original Jacobian difference:',max(float(r[3]) for r in rows))
    for row in masses:
        print('Independent nonlinear mass:',*row)


if __name__=='__main__':
    main()
