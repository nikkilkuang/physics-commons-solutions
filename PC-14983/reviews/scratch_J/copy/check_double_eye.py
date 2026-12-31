#!/usr/bin/env python3
"""Numerical support (not part of the proof) for Propositions 1-3 in the presence of terms of higher degree.
Rescaled field: u_d = v* + sum_{15 monomials of degree<=2} beta_k N_k + d*R1 + d^2*R2, R1,R2 fixed fields of degree 4,5 (scale d, see (1.3)).
For several d solve for beta: zero 1-jets at p=(0,0), q=(1,0) and three connections (Delta=0). Reports |e|/d and the residues at p,q; stops with an error if
the iteration has not converged. (The splitting of p and q into triangles of saddles is in check_triangles.py.)
Usage: python3 check_double_eye.py    (about one minute)"""
import numpy as np, sys, os
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
c=np.array([-1.0,0.3,1.4]); l=np.array([float(v) for v in os.environ.get('RESIDUES','3,1,4').split(',')]); L=l.sum()
MX=[(0,0),(1,0),(2,0),(3,0),(0,1),(1,1)]; MY=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
def oth(i): return [j for j in range(3) if j!=i]
G=np.poly1d([0.]); H=np.poly1d([0.])
for i in range(3):
    j,k=oth(i); q=np.poly1d([1,-c[j]])*np.poly1d([1,-c[k]]); G=G+l[i]*q; H=H+2*c[i]*l[i]*q
# dictionaries (a,b)->coefficient
P0={(4,0):G[0],(2,1):G[1],(0,2):G[2]}; Q0={(5,0):H[0],(3,1):H[1],(1,2):H[2]}
R1=({(5,0):.7,(3,1):-1.1,(1,2):.9},{(6,0):-.8,(4,1):.6,(2,2):1.2,(0,3):-.7})   # degree 4
R2=({(6,0):-.5,(0,3):.8,(2,2):.4},{(7,0):.9,(1,3):-.6,(3,2):.5})               # degree 5
def field(beta,d):
    P=dict(P0);Q=dict(Q0)
    for m,b in zip(MX,beta[:6]): P[m]=P.get(m,0)+b
    for m,b in zip(MY,beta[6:]): Q[m]=Q.get(m,0)+b
    for f,R in ((d,R1),(d*d,R2)):
        for m,b in R[0].items(): P[m]=P.get(m,0)+f*b
        for m,b in R[1].items(): Q[m]=Q.get(m,0)+f*b
    return P,Q
def ev(P,x,y,dx=0,dy=0):
    s=0.
    for (a,b),co in P.items():
        if a<dx or b<dy: continue
        f=co
        for k in range(dx): f*=a-k
        for k in range(dy): f*=b-k
        s=s+f*x**(a-dx)*y**(b-dy)
    return s
def jets(beta,d):
    P,Q=field(beta,d); return np.array([ev(A,x0,0.,i,j) for A in (P,Q) for x0 in (0.,1.) for i,j in ((0,0),(1,0),(0,1))])
# 12 jet conditions are affine in beta; parametrise solutions by three free coordinates
A=np.array([jets(np.eye(15)[k],0)-jets(np.zeros(15),0) for k in range(15)]).T
Nul=np.linalg.svd(A)[2][12:].T
def quadform(P,Q,x0): return [[ev(F,x0,0.,2,0)/2,ev(F,x0,0.,1,1),ev(F,x0,0.,0,2)/2] for F in (P,Q)]
def invdirs(P,Q,x0):      # slopes of the invariant lines and residues of the quadratic part at (x0,0)
    (a,b,g),(a2,b2,g2)=quadform(P,Q,x0)
    r=np.roots([-g,g2-b,b2-a,a2]); assert np.all(abs(r.imag)<1e-9); r=np.sort(r.real)
    # Qbar = sum l_i prod_{j!=i}(y-r_j x) * (1, r_i)
    M=np.array([[1.,1,1],[-(r[1]+r[2]),-(r[0]+r[2]),-(r[0]+r[1])],[r[1]*r[2],r[0]*r[2],r[0]*r[1]]]); res=np.linalg.solve(M,[g,b,a]); return r,res
