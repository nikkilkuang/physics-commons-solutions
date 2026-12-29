# Independent checks of facts in B.R (reviewer N). Not a proof.
import numpy as np, sympy as sp
from numpy.polynomial.legendre import leggauss
ok=lambda n,c: print(('PASS ' if c else 'FAIL ')+n)

# 1. Theorem 2.2 of arXiv:1903.11301 for NON-affine quasiconformal maps, matrix A built from (1.8)/(1.6), u smooth.
#    F(z)=z|z|^s on the annulus 0.3<|z|<1 followed by the holomorphic map w -> w+0.2 w^2
def grid(n=80,m=160,a=0.3,b=1.0):
    x,w=leggauss(n); r=(b-a)/2*x+(a+b)/2; wr=(b-a)/2*w
    th=2*np.pi*np.arange(m)/m; Rr,T=np.meshgrid(r,th,indexing='ij'); W=np.outer(wr,np.full(m,2*np.pi/m))*Rr
    return Rr*np.exp(1j*T),W
s=0.7
def F(z): q=z*np.abs(z)**s; return q+0.2*q*q
def Fz_Fzb(z):
    r=np.abs(z); q=z*r**s; qz=(1+s/2)*r**s; qzb=(s/2)*r**s*z/np.conj(z); d=1+0.4*q
    return d*qz,d*qzb
z,W=grid(); fz,fzb=Fz_Fzb(z); mu=fzb/fz; J=np.abs(fz)**2-np.abs(fzb)**2
den=1-np.abs(mu)**2
A11=np.abs(1-mu)**2/den; A22=np.abs(1+mu)**2/den; A12=-2*mu.imag/den
ok('det A = 1', np.abs(A11*A22-A12**2-1).max()<1e-12)
detIA=(1+A11)*(1+A22)-A12**2
ok('(1.6) gives back mu', np.abs((A22-A11-2j*A12)/detIA-mu).max()<1e-12)
# q = pullback metric, A = sqrt(det q) q^{-1}
Fx=fz+fzb; Fy=1j*(fz-fzb)
q11=np.abs(Fx)**2; q22=np.abs(Fy)**2; q12=(Fx*np.conj(Fy)).real; D=np.sqrt(q11*q22-q12**2)
ok('A = sqrt(det q) q^{-1}, q = F^*(euclidean)', max(np.abs(A11-q22/D).max(),np.abs(A22-q11/D).max(),np.abs(A12+q12/D).max())<1e-12)
# u(w)=Re(w^3)+ (Im w)^2 : gradient as complex number u_x+i u_y = conj(3w^2)+2i Im w
w=F(z); gu=np.conj(3*w**2)+2j*w.imag
# gradient of u o F : components u_x Re Fx+u_y Im Fx, u_x Re Fy+u_y Im Fy
gx=(gu.real*Fx.real+gu.imag*Fx.imag); gy=(gu.real*Fy.real+gu.imag*Fy.imag)
lhs=((A11*gx**2+2*A12*gx*gy+A22*gy**2)*W).sum()
# rhs over the image: parametrize image by q-annulus rho=r^{1+s}, holomorphic map g(q)=q+0.2q^2
zq,Wq=grid(a=0.3**(1+s)); wq=zq+0.2*zq**2; gq=np.conj(3*wq**2)+2j*wq.imag
rhs=(np.abs(gq)**2*np.abs(1+0.4*zq)**2*Wq).sum()
ok('Dirichlet integrals agree: %.10f %.10f'%(lhs,rhs), abs(lhs-rhs)<1e-8*rhs)
area=(np.abs(1+0.4*zq)**2*Wq).sum()
ok('int Jac F = area of the image: %.10f %.10f'%((J*W).sum(),area), abs((J*W).sum()-area)<1e-9)
g1=Fx.real; g2=Fy.real
ok('<A grad Re F, grad Re F> = Jac F pointwise', np.abs(A11*g1**2+2*A12*g1*g2+A22*g2**2-J).max()<1e-10)
# with the matrix of the quadratic form a11dx^2+2a12dxdy+a22dy^2 of the introduction (q=A instead of A^{-1}) F is NOT conformal
ok('F is not conformal for the metric a_ij dx^i dx^j of the introduction (it is for A^{-1})', np.abs(A11/A22-q11/q22).max()>1e-2 and np.abs(A22/A11-q11/q22).max()<1e-10)
# Lemma 2.3 of the paper (inverse is A^{-1}-quasiconformal): compare dilatation of F^{-1} at F(z) with -mu(z)
muinv=-mu*fz/np.conj(fz)
ok('Lemma 2.3 of the paper (A^{-1} for the inverse) is not true for this F (B.R does not use it): max|mu_inv+mu| = %.3f'%np.abs(muinv+mu).max(), np.abs(muinv+mu).max()>1e-2)

