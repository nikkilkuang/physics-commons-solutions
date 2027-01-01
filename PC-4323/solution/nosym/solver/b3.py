"""Full 3D solver: fields = K-invariant part + sum_{s=1..Smax} (charge s*j part + c.c.), K=n d1+d2.  Equations: Einstein-DeTurck + (1.8) + (1.7) with coupling xi (u1solver.residual), pointwise on the slice x psi-grid.
In the K-rotated frame the component of charge s*j at angle psi is exp(i s j psi) times its value on the slice."""
import os,sys,time
os.environ.setdefault('OPENBLAS_NUM_THREADS','4')
import numpy as np, scipy.linalg as sl
from kbreak import *
from scipy.sparse.linalg import gmres, LinearOperator
class B3:
    def __init__(B,n,K,j,Sm,a,Npsi=None,Nx=None,Nt=None):
        B.n,B.K,B.j,B.Sm=n,K,j,Sm; S=B.S=Sector(n,1,K,Nx,Nt); B.Np=Npsi or 2*(2*Sm)+2; B.a=a
        B.ref=refconn(S,S.project_fields(family_vals(S,a*a,1/a**2))); B.T={}; B.off={}; B.sz={}
        for s in range(1,Sm+1):
            T,M=tables(S,j*s,K); B.T[s]=T; k=0; off={}
            for f,c in CF: off[f]=(k,k+T[c].shape[2]); k+=T[c].shape[2]
            B.off[s]=off; B.sz[s]=k
        B.st={0:0}; k=S.n
        for s in range(1,Sm+1): B.st[s]=k; k+=B.sz[s]
        B.N=k; B.psi=2*np.pi*np.arange(B.Np)/B.Np              # j*psi
        r=lambda M,ax:np.repeat(M[...,None,:],B.Np,axis=-2).reshape(M.shape[:-1]+(-1,))
        B.R3=tuple(r(x,0) for x in B.ref)
        # stacked real tables for fast evaluation: for each s and class c, T as (13*N, nc)
        B.TT={(s,c):B.T[s][c].reshape(13*S.N,-1) for s in B.T for c in B.T[s]}
    def part(B,z,s): return z[B.st[s]:(B.st[s]+(B.S.n if s==0 else B.sz[s]))]
    def jets(B,z):
        S=B.S; j0=S.jet(B.part(z,0).real); 
        if np.iscomplexobj(z): j0=j0+1j*S.jet(B.part(z,0).imag)
        out=np.repeat(j0[:,:,None,:],B.Np,axis=2)
        for s in range(1,B.Sm+1):
            v=B.part(z,s)
            def jv(v):
                F={}
                for f,c in CF: a,b=B.off[s][f]; F[f]=(B.TT[s,c]@v[a:b]).reshape(13,S.N)
                return np.array([sum(co*F[b] for b,co in COMB[rf]) for rf in REAL])
            ph=np.exp(1j*s*B.psi)
            J=jv(v.real); out=out+2*(J[:,:,None,:]*ph[None,None,:,None]).real
            if np.iscomplexobj(z): J=jv(v.imag); out=out+2j*(J[:,:,None,:]*ph[None,None,:,None]).real
        return out
    def project(B,R):
        """R (10,Np,N) real -> Galerkin coefficients"""
        S=B.S; r=np.zeros(B.N); r[:S.n]=project_res(S,R.mean(axis=1))
        for s in range(1,B.Sm+1):
            Rs=np.einsum('kpN,p->kN',R,np.exp(-1j*s*B.psi))/B.Np; cx=outcx(Rs)
            for f,c in CF: a,b=B.off[s][f]; r[B.st[s]+a:B.st[s]+b]=np.real(np.conj(B.T[s][c][0]).T@(S.w*cx[f]))
        return r
    def F(B,z,xi,full=False):
        J=B.jets(z); R=residual(J.reshape(10,13,-1),B.R3,xi).reshape(10,B.Np,-1); r=B.project(R); return (r,R) if full else r
    def lin(B,z,xi):
        """returns the function dz -> DF dz (complex step)"""
        J=B.jets(z)
        def f(dz):
            h=1e-30; R=residual((J+1j*h*B.jets(dz)).reshape(10,13,-1),B.R3,xi).imag/h; return B.project(R.reshape(10,B.Np,-1))
        return f
    def precond(B,u0,xi):
        S=B.S; jb=S.jet(u0); PE=pointwise(S,jb,B.ref,xi); B.LU={0:sl.lu_factor(fast_jac(S,jb,B.ref,xi))}; B.Lm={}
        for s in range(1,B.Sm+1): L,_=Lmat(S,PE,B.T[s]); B.Lm[s]=L.real; B.LU[s]=sl.lu_factor(L.real)
    def psolve(B,r):
        out=np.empty_like(r)
        for s in range(0,B.Sm+1): a=B.st[s]; b=a+(B.S.n if s==0 else B.sz[s]); out[a:b]=sl.lu_solve(B.LU[s],r[a:b])
        return out
    def newton(B,z,xi,row,val,free_xi=True,tol=1e-10,it=12,verbose=False,rtol=1e-3,maxgm=60):
        """solve F(z,xi)=0, row.z=val for (z,xi)"""
        for k in range(it):
            r=B.F(z,xi); g=row@z-val; nb=np.sqrt(r@r+g*g)
            if verbose: print('     newton',k,'%.2e xi %.6f'%(nb,xi)); sys.stdout.flush()
            if nb<tol: break
            h=1e-6; rx=(B.F(z,xi+h)-B.F(z,xi-h))/(2*h); D=B.lin(z,xi); N=B.N
            A=lambda y:np.append(D(y[:-1])+rx*y[-1],row@y[:-1])
            # bordered preconditioner by block elimination
            X=B.psolve(rx); d=row@X
            def P(y):
                a=B.psolve(y[:-1]); t=(row@a-y[-1])/d; return np.append(a-t*X,t)
            y,inf=gmres(LinearOperator((N+1,N+1),matvec=A),-np.append(r,g),M=LinearOperator((N+1,N+1),matvec=P),rtol=rtol,atol=0,restart=maxgm,maxiter=1); z=z+y[:-1]; xi=xi+y[-1]
        return z,xi,nb,k
    def newton_fix(B,z,xi,tol=1e-10,it=12,verbose=False,rtol=1e-3,maxgm=80):
        for k in range(it):
            r=B.F(z,xi); nb=np.linalg.norm(r)
            if verbose: print('     newton',k,'%.2e'%nb); sys.stdout.flush()
            if nb<tol: break
            D=B.lin(z,xi); y,inf=gmres(LinearOperator((B.N,B.N),matvec=D),-r,M=LinearOperator((B.N,B.N),matvec=B.psolve),rtol=rtol,atol=0,restart=maxgm,maxiter=2); z=z+y
        return z,nb,k
    def info(B,z,xi):
        S=B.S; J=B.jets(z).reshape(10,13,-1); R,X,g,uu=residual(J,B.R3,xi,parts=True); G=J[0,0]; gi,det=inv3(g); dv=np.sqrt(det)*np.tile(S.w,B.Np)/B.Np; V=dv.sum(); xn=np.sqrt(np.einsum('aN,bN,abN->N',X,X,g)).max()
        dG=J[0,1:4]; nn=[np.abs(B.part(z,s)).max() for s in range(1,B.Sm+1)]
        return dict(maxres=abs(R).max(),DeT=xn,Gmin=G.min(),Gmax=G.max(),Amax2=uu.max(),Vol=V,meanG=(G*dv).sum()/V,meanA2=(uu*dv).sum()/V,amps=nn)
