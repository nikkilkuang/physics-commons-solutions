# sup of w^{2-nu}|E|/eps_m in the annuli, and w^2|E|/(m(D+w)) outside (Lemma 5.2(b),(c),(d)); Lemma 5.1(b) remainder
import numpy as np, math
from glue import *
C=configs(); nu=-0.1
for name in ('3-gon','octa'):
    for m in (1e-9,1e-10,1e-11,1e-12,1e-13):
        out=[]
        for s in (.5,1.,2.):
            gl=Glue(C[name],m,s); om,W=sphere_quad(10,20,gl.P[0]); eps=gl.D*gl.r1**(1-nu)
            def E(rh,centre=True):
                x=(gl.q[0][:,None] if centre else 0)+rh*om; N,u=gl.metric(x); e=Efield(N,u)
                w=np.minimum(1,m+np.min([np.linalg.norm(x-q[:,None],axis=0) for q in gl.q],axis=0))
                return np.sqrt(inner_prod(N,u,e,e)),w,x
            ann=max((w**(2-nu)*e).max()/eps for rh in np.linspace(1.001,1.999,40)*gl.r1 for e,w,_ in [E(rh)])
            rad=np.exp(np.linspace(math.log(2.001*gl.r1),math.log(.99*gl.beta*gl.D),25)); o1=max((e*w**2/(m*(gl.D+w))).max() for rh in rad for e,w,_ in [E(rh)])
            o2=0; o3=0
            for rh in np.exp(np.linspace(math.log(gl.R/4),math.log(.999),60)):
                e,w,x=E(rh,False); ok=np.min([np.linalg.norm(x-q[:,None],axis=0) for q in gl.q],axis=0)>2*gl.r1
                if ok.any(): o2=max(o2,(e*w**2/(m*(gl.D+w)))[ok].max())
            # Lemma 5.1(b): e_tautau-2B^2 gamma z_par, e_ij - l1 z_par
            x=gl.q[0][:,None]+1.5*gl.r1*om; X=coords(x); No,uo=gl.outer(X); Ni,ui,rho,z=gl.inner(X,0); zp=1.5*gl.r1*(gl.P[0]@om)
            l1=-gl.A**2*(gl.R/gl.PhiR+2*gl.mu*gl.sigma/gl.R**2)
            r1=np.abs(No.v**2-Ni.v**2-2*gl.B**2*gl.gamma*zp).max()/gl.r1**2; r2=np.abs(uo.v**4-ui.v**4-l1*zp).max()/gl.r1**2
            out.append((ann,o1,o2,r1,r2))
        print(name,m,' annulus sup/eps_m, w^2|E|/(m(D+w)) near a hole, same in the rest, e\'_tt/r1^2, e\'_ij/r1^2 for s=.5,1,2:',[tuple(round(float(v),3) for v in o) for o in out],flush=True)
