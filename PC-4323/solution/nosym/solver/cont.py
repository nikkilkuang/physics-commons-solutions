"""Pseudo-arclength continuation of one-U(1) branches from (a*,xi_c) towards xi=1.  Fast version: batched complex-step Jacobian, chord iterations.
usage: cont.py q p K a* xi_c ds nsteps tag [restart.npz]      K-vector = p d1+q d2 , modes (m,n)=j(q,-p)"""
import os,sys,time
import numpy as np
from u1solver import *
def fast_jac(S,j,ref,xi,e=1.0):
    P=[(i,k) for i in range(10) for k in range(13) if not (i>=7 and k>3)]
    N=S.N; nb=len(P); h=1e-30; dE=np.empty((nb,10,N)); B=18
    for s in range(0,nb,B):
        ch=P[s:s+B]; jc=np.tile(j[:,:,None,:],(1,1,len(ch),1)).astype(complex)
        for r,(i,k) in enumerate(ch): jc[i,k,r]+=1j*h
        rr=tuple(np.tile(x[...,None,:],(1,)*(x.ndim-1)+(len(ch),1)).reshape(x.shape[:-1]+(-1,)) for x in ref)
        dE[s:s+B]=np.moveaxis(residual(jc.reshape(10,13,-1),rr,xi,e).imag.reshape(10,len(ch),N)/h,1,0)
    m=S.maps(); T=S.tab; J=np.zeros((S.n,S.n))
    dc={f:np.zeros((10,N,S.off[f][1]-S.off[f][0])) for f in FIELDS}
    for r,(i,k) in enumerate(P):
        for b,Bm in m[S.REAL[i]]: dc[b]+=dE[r][:,:,None]*Bm[k][None]
    for b in FIELDS:
        a0,z0=S.off[b]; E=dc[b]
        cx={'Gam':E[6],'g33':E[5],'gp':(E[0]+E[3])/2,'A3':E[9],'g3W':E[2]-1j*E[4],'gWW':E[0]-E[3]-2j*E[1],'AW':E[7]-1j*E[8]}
        for f in FIELDS:
            a,z=S.off[f]; t=T[CH[f]][0]; J[a:z,a0:z0]=(t.real.T*S.w)@cx[f].real+((t.imag.T*S.w)@cx[f].imag if np.iscomplexobj(cx[f]) else 0)
    return J
def res(S,u,ref,xi): return project_res(S,residual(S.jet(u),ref,xi))
def newton(S,u,xi,ref,row,val,wx=1.0,it=14,tol=1e-11):
    """row=(tu,tx): tu.u+tx*xi=val ; chord Newton with refactorisation when convergence is slow"""
    M=None; last=np.inf
    for k in range(it):
        r=res(S,u,ref,xi); b=-np.r_[r,row[0]@u+row[1]*xi-val]; nb=np.linalg.norm(b)
        if nb<tol: return u,xi,nb,True,k
        if M is None or nb>0.15*last:
            h=1e-6; rx=(res(S,u,ref,xi+h)-res(S,u,ref,xi-h))/(2*h); A=np.zeros((S.n+1,S.n+1)); A[:-1,:-1]=fast_jac(S,S.jet(u),ref,xi); A[:-1,-1]=rx; A[-1,:-1]=row[0]; A[-1,-1]=row[1]
            M=np.linalg.inv(A)
        last=nb; d=M@b; nd=np.linalg.norm(d); st=min(1,1.5/nd); u=u+st*d[:-1]; xi=xi+st*d[-1]
        if not np.isfinite(nd) or abs(xi)>5: break
    r=res(S,u,ref,xi); nb=np.linalg.norm(r); return u,xi,nb,nb<1e-9,k
def info(S,u,ref,xi):
    R,X,g,uu=residual(S.jet(u),ref,xi,parts=True); j=S.jet(u); G=j[0,0]; xn=np.sqrt(np.einsum('aN,bN,abN->N',X,X,g)).max()
    tail=max(abs(u[S.off[f][0]+i]) for f in FIELDS for i,(m,n,l) in enumerate(S.modes[f]) if abs(m)+abs(n)+2*l>=S.K-1)
    return 'maxres %.1e tail %.1e DeT %.1e Gam[%.3f,%.3f] |A|^2max %.3f'%(abs(R).max(),tail,xn,G.min(),G.max(),uu.max())
def start(q,p,K,a,xc):
    S=Sector(p,q,K); u0=S.project_fields(family_vals(S,a*a,1/a**2)); ref=refconn(S,u0); J=fast_jac(S,S.jet(u0),ref,xc); idx=[]
    for f in ('A3','AW'):
        s,z=S.off[f]; c=CH[f]; idx+=[s+i for i,(m,n,l) in enumerate(S.modes[f]) if m!=-c]
    idx=np.array(idx); U,s,Vt=np.linalg.svd(J[np.ix_(idx,idx)]); phi=np.zeros(S.n); phi[idx]=Vt[-1]; return S,u0,ref,phi
XM,XL,TM=float(os.environ.get("XM","1.03")),float(os.environ.get("XL","0.3")),float(os.environ.get("TM","45"))
if __name__=="__main__":
    q,p,K=map(int,sys.argv[1:4]); a,xc,ds=map(float,sys.argv[4:7]); ns=int(sys.argv[7]); tag=sys.argv[8]; t0=time.time()
    S,u0,ref,phi=start(q,p,K,a,xc); print(tag,'n',S.n,'N',S.N,'start %.1fs'%(time.time()-t0)); wx=3.0   # xi is weighted by wx in the arclength
    if len(sys.argv)>9:
        z=np.load(sys.argv[9]); u,xi,tu,tx=z['u'],float(z['xi']),z['tu'],float(z['tx'])
    else: u,xi,tu,tx=u0,xc,phi,0.0
    for k in range(ns):
        ug,xg=u+ds*tu,xi+ds*tx/wx**2*1.0
        un,xn,nb,ok,it=newton(S,ug,xg,ref,(tu,tx),tu@u+tx*xi+ds)
        if not ok:
            ds*=.5; print(tag,'step halved',ds,'|r| %.1e'%nb); 
            if abs(ds)<0.02: break
            continue
        du,dx=un-u,xn-xi; nn=np.sqrt(du@du+wx**2*dx*dx); u,xi=un,xn; tu,tx=du/nn,wx**2*dx/nn
        print(tag,'%2d amp %.3f xi %.6f it %d '%(k+1,phi@(u-u0),xi,it),info(S,u,ref,xi),'t=%.0f'%(time.time()-t0)); sys.stdout.flush()
        np.savez('co_%s.npz'%tag,u=u,xi=xi,tu=tu,tx=tx,a=a,K=K,p=p,q=q)
        if xi>XM or xi<XL or time.time()-t0>TM: break
