"""Least rod ratio at which the fourth fixed-spin direction changes sign."""
import csv
from fractions import Fraction as F
from pathlib import Path
from flint import arb,arb_series,arb_mat,ctx
import verify_diring_sharp_index as tm
from verify_diring_sharp_index import determinant,interval,Model,lower

def jet(s,f,ds,df):
    return determinant(arb_series([s,ds],prec=3),arb_series([f,df],prec=3),True)
def system(x):
    s,f=x
    a=jet(s,f,1,0);b=jet(s,f,0,1);c=jet(s,f,1,1)
    return arb_mat([[a[0]],[b[1]]]),arb_mat([[a[1],b[1]],[c[2]-a[2]-b[2],2*b[2]]])
def minimum():
    ctx.prec=250
    x=[arb('2.57236479 +/- 1e-7'),arb('0.54009675 +/- 1e-7')]
    identity=arb_mat([[1,0],[0,1]])
    for step in range(9):
        y=[q.mid() for q in x]
        vals,J=system(y);_,B=system(x);pre=J.inv()
        R=identity-pre*B
        assert max(sum(abs(R[i,k]) for k in range(2)).upper() for i in range(2))<1
        K=arb_mat([[q] for q in y])-pre*vals+R*arb_mat([[z-m] for z,m in zip(x,y)])
        if step==0: assert all(q.contains_interior(K[i,0]) for i,q in enumerate(x))
        x=[q.intersection(K[i,0]) for i,q in enumerate(x)]
    assert max(q.rad().upper() for q in x)<arb('1e-51')
    return x

def on_line(s):
    ctx.prec=130;tm.N=5
    rows=[]
    for outer in (True,False):
        stack=[(F(i,16),F(i+1,16),0) for i in range(8)]
        while stack:
            a,b,dep=stack.pop()
            e=interval(a,b)
            x=Model.var(s.mid(),2*s.rad(),False)
            y=Model.var(e.mid(),2*e.rad(),True)
            flo,fhi=(a,b) if outer else (1-b,1-a)
            if flo>=F(7,16) and fhi<=F(5,8):order=2
            else:order=int(a==0)
            try:
                val=lower(-determinant(x,y,outer),0,order)/(2*e.rad())**order
                if val>0:
                    rows.append([int(outer),str(a),str(b),order,val.lower().str(14)])
                    continue
            except (ArithmeticError,ValueError,ZeroDivisionError):pass
            assert dep<24
            m=(a+b)/2;stack.extend([(a,m,dep+1),(m,b,dep+1)])
    return rows
if __name__=='__main__':
    s,f=minimum();rows=on_line(s)
    with Path(__file__).with_name('isorotating_diring_least_index.csv').open('w',newline='') as out:
        w=csv.writer(out);w.writerow(('critical_ratio','outer_fraction','shape_boxes'));w.writerow([s.str(46),f.str(46),len(rows)])
    with Path(__file__).with_name('isorotating_diring_least_index_cover.csv').open('w',newline='') as out:
        w=csv.writer(out);w.writerow(('outer_short','fraction_lo','fraction_hi','tested_derivative_order','strict_lower'));w.writerows(rows)
    print('Least threshold',s,'unique minimizing fraction',f,'shape boxes',len(rows),flush=True)
