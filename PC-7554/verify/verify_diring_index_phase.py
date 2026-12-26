"""Inertia on both sides of the common-speed mechanical transition."""
import csv
from fractions import Fraction as F
from multiprocessing import get_context
from pathlib import Path
from flint import arb,ctx
import verify_diring_sharp_index as tm
from verify_diring_sharp_index import Model,determinant,interval,corner,lower

def lowforce(u,f,radical=None):
    if radical is None: radical=lambda x:x.sqrt()
    s=u*u;L=f;K=1-f;l=s*L;k=s*K;t=1+s
    vbar=1+f*k;z=l*k;eta=2*t+z
    a0=eta*(s*vbar**2+2*f*k+1)
    b0=u*t*eta*(s*vbar**2+2*f*k+2*f)
    c0=(1+k)*t**2*(l*l*(1+k)+3*s*vbar+2)
    rho=2*c0/(b0+radical(b0*b0+4*a0*c0))
    c=rho+u*k;b=c+u;h=b+u*l
    delta=b/(1+h*u*K*eta/t**2)
    Ueq=h*t/delta
    aa=(h+u*(k+Ueq))/(delta+u*(1+l))
    bb=c/(delta+u*(1+l))
    theta=l*aa+k*bb;S=1+l+theta;Q=k*bb
    U=(1+l)*aa+Q;B=h+u*(k+U)
    T=c*c+u*c*S+s*Q
    C=c*k+(c+u*k)*aa-u*Q+B*S
    diff=1+l-theta
    P=2*L*U/(diff+radical(diff**2+4*l*U))
    Qp=K*bb/(1+l+s*P)
    cols=[]
    for i in range(5):
        va,vb,vl,vk,vd=[int(j==i) for j in range(5)]
        dl,dk=l*vl,k*vk
        dS=dl+l*aa*(vl+va)+Q*(vk+vb)
        dU=aa*dl+(1+l)*aa*va+Q*(vk+vb)
        dc=rho*vd+u*dk;dh=dc+u*dl;dB=dh+u*(dk+dU)
        dQ=Q*(vk+vb)
        dT=(2*c+u*S)*dc+u*c*dS+s*dQ
        dC=dc*k+c*dk+(dc+u*dk)*aa+(c+u*k)*aa*va-u*dQ+dB*S+B*dS
        slope=(dC/C-dU/U)/2
        drift=(dc*aa+c*aa*va-dB*bb-B*bb*vb)/(2*C)
        jl=vl+va+slope-(1+aa)*k*drift/aa
        jr=vk+vb+slope+(S/bb-k)*drift
        sl=2*vl+slope+(dU/U+(dl+dk)/t)/2-dl/(1+l)-dh/h
        sr=2*vk+((dk+dS+bb*vb)/(k+S+bb)+(dl+dk)/t+dT/T+dc/b)/2-dk/(1+k)-dh/h-dc/c
        dP=(L*(U*vl+dU)-P*(2*dl-dS))/(2*s*P+diff)
        dQp=Qp*(vk+vb-(dl+s*dP)/(1+l+s*P))
        u3=u*s
        zr=((dP-P*dh/h)/(h+u3*P)-L*(vl-dh/h)/(h-u3*L)
            +(dQp-Qp*dc/c)/(c+u3*Qp)-K*(vk-vd)/(rho+u3*K))/2
        cols.append((jl,jr,sl,sr,zr))
    rows=list(map(list,zip(*cols)))
    for i in range(4):
        reciprocal=1/rows[i][i]
        for j in range(i+1,5):
            factor=rows[j][i]*reciprocal
            for k in range(i+1,5): rows[j][k]-=factor*rows[i][k]
    return rows[4][4]

def phase_tile(job):
    zone,side,i,k=job
    ctx.prec=100
    grids={'small':[F(0),F(3,16),F(3,8),F(9,16),F(3,4)],
           'negative':[F(9,16),F(3,4),F(1),F(5,4),F(3,2),F(7,4),F(2)],
           'slope':[F(2),F(9,4),F(5,2),F(11,4),F(3),F(13,4)]}
    A,B=grids[zone][i:i+2]
    step=F(1,16)
    stack=[(A,B,k*step,(k+1)*step,0)]
    counts=[0,0];deep=0;lo=[None,None]
    while stack:
        a,b,c,d,depth=stack.pop()
        tm.N=5 if c==0 and zone!='small' else 3
        S=interval(a,b);E=interval(c,d)
        x=Model.var(S.mid(),2*S.rad(),False);e=Model.var(E.mid(),2*E.rad(),True)
        edge=0
        try:
            if zone=='small':
                det=-lowforce(x,e if side else 1-e);p=q=0
            else:
                det=determinant(x,e,side)
                if zone=='negative':det=-det
                p=int(zone=='slope');q=int(c==0);edge=q
            bound=lower(det,p,q)/((2*S.rad())**p*(2*E.rad())**q)
            if bound>0:
                counts[edge]+=1;deep=max(deep,depth)
                lo[edge]=bound.lower() if lo[edge] is None else min(lo[edge],bound.lower())
                continue
        except (ArithmeticError,ValueError,ZeroDivisionError):pass
        if depth>=34: raise ArithmeticError((job,tuple(map(str,(a,b,c,d)))))
        if b-a>4*(d-c):
            mid=(a+b)/2;stack.extend((v,w,c,d,depth+1) for v,w in ((a,mid),(mid,b)))
        else:
            mid=(c+d)/2;stack.extend((a,b,v,w,depth+1) for v,w in ((c,mid),(mid,d)))
    row=[zone,int(side),str(A),str(B),k,*counts,deep,*['' if q is None else q.str(10) for q in lo]]
    print(row,flush=True)
    return row
if __name__=='__main__':
    import sys
    import sympy as sp
    f=sp.symbols('f',real=True)
    assert sp.factor(lowforce(sp.Integer(0),f,sp.sqrt)+sp.Rational(3,5))==0
    jobs=[(z,side,i,k) for z,n in (('small',4),('negative',6),('slope',5)) for side in (True,False) for i in range(n) for k in range(8)]
    if len(sys.argv)>1:jobs=[job for job in jobs if job[0] in sys.argv[1:]]
    with get_context('fork').Pool(3) as pool:rows=pool.map(phase_tile,jobs,chunksize=1)
    if len(rows)==240:
        with Path(__file__).with_name('isorotating_diring_index_phase.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(('test','outer_short','shape_low','shape_high','fraction_cell',
                'direct_boxes','edge_boxes','maximum_depth','direct_lower','edge_lower'));w.writerows(rows)
    print('Full index phase',sum(r[5]+r[6] for r in rows),'boxes.',flush=True)
