# First-order (small eps) prediction of the pair shapes from the hand-derived mode equations; compare with match_solver output.
import numpy as np, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from firstorder import Ball, cm, cp
from mpmath import mp, mpf, log, euler, pi, lu_solve, matrix
def driving(d,eps,A):
    # coefficients P_n (of rho^n Y_n) in E0 and E1 produced by the incident wave, orders n>=2, leading order in eps
    e=mpf(eps)
    if d==2: re,im=-A-log(e/2)-euler,pi/2                      # beta
    else: re,im=mpf(1),-e*A
    c=im/(e*re)                                                 # E1 = sin(eps x)/eps + c cos(eps x) + ...
    if d==2: x2,x3=mpf(1)/4,mpf(1)/8                            # x^2 -> rho^2 (2 x2 cos2t)+..., x^3 -> rho^3(2 x3 cos 3t): coefficient f_n with f=f0+2 sum f_n cos
    else: x2,x3=mpf(2)/3,mpf(2)/5
    P0={2:-re*e**2/2*x2}; P1={2:-c*e**2/2*x2,3:-e**2/6*x3}
    if d==2: P0={2:-re*e**2/2*x2,3:im*e**3/6*x3}
    return P0,P1
def predict(d,radii,lam,eps,N=40):
    B=[Ball(d,r,lam) for r in radii]; A=B[0].A(); P0,P1=driving(d,eps,A); out={}
    for par in (1,0):                                           # odd / even orders of the shapes, orders >=2 only; order 0/1 pinned separately
        ns=[n for n in range(2,N) if n%2==par]; m=len(ns); k=2
        # unknowns: h_{1,n},h_{2,n}; equations: E0(n): Q equal;  E1(n+1): Q equal, closed at n=N by dropping the last neighbour. For the lowest equation E1(n0-1) uses order n0-2 (0 or 1).
        yield par,ns,B,P0,P1
def solve(d,radii,lam,eps,N=40,h10=0):
    B=[Ball(d,r,lam) for r in radii]; A=B[0].A(); P0,P1=driving(d,eps,A); r=B[0].s; res={}
    for par in (0,1):
        ns=[n for n in range(par,N) if n%2==par]; idx={}; 
        for n in ns: idx[(0,n)]=len(idx); idx[(1,n)]=len(idx)
        rows=[];rhs=[]
        def add(row,b,sc): rows.append({k:v/sc for k,v in row.items()}); rhs.append(b/sc)
        for n in ns:                                            # E0(n)
            if n<2: continue
            b=P0.get(n,mpf(0))*(B[1].D(n)-B[0].D(n)); add({(0,n):B[0].G(n),(1,n):-B[1].G(n)},b,abs(B[0].G(n)))
        for n in range(2 if par else 3,N):                      # E1(n) couples n-1,n+1
            if (n-1)%2!=par: continue
            b=P1.get(n,mpf(0))*(B[1].D(n)-B[0].D(n)); row={}
            for j,sg in ((0,1),(1,-1)):
                row[(j,n-1)]=sg*cm(d,n)*B[j].Km(n)
                if n+1<N: row[(j,n+1)]=sg*cp(d,n)*B[j].Kp(n)
            add(row,b,abs(B[0].Km(n)))
        res[par]=(ns,idx,rows,rhs)
    return res,B,P0,P1
