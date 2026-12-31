#!/usr/bin/env python3
"""Numerical support (not part of the proof) for Propositions 2 and 3: points of T' near T for a field with terms of higher degree.
Start: double eye beta_T(d) of check_double_eye.py plus the change of a Darboux field when its second parabola is tilted;
Newton (minimal norm) for the nine gaps.  Prints the six saddle exponents and the limits (3.2) with the residues at p,q of the double eye.
Stops with an error if the nine gaps are not <3e-12 or the exponents are not within 0.5*eps of the limits.
Usage: python3 check_triangles.py [d]        (about 20 s; 16 processes)"""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v]='1'
import sys, numpy as np, multiprocessing as mp
from check_double_eye import *
EDG=[('S1','M'),('S1',"I'"),('S2',"I'"),('M','I'),("I'",'I'),("I'","M'"),('I','S1'),('I','S2'),("M'",'S2')]
def darboux(eps):
    """field with invariant parabolas Y=c_i Z (i=1,3), Y=c_2 Z+eps(2X-1), residues l; returns beta and the parabolas"""
    PP={};QQ={}; g=[np.poly1d([1,-1,0])*float(ci) for ci in c]; g[1]=g[1]+np.poly1d([2*eps,-eps])
    def add(D,pol,b,co):
        for a,v in enumerate(pol.c[::-1]): D[(a,b)]=D.get((a,b),0)+co*v
    for i in range(3):
        j,k=oth(i)
        for b,pol in ((2,np.poly1d([1.])),(1,(g[j]+g[k])*(-1.)),(0,g[j]*g[k])): add(PP,pol,b,l[i]); add(QQ,pol*g[i].deriv(),b,l[i])
    return np.array([PP.get(m,0) for m in MX]+[QQ.get(m,0) for m in MY]),g
def verts(g):
    R={}
    for i,j in ((0,1),(0,2),(1,2)): R[(i,j)]=[(x,g[i](x)) for x in np.sort(np.roots((g[i]-g[j]).c).real)]
    return {'M':R[(0,1)][0],'S1':R[(0,2)][0],'I':R[(1,2)][0],"I'":R[(0,1)][1],'S2':R[(0,2)][1],"M'":R[(1,2)][1]}
# vectorised evaluation: exponents fixed, coefficient matrices (cases x terms)
EXP=sorted(set(P0)|set(Q0)|set(MX)|set(MY)|set(R1[0])|set(R1[1])|set(R2[0])|set(R2[1]))
EA=np.array([e[0] for e in EXP]); EB=np.array([e[1] for e in EXP]); amax,bmax=EA.max(),EB.max()
def coefs(B,d):
    CP=np.zeros((len(B),len(EXP)));CQ=CP.copy()
    for n,b in enumerate(B):
        P,Q=field(b,d)
        for k,e in enumerate(EXP): CP[n,k]=P.get(e,0); CQ[n,k]=Q.get(e,0)
    return CP,CQ
def mon(x,y,dx=0,dy=0):
    px=np.vander(x,amax+1,increasing=True); py=np.vander(y,bmax+1,increasing=True)
    fx=np.where(EA>=dx,EA if dx else 1,0); fy=np.where(EB>=dy,EB if dy else 1,0)
    return px[:,np.maximum(EA-dx,0)]*fx*py[:,np.maximum(EB-dy,0)]*fy
def F2(CP,CQ,x,y):
    m=mon(x,y); return (CP*m).sum(1),(CQ*m).sum(1)
def saddle(CP,CQ,x0,y0):
    x=np.full(len(CP),x0);y=np.full(len(CP),y0)
    for _ in range(30):
        a,b=F2(CP,CQ,x,y); mx=mon(x,y,1,0);my=mon(x,y,0,1); A,B_,C_,D_=(CP*mx).sum(1),(CP*my).sum(1),(CQ*mx).sum(1),(CQ*my).sum(1); det=A*D_-B_*C_
        sx=-(D_*a-B_*b)/det; sy=-(-C_*a+A*b)/det; x=x+sx;y=y+sy
        if max(abs(sx).max(),abs(sy).max())<1e-15: break
    T=A+D_; R=np.sqrt(T*T/4-det); assert np.all(det<0); return x,y,A,B_,C_,D_,T/2-R,T/2+R
