"""Exact ternary quotient test at an orthogonal shortest pair of a competing minimizer."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from time import perf_counter

from check_projected_phase import ONE,ROWS,projected_upper,up


def ternary_test(target,cap=5000000):
    tic=perf_counter()
    # dot products use fixed-point integer numerators at denominator ONE.
    low=int(ONE*target)
    lo=(low,3*low//4,0,-ONE//2,0)
    hi=(4*ONE//3+1,9*ONE//8,ONE//2,ONE//2,ONE//2)
    assert F(9,8)**2>F(4,3)/target
    queue=[(lo,hi,0)];counts=Counter();n=deep=0
    while queue:
        l,h,d=queue.pop();n+=1;deep=max(deep,d)
        qs=projected_upper(l,h,ONE)
        if qs is None or min(qs)<low:
            counts['primal']+=1;continue
        a,b,x,y,z=l;A,B,X,Y,Z=h
        # G^-1[v] = i²/a+(j-i x)²/b + ab(k-j z+i(x z-y))².
        v0=x*z-Y*ONE;v1=X*Z-y*ONE
        for i,j,k in ROWS:
            t=max(abs(j*ONE-i*x),abs(j*ONE-i*X))
            m=k*ONE**2+min(-j*z,-j*Z)*ONE+min(i*v0,i*v1)
            M=k*ONE**2+max(-j*z,-j*Z)*ONE+max(i*v0,i*v1)
            s=max(abs(m),abs(M))
            u=up(i*i*ONE**2,a)+up(t*t,b)+up(A*B*s*s,ONE**5)
            if u<low:break
        else:
            if d>=100 or n>=cap:return dict(target=str(target),closed=False,box=[l,h],nodes=n,depth=d)
            k=max(range(5),key=lambda j:(4,4,3,2,3)[j]*(h[j]-l[j]))
            mid=(l[k]+h[k])//2;assert l[k]<mid<h[k]
            queue.extend([(l,h[:k]+(mid,)+h[k+1:],d+1),(l[:k]+(mid,)+l[k+1:],h,d+1)])
            continue
        counts['dual']+=1
    assert n==2*sum(counts.values())-1
    return dict(target=str(target),closed=True,counts=counts,nodes=n,depth=deep,seconds=perf_counter()-tic)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('target',type=F);p.add_argument('--out');a=p.parse_args()
    r=ternary_test(a.target)
    if a.out:
        with open(a.out,'w') as z:json.dump(r,z);z.write('\n')
    print(r)
