# Lemma 8.1 by Gauss quadrature for all 28 monomial affine tensors, a cut-off eta that is exactly 1 near 0 and has compact support,
# and the pairing with Lie_Psi for a non-trivial Psi singular at 0.
import sympy as sp, numpy as np
x,y,z=sp.symbols('x y z',real=True); B=sp.Rational(7,10)
X=[x,y,z]; rho=sp.sqrt(x**2+y**2+z**2)
R=sp.symbols('R',positive=True)
t=R-1   # eta=1 for R<=1, 0 for R>=2 : C^4 polynomial step
eta_R=1-(126*t**5-420*t**6+540*t**7-315*t**8+70*t**9)
eta=eta_R.subs(R,rho)
def DEin_flat(k00,k):
    tr=k00/B**2+sum(k[i,i] for i in range(3))
    div=[sum(sp.diff(k[i,j],X[i]) for i in range(3)) for j in range(3)]
    lap=lambda F: sum(sp.diff(F,q,2) for q in X)
    R00=-lap(k00)/2
    Rm=sp.Matrix(3,3,lambda i,j: (-lap(k[i,j])-sp.diff(tr,X[i],X[j])+sp.diff(div[j],X[i])+sp.diff(div[i],X[j]))/2)
    S=-lap(tr)+sum(sp.diff(div[j],X[j]) for j in range(3))
    return R00-S*B**2/2, sp.Matrix(3,3,lambda i,j: Rm[i,j]-(S/2 if i==j else 0))
g,w=np.polynomial.legendre.leggauss(24); gr=1.5+0.5*g; wr=0.5*w
c,wc=np.polynomial.legendre.leggauss(16); nf=24; f=(np.arange(nf)+.5)*2*np.pi/nf
RR,CC,FF=np.meshgrid(gr,c,f,indexing='ij'); W=wr[:,None,None]*wc[None,:,None]*(2*np.pi/nf)*RR**2
SS=np.sqrt(1-CC**2); xx,yy,zz=RR*SS*np.cos(FF),RR*SS*np.sin(FF),RR*CC
def integ(F):
    fn=sp.lambdify((x,y,z),F,'numpy'); v=fn(xx,yy,zz); return float((np.broadcast_to(v,xx.shape)*W).sum())
h00=sp.diff(-2*B**2/rho,z); hii=sp.diff(2/rho,z)
Psi=[z/rho**2,0,x*y/rho**3]
L=sp.Matrix(3,3,lambda i,j: sp.diff(Psi[j],X[i])+sp.diff(Psi[i],X[j]))
worst=0; worstL=0; n=0
for mon,dz in ((sp.Integer(1),0),(x,0),(y,0),(z,1)):
    for comp in ['tt',(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]:
        k00=sp.Integer(0); k=sp.zeros(3,3)
        if comp=='tt': k00=mon
        else: k[comp]=mon; k[comp[::-1]]=mon
        E0,E=DEin_flat(eta*k00,eta*k)
        val=-float(B)*integ(E0*h00/B**4+(E[0,0]+E[1,1]+E[2,2])*hii)
        want=-8*np.pi/float(B)*(dz if comp=='tt' else 0)
        pl=integ(sum(E[i,j]*L[i,j] for i in range(3) for j in range(3)))
        worst=max(worst,abs(val-want)); worstL=max(worstL,abs(pl)); n+=1
print(n,'monomials: max |lhs-rhs| = %.2e ; max |pairing with Lie_Psi| = %.2e ; size of rhs = %.3f'%(worst,worstL,8*np.pi/float(B)))
