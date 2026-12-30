"""Shared by test_charge_data.py and test_growth_maxwell.py (numerical support only): Cauchy data of actual Maxwell fields on Sigma_0, near H+.
Leaf t~* = v - r + const (x <= 1), coordinates (t~*, x, c = cos theta, phi~*).  Given eta = g(x) {et(x,c) dc + ep(x,c) dphi~*} e^{i m phi~*} with g supported in 0 <= x < 1,
the closed 2-form d eta on the leaf is the pull-back of exactly one self-dual form F = ups B_0 + phi B_1 + A B_2, phi = Psi_-/r (Section 11.4; the 2-forms B_k are those of check_I_data.py),
and dF = 0 gives the T-derivatives: T F_ij = d_i F_0j - d_j F_0i.  All derivatives are exact (sympy), no differences are taken.
slices() changes the height function of evolve.py so that its slices are t~* = v - r + const for x <= 1."""
import numpy as np, sympy as sp, evolve
def step(t):
    """smooth step, 1 for t <= 0 and 0 for t >= 1, with its first two derivatives"""
    t=np.asarray(t,float); a=(t>0)&(t<1); u=np.where(a,t,.5); q=1/u-1/(1-u); q1=-1/u**2-1/(1-u)**2; q2=2/u**3-2/(1-u)**3
    g=1/(1+np.exp(np.clip(-q,-700,700))); g1=g*(1-g)*q1; g2=g*(1-g)*((1-2*g)*q1**2+q2)
    return np.where(a,g,(t<=0)*1.0),np.where(a,g1,0.0),np.where(a,g2,0.0)
def slices():
    """h' = h'_evolve + e, e = 1+4/(1+x) for x <= 1, e = 0 for X >= 0.9.  Both limits, hence all values between them, give spacelike slices."""
    base=evolve.coefficients
    def coefficients(s,m):
        fs,sym=base(s,m)
        def parts(X):
            X=np.asarray(X,float); g,g1,_=step((X-.5)/.4); e=g*(1+4*(1-X)); e1=g1/.4*(1+4*(1-X))-4*g; ok=X<.9; x=np.where(ok,X/np.where(ok,1-X,1),0.); D=x*x; r=1+x
            return ok,e,e1,x,D,r,(1-X)**2,2+2*x-x*x-4*x*x/r                        # last: D h'_evolve
        def tt(X): ok,e,e1,x,D,r,Xx,Dh=parts(X); return fs[0](X)+ok*(2*Dh*e+D*e*e)
        def tX(X): ok,e,e1,x,D,r,Xx,Dh=parts(X); return fs[1](X)+ok*2*D*e*Xx
        def t1(X): ok,e,e1,x,D,r,Xx,Dh=parts(X); return fs[3](X)+ok*(D*Xx*e1+e*(x*(2-2*s)-2*D/r+2j*m))
        return [tt,tX,fs[2],t1,fs[4],fs[5]],sym
    evolve.coefficients=coefficients
x,c=sp.symbols('x c',real=True); J=sp.I; r=1+x; sn=sp.sqrt(1-c*c); De=x*x; Sg=r*r+c*c; ka=r-J*c; kb=r+J*c; rt2=sp.sqrt(2)
L=[De,De-2*Sg,0,-De*sn**2]; Nf=[1/(2*Sg),1/(2*Sg),0,-sn**2/(2*Sg)]                     # Delta l, n/Delta: regular at x = 0
mf=[J*sn/(rt2*kb),J*sn/(rt2*kb),Sg/(rt2*kb*sn),-J*(r*r+1)*sn/(rt2*kb)]; bf=[-J*sn/(rt2*ka),-J*sn/(rt2*ka),Sg/(rt2*ka*sn),J*(r*r+1)*sn/(rt2*ka)]
_w=lambda p,q,i,j:p[i]*q[j]-p[j]*q[i]
B=[lambda i,j:(_w(Nf,L,i,j)+_w(mf,bf,i,j))/ka**2,lambda i,j:_w(L,mf,i,j)/(2*ka**2),lambda i,j:_w(bf,Nf,i,j)]
space=[(1,2),(1,3),(2,3)]; time=[(0,1),(0,2),(0,3)]
_num=lambda e:(lambda f:(lambda a,b:np.broadcast_to(np.asarray(f(a,b),dtype=complex),a.shape)))(sp.lambdify((x,c),e,'numpy'))
_tab=lambda ks,d:[[_num(sp.diff(B[k](*ij),d) if d is not None else B[k](*ij)) for k in range(3)] for ij in ks]
Ms,Mx,Mc,Ts,Tx,Tc=_tab(space,None),_tab(space,x),_tab(space,c),_tab(time,None),_tab(time,x),_tab(time,c)
G0,G1,G2=sp.symbols('G0 G1 G2')
def two_form(et,ep,m):
    """components (x c), (x phi), (c phi) of d eta; G0, G1, G2 stand for g, g', g''"""
    return [G1*et+G0*sp.diff(et,x),G1*ep+G0*sp.diff(ep,x),G0*(sp.diff(ep,c)-J*m*et)]
def numeric(e): return (lambda f:(lambda a,b,g:np.broadcast_to(np.asarray(f(a,b,*g),dtype=complex),a.shape)))(sp.lambdify((x,c,G0,G1,G2),e,'numpy'))
def cauchy(et,ep,m,cut):
    """function of the points (xv,cv): arrays (ups,phi,A) and (T ups,T phi,T A); cut(xv) = (g,g',g'')"""
    R=two_form(et,ep,m); Rx=[sp.diff(q,x)+G1*sp.diff(q,G0)+G2*sp.diff(q,G1) for q in R]; Rc=[sp.diff(q,c) for q in R]; R,Rx,Rc=[[numeric(q) for q in Q] for Q in (R,Rx,Rc)]
    def fields(xv,cv):
        g=cut(xv); M=lambda T:np.array([[f(xv,cv) for f in row] for row in T]).transpose(2,0,1); V=lambda Q:np.array([q(xv,cv,g) for q in Q]).T[:,:,None]
        A=M(Ms); f=np.linalg.solve(A,V(R)); fx=np.linalg.solve(A,V(Rx)-M(Mx)@f); fc=np.linalg.solve(A,V(Rc)-M(Mc)@f)
        F=(M(Ts)@f)[:,:,0]; Fx=(M(Tx)@f+M(Ts)@fx)[:,:,0]; Fc=(M(Tc)@f+M(Ts)@fc)[:,:,0]         # F_0j and its x- and c-derivatives, j = x, c, phi
        TF=np.stack([Fx[:,1]-Fc[:,0],Fx[:,2]-1j*m*F[:,0],Fc[:,2]-1j*m*F[:,1]],axis=1)[:,:,None]; return f[:,:,0],np.linalg.solve(A,TF)[:,:,0]
    return fields
