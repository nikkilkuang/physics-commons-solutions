"""Directed binary64 Taylor enclosures for the completely monotone Ewald kernels."""
from math import factorial, frexp, ldexp, pi
from pathlib import Path

import numpy as np
from flint import arb
from numba import njit

from certify import PI
FIRST=-20
LAST=12
PARTS=64
ORDER=7
WEIGHTS=[0,1,1.5,2.5,-1,4]
FILE=Path(__file__).parent/'data/kernel_table.npy'


def make_table():
    table=np.empty(((LAST-FIRST+1)*PARTS,6,ORDER+1,2))
    for k in range(FIRST,LAST+1):
        for i in range(PARTS):
            t=(k-FIRST)*PARTS+i
            a=arb(ldexp((PARTS+i)/PARTS,k))
            for kind,m in enumerate(WEIGHTS):
                x=PI*a if kind<4 else 2*PI*a.sqrt()
                if kind<4:
                    start=m%1
                    if start==0:
                        j0=-(-x).ei()
                    else:
                        j0=(PI/x).sqrt()*x.sqrt().erfc()
                else:
                    start=0 if m==4 else -1
                    j0=-(-x).ei() if m==4 else (-x).exp()+x*(-x).ei()
                js={start:j0}
                ex=(-x).exp();r=start
                while r<m+ORDER:
                    js[r+1]=(ex+arb(r)*js[r])/x;r+=1
                coeff=[1]
                for n in range(ORDER+1):
                    if kind<4:
                        val=PI**n*js[m+n]
                    else:
                        val=2*a.sqrt()**(-2*n-1)*sum(b*x**h*js[m+h] for h,b in enumerate(coeff))/(2**n)
                        new=[0]*(n+2)
                        for h,b in enumerate(coeff):
                            new[h]+=(2*n+1-h)*b
                            new[h+1]+=b
                        coeff=new
                    table[t,kind,n]=[max(0.,np.nextafter(float(val.lower()),-np.inf)),np.nextafter(float(val.upper()),np.inf)]
                    assert np.isfinite(table[t,kind,n]).all()
    np.save(FILE,table)


@njit(cache=True)
def down(a):
    return np.nextafter(a,-np.inf)

@njit(cache=True)
def up(a):
    return np.nextafter(a,np.inf)

@njit(cache=True)
def mul(a,b,c,d):
    return down(min(a*c,a*d,b*c,b*d)),up(max(a*c,a*d,b*c,b*d))

@njit(cache=True)
def phi(table,kind,n,x,upper):
    mant,k=frexp(x)
    k-=1
    if not FIRST<=k<=LAST:
        raise ValueError('kernel-table range')
    i=int(2*mant*PARTS)-PARTS
    cell=(k-FIRST)*PARTS+i
    diff=x-ldexp((i+PARTS)/PARTS,k)
    deg=4 if upper else 5
    value=0.
    facts=(1.,1.,2.,6.,24.,120.)
    for j in range(deg,-1,-1):
        pos=bool(upper) if j%2==0 else not bool(upper)
        q=table[cell,kind,n+j,int(pos)]
        if j%2:q=-q
        if upper:
            value=up(up(value*diff)+up(q/facts[j]))
        else:
            value=down(down(value*diff)+down(q/facts[j]))
    return max(0.,value)


@njit(cache=True)
def sum_derivatives(table,co,wt,sc,kind):
    acc=np.zeros(4)
    for i in range(len(co)):
        b=np.zeros((3,2))
        for k in range(co.shape[1]):
            if co[i,k]:
                for j in range(3):
                    b[j,0]=down(b[j,0]+down(co[i,k]*sc[k,j,0]))
                    b[j,1]=up(b[j,1]+up(co[i,k]*sc[k,j,1]))
        f1=phi(table,kind,1,b[0,1],False)
        f2=phi(table,kind,1,b[0,0],True)
        d1,d2=mul(-f2,-f1,b[1,0],b[1,1])
        lower=0. if b[1,0]<=0<=b[1,1] else down(min(b[1,0]**2,b[1,1]**2))
        upper=up(max(b[1,0]**2,b[1,1]**2))
        lo=down(down(phi(table,kind,2,b[0,1],False)*lower)-up(f2*b[2,1]))
        hi=up(up(phi(table,kind,2,b[0,0],True)*upper)-down(f1*b[2,0]))
        acc[0]=down(acc[0]+down(wt[i]*d1))
        acc[1]=up(acc[1]+up(wt[i]*d2))
        acc[2]=down(acc[2]+down(wt[i]*lo))
        acc[3]=up(acc[3]+up(wt[i]*hi))
    return acc

if __name__=='__main__':
    make_table()

@njit(cache=True)
def sum_scalar(table,kind,norm,wt,slo,shi):
    lo,hi=0.,0.
    for i in range(len(norm)):
        a=down(down(norm[i])*slo)
        b=up(up(norm[i])*shi)
        lo=down(lo+down(wt[i]*phi(table,kind,0,b,False)))
        hi=up(hi+up(wt[i]*phi(table,kind,0,a,True)))
    return lo,hi
