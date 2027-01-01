from m4 import *
import m4, numpy as np, sys
from fractions import Fraction
from scipy.special import gammaln
L=math.log(2)
def an_table(ts,nmax):           # a_n(t) by the recurrence (n+1)a_{n+1}=2t a_n+(n-1)a_{n-1}: h=((1+v)/(1-v))^t, (1-v^2)h'=2t h
    a=np.zeros((nmax+1,len(ts))); a[0]=1; a[1]=2*ts
    sc=np.zeros((nmax+1,len(ts)))
    for n in range(1,nmax): a[n+1]=(2*ts*a[n]+(n-1)*a[n-1])/(n+1)
    return a
ts=np.concatenate([np.linspace(0.5,8,3001),np.geomspace(8,60,1500)]); nmax=1500
a=an_table(ts,nmax)
c=2.0; c1=-2*L-3*c; c0=1+3*L+9*c/4
for e in ((8,2,1),(12,2,1),(16,3,2),(20,4,4)):
    worst=(9e9,)
    neg=0
    for n in range(1,nmax+1):
        P=c*n*n*ts**2+c1*(n*n*ts+n*ts**2)+c0*(n*n+ts**2)+e[0]*n*ts+e[1]*(n+ts)+e[2]
        A=n*a[n]
        r=P-4*ts**2*np.exp(gammaln(ts/2+n)-gammaln(ts/2)-gammaln(n)-np.log(A))
        if n%2==0: r-=8*n*n*np.exp(gammaln(ts+n/2)-gammaln(ts)-gammaln(n/2)-np.log(A))
        i=r.argmin(); neg+=(r<=0).sum()
        if r[i]/n<worst[0]: worst=(r[i]/n,n,ts[i])
    print(e,"n<=%d, 1/2<=t<=60: min of R_n/(n a_n)/n = %.4f at n=%d t=%.3f ; number of non-positive values %d"%(nmax,worst[0],worst[1],worst[2],neg))
