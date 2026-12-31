"""Referee D: which power governs the defect in num/duality_defect.py for alpha=1/6?
Test family there: both graphs have slope -s1 at 0, s1=0.3 delta^(1/4).  D_21=1-s1(X-X')+..., D_12=-1-s1(X-X')+... : first order in s1.
Predicted first-order part of dP/dtau:  L(s1) = -sum_{i!=k} s_k th_k int int psi_i'(X) dY K(X-X',D0_ik) (-s1)(X-X') W_k(X') dX dX'   (Lambda_i gets no first-order term, by oddness)."""
import sys, importlib.util, numpy as np
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location('dd','num/duality_defect.py'); dd=importlib.util.module_from_spec(spec); spec.loader.exec_module(dd)
def defect(al,th,deltas,slope):          # same as dd.run, slope(d) = common slope at the centre
    p,q,a,ks=dd.symb(al); w=.6; xi,xw=dd.nodes(np.linspace(ks*(1-w),ks*(1+w),33)); s=(xi-ks)/(w*ks); chi=np.exp(1-1/(1-s**2))
    psi0=np.array([(1.0+.3j)*chi*np.exp(.4j*xi),(.7-.5j)*chi*np.exp(-.3j*xi)])
    A=np.array([[th[0]*p(xi),-th[1]*q(xi)],[th[0]*q(xi),-th[1]*p(xi)+(th[0]+th[1])*a]]); M=A.transpose(1,0,2)
    dpsi=-1j*xi*np.einsum('ikx,kx->ix',M,psi0)
    ev=lambda X,h,m:(np.exp(1j*np.outer(X,xi))@(xw*h*(1j*xi)**m)).real/np.pi
    XM=260/(w*ks); st=2.5/ks; wide=np.arange(1,XM+st,st); X,wX=dd.nodes(np.concatenate((-wide[::-1],[-.75,-.5,-.25,0,.25,.5,.75],wide)))
    P=[ev(X,psi0[i],2) for i in (0,1)]; T=[ev(X,dpsi[i],0) for i in (0,1)]; out=[]
    for d in deltas:
        x=d*X; W=[np.sqrt(d)*(.6-1.8*x)+np.array([dd.bmp(0,2,t,dd.C) for t in X]), np.sqrt(d)*(2.2-1.8*x)+np.array([dd.bmp(1,2,t,dd.C) for t in X])]
        s1=slope(d); V=dd.velocity(X,d,al,np.array(th),dd.C,dd.gl,dd.gw,s1); R=dd.velocity(np.array([0.,-60.,60.]),d,al,np.array(th),dd.C,dd.gl,dd.gw,s1)
        V=V-R[:,:1]-(R[:,2]-R[:,1])[:,None]/120.*X
        out.append(sum(np.sum(wX*W[i]*T[i]) for i in (0,1))+sum(np.sum(wX*P[i]*V[i]) for i in (0,1)))
    # first-order coefficient (per unit s1)
    Y,wY=dd.nodes(np.linspace(-1,1,25)); c=0.
    for i,k in ((0,1),(1,0)):
        sg=(-1.,1.)[k]; D0=1. if i==1 else -1.
        Wk=np.array([dd.bmp(k,2,t,dd.C) for t in Y]); p1=ev(X,psi0[i],1)
        Z=X[:,None]-Y[None,:]; G=-2*al*D0*(Z*Z+1)**(-al-1)*(-1.)*Z
        c+=-sg*th[k]*np.einsum('x,xy,y->',wX*p1,G,wY*Wk)
    return np.array(out),c
if __name__=='__main__':
    D=[1e-3,1e-4,1e-5,1e-6,1e-7,1e-8]
    for al,th in ((1/6,(1.,1.)),(1/6,(1.,2.)),(1/6,(1.,-1.)),(.1,(1.,1.))):
        o1,c=defect(al,th,D,lambda d:.3*d**.25); o0,_=defect(al,th,D,lambda d:0.)
        ex=lambda o:' '.join(f'{np.log(abs(o[j-1]/o[j]))/np.log(D[j-1]/D[j]):+.2f}' for j in range(1,len(D)))
        print(f'alpha={al:.4f} th={th} 2alpha={2*al:.3f}  coefficient of s1: {c:+.5f}')
        print('   slope .3 d^(1/4):',' '.join(f'{x:+.2e}' for x in o1),'| exponents',ex(o1))
        print('   slope 0         :',' '.join(f'{x:+.2e}' for x in o0),'| exponents',ex(o0))
        print('   difference/(c s1):',' '.join(f'{(x-y)/(c*.3*d**.25):+.4f}' for x,y,d in zip(o1,o0,D)),flush=True)
