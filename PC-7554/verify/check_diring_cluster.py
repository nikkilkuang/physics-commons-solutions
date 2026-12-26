"""High-precision original charges and fixed-charge mass tests for nonthermal ring pairs."""

import csv
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import root
from check_thermal_diring import Traces


ROOT=Path(__file__).parent


def source(p,l,g,q,k,d,sign):
    s=(p,l,g-q,q,k,d)
    def a(i,j):return sum(s[j-1:i-1])
    b1=mp.sqrt(2*a(3,1)*a(6,1)*a(7,1)/(p*a(5,1)))
    b2=sign*mp.sqrt(2*a(4,3)*a(6,4)*a(7,4)/(a(4,2)*q))
    X=a(5,1)*b1-q*b2
    Y=a(4,3)*a(5,1)*b1+a(3,1)*q*b2
    j=(p*a(5,1)*b1+a(4,2)*q*b2)/a(4,1)
    jr=a(4,1)*a(5,1)*q*b1*b2/Y
    jl=X*(p*a(4,3)*a(5,1)*b1-a(3,1)*a(4,2)*q*b2)/(a(4,1)*Y)
    sl=l*mp.sqrt(p*l*a(4,2)*a(6,2))*X/(a(4,1)*a(5,2)*a(7,2))
    sr=k*mp.sqrt(2*a(6,1)*a(6,2)*a(6,4)*k*a(7,1)*a(7,3)*a(7,4))/(a(6,3)*a(7,2)*a(7,5))
    prL=(p*a(4,2)*g*a(6,2)*a(7,3)/(2*a(3,1)*a(4,3))
         *(Y/(a(4,1)*a(5,2)*a(6,3)*a(7,2)))**2)
    prR=a(7,1)*a(7,3)*a(7,4)*d/(a(7,2)*a(7,5))**2
    tot=a(3,1)+a(6,4)
    assert abs(j-jl-jr)<mp.mpf('1e-49')*max(abs(jl),abs(jr))
    return [jl,jr,sl,sr],[-mp.log(prL)/2,-mp.log(prR)/2],tot,j/mp.sqrt(2*tot**3)


def balance(g,L,K,sign,spin=None):
    w3=g**3
    def eq(P,Q,K):
        _,u,_,j=source(P*w3,L*w3,g,Q*w3,K*w3,1,sign)
        return [u[0]/w3,u[1]/w3,*([g**mp.mpf('1.5')*(j-spin)] if spin is not None else [])]
    if spin is None:
        P,Q=mp.findroot(lambda P,Q:eq(P,Q,K),(L,K),tol=mp.mpf('1e-53'))
    else:
        # Starting at a smaller gap keeps the solution on the positive branch.
        P=Q=K=L
        for f in (mp.mpf('.1'),mp.mpf('.4'),mp.mpf('.7'),mp.mpf(1)):
            w=f*g
            def target(P,Q,K):
                _,u,_,j=source(P*w**3,L*w**3,w,Q*w**3,K*w**3,1,sign)
                return u[0]/w**3,u[1]/w**3,w**mp.mpf('1.5')*(j-spin)
            P,Q,K=mp.findroot(target,(P,Q,K),tol=mp.mpf('1e-53'),maxsteps=50)
    assert P>0 and Q>0 and K>0 and g>Q*w3
    return P,Q,K


def trace_means(p,l,g,q,k,d):
    # Direct quadrature in each unreflected rod; no assumption on the two lengths.
    b=d+k+g;h=b+l;c=d+k
    def integrals(first):
        def fn(theta):
            x=mp.sin(theta)**2
            if first:
                z=-h+l*x
                density=-2/mp.sqrt((-z-c)*(-z-d))
            else:
                z=-c+k*x
                density=2/mp.sqrt((z+h)*(z+b))
            cs=1-x
            return density,density/z,density*cs,density/z*cs
        return [mp.fsum(w*fn(v)[i] for v,w in PANELS) for i in range(4)]
    left,right=integrals(True),integrals(False)
    cols=[]
    for z1,z2 in ((1,0),(0,1)):
        pole=-z2*mp.sqrt(h*b*c*d)/mp.pi
        C=(z1-pole*left[1])/left[0]
        assert abs(z1+C*right[0]+pole*right[1]-z2)<mp.mpf('1e-49')
        cols.append((C*left[2]+pole*left[3],z1+C*right[2]+pole*right[3]))
    return mp.matrix(cols).T