def half(arg):
    B,d,V,e,side=arg; CP,CQ=coefs(B,d); a,b=EDG[e]; sa=saddle(CP,CQ,*V[a]); sb=saddle(CP,CQ,*V[b]); xm=(sa[0]+sb[0])/2
    x,y,A,B_,C_,D_,mm,mp_=(sa if side==0 else sb); mu=mp_ if side==0 else mm; m=(mu-A)/B_; h=1e-3*(xm-x)
    q=np.zeros(len(B))                                   # quadratic coefficient of the separatrix, linear equation solved by two evaluations
    def r(q): P,Q=F2(CP,CQ,x+h,y+m*h+q*h*h); return Q/P-(m+2*q*h)
    r0=r(q); r1=r(q+1.); q=-r0/(r1-r0)
    X0=x+h; W=xm-X0
    f=lambda s,Y: (lambda PQ: PQ[1]/PQ[0]*W)(F2(CP,CQ,X0+s*W,Y))
    # start 1e-3 of the way; the error O(h^3) of the start decays along the separatrix
    return solve_ivp(f,(0,1),y+m*h+q*h*h,rtol=1e-11,atol=1e-14,method='DOP853').y[:,-1]
def gaps(pool,B,d,V):
    r=pool.map(half,[(B,d,V,e,s) for e in range(9) for s in (0,1)],chunksize=1); return np.array([r[2*e]-r[2*e+1] for e in range(9)])
if __name__=='__main__':
    d=float(sys.argv[1]) if len(sys.argv)>1 else 0.05; pool=mp.Pool(16)
    bT=solve_T(d)[0]
    P,Q=field(bT,d); _,lp=invdirs(P,Q,0.); _,lq=invdirs(P,Q,1.); lp=lp[::-1]; names=['M','S1','I',"I'",'S2',"M'"]
    pred={'I':lp[1]/lp[2],'S1':lp[2]/lp[0],'M':lp[0]/lp[1],"I'":lq[0]/lq[1],'S2':lq[2]/lq[0],"M'":lq[1]/lq[2]}
    rat=lambda L_: np.log(L_['S2']*L_['S1']*L_['M'])/-np.log(L_['S2']*L_['S1']*L_["M'"])
    print('d =',d,'  l^p/l_2 =',lp/lp[1],'  l^q/l_2 =',lq/lq[1]); b0,_=darboux(0.)
    for eps in (0.04,0.02,0.01):
        b1,g=darboux(eps); V=verts(g); assert V['M'][0]<V['S1'][0]<V['I'][0]<V["I'"][0]<V['S2'][0]<V["M'"][0]
        beta=bT+(b1-b0); J=None; hist=[]
        for it in range(12):
            if J is None or it==2:
                hh=1e-6*eps; B=np.vstack([beta]+[beta+hh*e for e in np.eye(15)]+[beta-hh*e for e in np.eye(15)]); g_=gaps(pool,B,d,V); F=g_[:,0]; J=(g_[:,1:16]-g_[:,16:])/(2*hh)
            else: F=gaps(pool,beta[None],d,V)[:,0]
            hist.append(abs(F).max())
            if hist[-1]<3e-12: break
            beta=beta+np.linalg.lstsq(J,-F,rcond=1e-12)[0]
        CP,CQ=coefs(beta[None],d); lam={}
        for v in names: s=saddle(CP,CQ,*V[v]); lam[v]=float(-s[6][0]/s[7][0])
        assert hist[-1]<3e-12 and max(abs(lam[v]-pred[v]) for v in names)<.5*eps
        print('eps=%.3f  max gap %.0e->%.0e  '%(eps,hist[0],hist[-1])+'  '.join('%s %.4f'%(v,lam[v]) for v in names)+'   ratio %.4f   singular values of the 9x15 gap matrix: %.1e ... %.1e'%(rat(lam),*np.linalg.svd(J)[1][[0,8]]),flush=True)
    print('limits (3.2), eps->0:           '+'  '.join('%s %.4f'%(v,pred[v]) for v in names)+'   ratio %.4f ;  d->0: ratio %.4f'%(rat(pred),np.log(l[2]**2/(l[0]*l[1]))/np.log(l[0]**2/(l[1]*l[2])))); print('PASS')
