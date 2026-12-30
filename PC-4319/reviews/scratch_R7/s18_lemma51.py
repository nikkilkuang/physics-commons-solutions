# Lemma 5.1(a): |d^j e| <= C D |z|^{1-j} on 4mu<=|z|<=2 beta D ; (b): |d^j e'| <= C r1^{2-j} on the annulus, j=0,1,2 ; (c) near holes
import numpy as np
from glue import *
C=configs()
for name in ('3-gon','5-gon','tetra','dodeca'):
    for m in (1e-9,1e-11,1e-13):
        A=np.zeros(3); B=np.zeros(3); C5=np.zeros(3)
        for s in (.5,1.,2.):
            gl=Glue(C[name],m,s); om,W=sphere_quad(8,16,gl.P[0]); bD=gl.beta*gl.D
            def e(rh):
                x=gl.q[0][:,None]+rh*om; X=coords(x); No,uo=gl.outer(X); Ni,ui,rho,z=gl.inner(X,0); zp=z[0]*gl.P[0,0]+z[1]*gl.P[0,1]+z[2]*gl.P[0,2]
                return No*No-Ni*Ni, uo.pw(4)-ui.pw(4), zp
            for rh in np.exp(np.linspace(np.log(4*gl.mu),np.log(2*bD),40)):
                for q in e(rh)[:2]:
                    A=np.maximum(A,[np.abs(q.v).max()/(gl.D*rh),np.abs(q.g).max()/gl.D,np.abs(q.h).max()*rh/gl.D])
            l1=-gl.A**2*(gl.R/gl.PhiR+2*gl.mu*gl.sigma/gl.R**2)
            for rh in np.linspace(1,2,9)*gl.r1:
                a,b,zp=e(rh)
                for q in (a-2*gl.B**2*gl.gamma*zp,b-l1*zp): B=np.maximum(B,[np.abs(q.v).max()/gl.r1**2,np.abs(q.g).max()/gl.r1,np.abs(q.h).max()])
            for rh in np.exp(np.linspace(np.log(4*gl.mu),np.log(bD),40)):
                x=gl.q[0][:,None]+rh*om; N,u=gl.metric(x); w=m+rh; den=m/w+(np.linalg.norm(x,axis=0)+w)**2
                for q in (N*N-1,u.pw(4)-1): C5=np.maximum(C5,[(np.abs(q.v)/den).max(),(w*np.abs(q.g).max(0)/den).max(),(w*w*np.abs(q.h).max((0,1))/den).max()])
        print('%-6s m=%.0e (a) j=0,1,2: %s  (b): %s  (c): %s'%(name,m,np.round(A,2),np.round(B,2),np.round(C5,2)),flush=True)