def Delta(beta,d):
    P,Q=field(beta,d); out=[]
    rp,_=invdirs(P,Q,0.); rq,_=invdirs(P,Q,1.); rp=rp[::-1]          # slope at p = -c_i , at q = +c_i : order by i=1,2,3
    f=lambda x,y: ev(Q,x,y[0])/ev(P,x,y[0])
    for i in range(3):
        v=[]
        for x0,s,sl in ((0.,1,rp[i]),(1.,-1,rq[i])):
            h=2e-3
            # second order start: y=sl*t+k t^2 along the separatrix, k from the cubic terms (one fixed-point step)
            def g(k,h=h): t=s*h; y=sl*t+k*t*t; return ev(Q,x0+t,y)/ev(P,x0+t,y)-(sl+2*k*t)
            k=brentq(g,-50,50); 
            r=solve_ivp(f,(x0+s*h,.5),[sl*s*h+k*h*h],rtol=1e-12,atol=1e-15,method='DOP853'); v.append(r.y[0,-1])
        out.append(v[0]-v[1])
    return np.array(out)
def solve_T(d,s0=np.zeros(3)):
    beta0=np.linalg.lstsq(A,-jets(np.zeros(15),d),rcond=None)[0]
    def B(s): return beta0+Nul@s
    if not s0.any():    # start from the limit field sum l_i prod (Y-c_j Z) J grad(Y-c_i Z)
        lim=np.zeros(15); Z=np.poly1d([1,-1,0]); PP={};QQ={}
        def add(D,pol,b,co):
            for a,v in enumerate(pol.c[::-1]): D[(a,b)]=D.get((a,b),0)+co*v
        for i in range(3):
            j,k=oth(i)
            for b,pol in ((2,np.poly1d([1.])),(1,Z*float(-(c[j]+c[k]))),(0,Z*Z*float(c[j]*c[k]))):
                add(PP,pol,b,l[i]); add(QQ,pol*np.poly1d([2,-1])*float(c[i]),b,l[i])
        for k,m in enumerate(MX): lim[k]=PP.get(m,0)
        for k,m in enumerate(MY): lim[6+k]=QQ.get(m,0)
        s0=Nul.T@(lim-beta0)
    s=s0.copy()
    for it in range(12):
        D0=Delta(B(s),d); J=np.array([(Delta(B(s+1e-5*e),d)-Delta(B(s-1e-5*e),d))/2e-5 for e in np.eye(3)]).T
        ds=np.linalg.solve(J,-D0); s=s+ds
        if abs(ds).max()<1e-11: break
    return B(s),np.linalg.svd(J)[1],abs(Delta(B(s),d)).max()
if __name__=='__main__':
    print('l =',l,' c =',c); print('double eye with terms of higher degree (scale d)')
    print('    d      max|Delta|   sing.values of dDelta     max|e|/d    residues at p /l_2      residues at q /l_2')
    for d in (0.0,0.02,0.05,0.1):
        b,sv,rs=solve_T(d); P,Q=field(b,d)
        # contact coefficients e_i on Y=c_i Z at X->0 : S_e(c_i)+c_i G(c_i), S from the quadratic part at p
        (a,bb,g),(a2,b2,g2)=quadform(P,Q,0.)      # Q quad part: X^2 s2 - X Y s1 + s0 Y^2 with Z=-X
        e=np.array([a2-b2*ci+g2*ci*ci+ci*G(ci) for ci in c])
        rp,lp=invdirs(P,Q,0.); rq,lq=invdirs(P,Q,1.); lp=lp[::-1]
        print('  %.3f   %.1e    %s   %s   %s   %s'%(d,rs,np.array2string(sv,precision=3),('%.3f'%(abs(e).max()/d)) if d else '  -  ',np.array2string(lp/lp[1],precision=5),np.array2string(lq/lq[1],precision=5)),flush=True)
        assert rs<1e-12 and (d==0 or .88<abs(e).max()/d<1.06) and np.allclose(lp/lp[1],l/l[1],atol=8*d) and np.allclose(lq/lq[1],l/l[1],atol=8*d)
    print('PASS')