# 2. (b3) for 1-forms: Re(beta dybar), beta=y k(t^2)
t=sp.symbols('t',positive=True); ph,k1,k2,dt,dp=sp.symbols('phi k1 k2 dt dphi',real=True)
y=t*sp.exp(sp.I*ph); dyb=sp.exp(-sp.I*ph)*(dt-sp.I*t*dp)
form=sp.simplify(sp.re(sp.expand_complex((k1+sp.I*k2)*y*dyb)))
ok('invariant 1-form = k1 t dt + k2 t^2 dphi', sp.simplify(form-(k1*t*dt+k2*t**2*dp))==0)

# 3. (b12) ratio ||Delta vt||_6/||Delta v||_6 <= 2^{1/6}; radial-angular example
x,wq1=leggauss(60); r=(x+1)/2; wr=wq1/2
v=lambda r: (1-r)*r**4   # C^2 on the ball, zero on the sphere; radial, Delta v = v''+2v'/r
lap=lambda r: (12*r**2-20*r**3)+2*(4*r**2-5*r**3)
inn=(4*np.pi*wr*r**2*np.abs(lap(r))**6).sum(); out=(4*np.pi*wr*r**2*r**24*np.abs(lap(r))**6).sum()
ok('(b12) ratio %.4f <= 2^(1/6)=%.4f <= 2'%(((inn+out)/inn)**(1/6),2**(1/6)), ((inn+out)/inn)**(1/6)<=2**(1/6))

# 4. (b11) for further univalent maps: k(Z)=1/f(1/Z), f the rotated Koebe function: the complement is a segment of length 4
th=np.linspace(0,2*np.pi,4001)[1:-1]
ze=np.exp(1j*th)*0.9999
for be in (0.3,1.1):
    f=ze/(1-np.exp(1j*be)*ze)**2; k=1/f
    ok('(b11) Koebe, rotation %.1f: 0 is omitted, max|k| on the circle = %.4f <= 4'%(be,np.abs(k).max()), np.abs(k).max()<=4+1e-3)

# 5. (b13): kernel. G(W)=sum gamma_n W^n, W=R/Z ; recover Im G from Re G on the circle with the kernel of Lemma B.4
rng=np.random.default_rng(1); ga=(rng.normal(size=6)+1j*rng.normal(size=6)); m=4096; p1=2*np.pi*np.arange(m)/m
G=lambda W: sum(g*W**(n+1) for n,g in enumerate(ga)); u=G(np.exp(-1j*p1)).real
err=0
for t0,p in ((0.5,0.3),(0.8,-2.0)):
    d=p-p1; val=-(1/np.pi)*(u*t0*np.sin(d)/(1-2*t0*np.cos(d)+t0**2)).sum()*2*np.pi/m
    err=max(err,abs(val-G(t0*np.exp(-1j*p)).imag))
ok('(b13) kernel of Lemma B.4 reproduces Im G: err %.1e'%err, err<1e-12)
tt=0.5; dd=np.linspace(-np.pi,np.pi,400001); I=np.trapezoid(tt*np.abs(np.sin(dd))/(1-2*tt*np.cos(dd)+tt**2),dd)/np.pi
ok('norm of the kernel = (2/pi) log 3 for t=1/2: %.8f %.8f'%(I,2/np.pi*np.log(3)), abs(I-2/np.pi*np.log(3))<1e-8)