def measured(g,L,K,sign,target):
    P,Q,K=balance(g,L,K,sign,target)
    l,p,k,q=[z*g**3 for z in (L,P,K,Q)]
    values,cones,mass,spin=source(p,l,g,q,k,1,sign)
    F=trace_means(p,l,g,q,k,1)
    controls=[mp.log(a) for a in (p,l,q,k)]+[g,mp.mpf(1)]
    def differentiate(col,row):
        def member(a):
            v=list(controls);v[col]=a
            p0,l0,q0,k0=map(mp.exp,v[:4])
            ch,u,_,_=source(p0,l0,v[4],q0,k0,v[5],sign)
            return mp.log(abs(ch[row])) if row<4 else u[row-4]
        return mp.diff(member,controls[col])
    A=mp.matrix(6,6)
    for i in range(6):
        for j in range(6):
            A[i,j]=differentiate(j,i)
    n=A[:4,:].copy()
    n[2:4,:]+=F*A[4:,:]
    tol=mp.mpf('1e-48')
    assert max(map(abs,cones))<tol
    def form(X,Y):
        v=mp.lu_solve(n[:,:4],-n[:,4:]*mp.matrix([X,Y]))
        z=A[4:,:]*mp.matrix([*v,X,Y])
        m=F*z
        return (X*z[0]+Y*z[1]+l*m[0]*v[1]+k*m[1]*v[3])/g**3
    a=form(1,0);b=form(0,1);c=(form(1,1)-a-b)/2
    expected=mp.matrix([[3*L/5-(6-4*sign)*L*K,3*L/5],[3*L/5,3*(L+K)/5]])
    matrix=mp.matrix([[a,c],[c,b]])
    error=max(map(abs,matrix-expected))
    eig=mp.eigsy(matrix,eigvals_only=True)[0]
    return [sign,g,L,K,P,Q,spin,g**3*spin**2,a,c,b,eig,error],(p,l,g-q,q,k,mp.mpf(1))


def finite_differences(s):
    tr=Traces(72)
    base=np.log(np.array(list(map(float,s))))
    def adjusted(v):
        spac=np.exp(v)
        p,l,u,q,k,d=spac
        ch,z,mass,j=source(*map(mp.mpf,(p,l,u+q,q,k,d)),-1)
        z=np.array(list(map(float,z)))
        w,far=tr.evaluate(spac,z)
        vals=np.array(list(map(float,ch)));vals[1]*=-1
        vals[2:]*=np.exp(w)@tr.av
        return vals,float(mass)*1.5+far,u+q,d
    bv,bm,bg,bd=adjusted(base)
    def stencil(h):
        diffs=[];errs=[]
        for k0 in (-2,-1,1,2):
            h0=h*k0
            def constraints(v):
                vals,_,g,d=adjusted(v)
                return np.r_[np.log(vals/bv),g-bg-h0,d-bd+h0/2]
            ans=root(constraints,base,tol=2e-12)
            residual=max(abs(constraints(ans.x)))
            assert residual<2e-13
            errs.append(residual);diffs.append(adjusted(ans.x)[1]-bm)
        return float(np.dot([-1,16,16,-1],diffs)/(12*h*h)),max(errs)
    coarse,ec=stencil(.0004)
    fine,ef=stencil(.0002)
    extrap=(16*fine-coarse)/15
    assert extrap<-.0001
    return coarse,fine,extrap,max(ec,ef)


def main():
    global PANELS
    mp.mp.dps=74
    nodes,weights=mp.gauss_quadrature(34,'legendre')
    PANELS=[((1+x)*mp.pi/4,w*mp.pi/4) for x,w in zip(nodes,weights)]
    rows=[]
    cfg=[(1,'.2','.4'),(1,'.10','.08'),(-1,'.08','.13'),(-1,'.012','.023')]
    for sign,L,K in cfg:
        for gap in ('.01','.0001','.000001'):
            row,_=measured(mp.mpf(gap),mp.mpf(L),mp.mpf(K),sign,None)
            if gap=='.000001':
                assert row[-1]<mp.mpf('8e-6')
                expected=(mp.mpf(L)+mp.mpf(K))>mp.mpf(3)/(5*(6-4*sign))
                assert (row[-2]<0)==expected
            rows.append(row)
    for target in (0,mp.mpf('1.25'),mp.mpf('-1.25')):
        row,_=measured(mp.mpf('.002'),mp.mpf('.5'),mp.mpf('.5'),-1,target)
        assert abs(row[6]-target)<mp.mpf('1e-45') and row[-2]<0
        rows.append(row)
    row,s=measured(mp.mpf('.05'),mp.mpf('.5'),mp.mpf('.5'),-1,0)
    rows.append(row)
    coarse,fine,ex,err=finite_differences(s)
    with (ROOT/'diring_cluster_mass_checks.csv').open('w',newline='') as out:
        w=csv.writer(out)
        w.writerow(('relative_sign','gap','L','K','P','Q','signed_reduced_spin','gap_cubed_j_squared',
                    'scaled_K11','scaled_K12','scaled_K22','least_eigenvalue','matrix_limit_max_error'))
        for v in rows:w.writerow([mp.nstr(a,20) if isinstance(a,mp.mpf) else a for a in v])
    with (ROOT/'diring_zero_spin_mass_checks.csv').open('w',newline='') as out:
        w=csv.writer(out);w.writerow(('coarse_hessian','fine_hessian','extrapolated_hessian','max_constraint_error'))
        w.writerow((coarse,fine,ex,err))
    print('Co- and counter-rotating cluster comparisons:',len(rows))
    print('Finite zero-spin hessian',coarse,fine,ex,'residual',err)
    for v in rows[2:12:3]:print('w=1e-6',v[0],mp.nstr(v[2],5),mp.nstr(v[3],5),
                                  'least eigenvalue',mp.nstr(v[-2],13),'entry error',mp.nstr(v[-1],6))


if __name__=='__main__':
    main()
