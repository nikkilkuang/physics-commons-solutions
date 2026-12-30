import numpy as np, math, sys
from glue import *
def J1(gl,nr=40,nt=20,nphi=40,parts=False):
    a=0; om,W=sphere_quad(nt,nphi,gl.P[a]); bD=gl.beta*gl.D
    edges=[gl.r1]+[gl.r1*(1+k/6) for k in range(1,7)]
    lo=2*gl.r1; hi=bD/2
    if hi>lo:
        k=max(1,int(math.ceil(math.log(hi/lo)/math.log(2)))); edges+=[lo*(hi/lo)**(j/k) for j in range(1,k+1)]
    edges+=[bD*(0.5+0.5*j/6) for j in range(1,7)]
    g,w=np.polynomial.legendre.leggauss(nr if nr<30 else nr//2); tot=0; ann=0; mx=0
    for l,h in zip(edges[:-1],edges[1:]):
        for gg,ww in zip(g,w):
            rh=(l+h)/2+(h-l)/2*gg; x=gl.q[a][:,None]+rh*om
            N,u=gl.metric(x); E=Efield(N,u)
            X=coords(x); Ni,ui,rho,z=gl.inner(X,a)
            zp=z[0]*gl.P[a,0]+z[1]*gl.P[a,1]+z[2]*gl.P[a,2]
            ph=gl.A*zp*(1+(gl.mu**2/4)*(rho*rho).inv())
            T=hess(Ni,ui,ph)
            eta=chi012(np.array([2*rh/bD]))[0][0]
            val=(W*inner_prod(N,u,E,T)*N.v*u.v**6).sum()*rh**2*ww*(h-l)/2*eta
            tot+=val
            if h<=2*gl.r1*(1+1e-12): ann+=val
    return tot,ann
if __name__=='__main__':
    C=configs()
    print('config      m      s   smallness  J1/(16 pi B M*)    -gamma/A       D(s-s^-2)     (J1-lead)/m^{3/2}  outside-annulus/m^{3/2}')
    for name in ['3-gon','4-gon','5-gon','tetra','octa','cube','icosa','dodeca']:
        for m in ([1e-9,1e-10,1e-12] if name in('3-gon','4-gon','tetra','octa') else [1e-10,1e-12]):
            for s in (0.5,0.8,1.0,1.3,2.0):
                gl=Glue(C[name],m,s); j,an=J1(gl); lead=-16*math.pi*gl.B*gl.Ms*gl.gamma/gl.A
                print('%-7s %.0e %.2f %s %+.8e %+.8e %+.8e %+.4f %+.4f'%(name,m,s,''.join('y' if q else 'n' for q in gl.smallness()),j/(16*math.pi*gl.B*gl.Ms),-gl.gamma/gl.A,gl.D*(s-s**-2),(j-lead)/m**1.5,(j-an)/m**1.5),flush=True)
