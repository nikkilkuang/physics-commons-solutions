"""Saddle coefficients measured WITHOUT any flow: Z_C(K) is computed by quadrature for many K on the contours of Theorem 1 and fitted
(least squares, complex unknowns) to sum_j n_j * [asymptotic series of the thimble of saddle j].  Local data at the saddles only.
AdS side: ratio of Z_C to the series of the large black hole.   usage: referee_fit.py |u| b K0 [terms] [b_AdS] [nodes]    (K runs over [K0,2.5K0])"""
import sys, math, cmath, numpy as np
from flint import acb, arb, acb_series, ctx
ctx.prec=300; U,b,K0=map(float,sys.argv[1:4]); M=int(sys.argv[4]) if len(sys.argv)>4 else 10
ctx.cap=2*M+6; J=acb(0,1); PI=arb.pi(); NN=int(sys.argv[6]) if len(sys.argv)>6 else 120; GL=[arb.legendre_p_root(NN,k,weight=True) for k in range(NN)]; bb=arb(b)
def Fz(n,u): return J*bb*((3*u+4)*u*bb*n**4-8*PI*J*(u+1)*n**3-6*u*bb*n**2+8*PI*J*n-bb)/(n*n*(u*bb*n-2*PI*J))
def saddles(u):
    """critical points of F: roots of N'D-ND' (numpy), polished by Newton in ball arithmetic"""
    N=np.array([1j*b*(3*u+4)*u*b,1j*b*(-8j*np.pi*(u+1)),1j*b*(-6*u*b),1j*b*8j*np.pi,-1j*b*b]); D=np.array([u*b,-2j*np.pi,0,0])
    P=np.polysub(np.polymul(np.polyder(N),D),np.polymul(N,np.polyder(D))); r=[z for z in np.roots(P) if abs(z)>1e-9]; out=[]
    for z in r:
        z=acb(z)
        for _ in range(8): s=Fz(acb_series([z,1]),arb(u)); z=(z-s[1]/(2*s[2])).mid()
        out.append(z)
    return out
def horizon(n,u): return complex((bb*(1+u*n*n)/(4*PI*J*n-2*u*bb*n*n)).mid())       # r_+/R2
def thimble(z,u):
    """coefficients a_m of J = e^{kF0} sqrt(2pi/k) sum a_m k^-m   (F-F0=-t^2/2, series reversion)"""
    s=Fz(acb_series([z,1]),arb(u)); g=acb_series([-2*s[i+2] for i in range(2*M+3)]).sqrt()   # t = x*g(x)
    t=acb_series([0]+[g[i] for i in range(2*M+3)]); x=t.reversion(); a=[]; dd=arb(1)
    for m in range(M+1): a.append((2*m+1)*x[2*m+1]*dd); dd*=2*m+1
    return s[0],a
def series(d,k):
    F0,a=d; k=arb(k); tot=acb(0); last=None
    for m,c in enumerate(a):
        t=c/k**m; at=float(abs(t).mid())
        if last is not None and at>last: break                                      # stop at the smallest term
        tot+=t; last=at
    return tot*(2*PI/k).sqrt(), last
def arc(r,a0,a1,m): return [r*cmath.exp(1j*(a0+(a1-a0)*j/m)) for j in range(m+1)]
def refine(p,m): return [a+(z-a)*j/m for a,z in zip(p[:-1],p[1:]) for j in range(m)]+[p[-1]]
def start(h): return [0j]+[-1j*h*1.5**(-j) for j in range(14,-1,-1)]
def tail(z0,up,L): return [z0+up*1j*L*2.0**(-j) for j in range(9,-1,-1)]
def nodes(pts,u):
    out=[]
    for a,z in zip(pts[:-1],pts[1:]):
        a=acb(a); z=acb(z)
        for x,w in GL: n=a+(z-a)*(1+x)/2; out.append((Fz(n,arb(u)),w*(z-a)/2))
    return out
def Z(nd,k): k=arb(k); return sum(((k*f).exp()*w for f,w in nd),acb(0)).mid()
npa=2*math.pi/(U*b); kmin=K0*U/8; pi=math.pi
# --- dS: contour as in the proof of Theorem 2 (nu=n sqrt|u|, a=2 pi eps/b), only its homotopy class matters
eps=1/math.sqrt(U); a=2*math.pi*eps/b; r0=max(.25,1.15*a); L=200/(kmin*b*(3*U-4))+1
g=[0j]+[-1j*(2*a/3)*1.35**(-j) for j in range(22,-1,-1)]; tau=4*a**3/27                # imaginary axis down to -2ia/3, above n_p
while abs(g[-1])<r0:
    tau*=1.12; z=[z for z in np.roots([1,1j*a,0,1j*tau]) if z.real>1e-9]; g.append(complex(min(z,key=lambda w:abs(w-g[-1]))))   # nu^2(nu+ia)=-i tau
p=[z*eps for z in g+refine([g[-1],.5-1j/(2*math.sqrt(3)),1+0j],10)[1:]]
out=[eps*(1+t*(math.sqrt(3)-1j)/2) for t in (.1,.2,.35,.5,.75,1,1.5,2.2,3,4.5)]; t=4.5
while t*eps<4*L: t*=1.5; out.append(eps*(1+t*(math.sqrt(3)-1j)/2))
CL=p+out; CR=p+arc(eps,0,pi,20)[1:]+[complex(-z.real,z.imag) for z in out]
sd=[z for z in saddles(-U)]; lab=[]
for z in sd:
    c=complex(z.mid()); x=horizon(z,-U)*math.sqrt(U)                                 # zeta=r_+/L
    kind=('N+' if x.real>0 else 'N-') if c.real>0 else ('Nbar+' if x.real>0 else 'Nbar-')   # time reversal n->-conj(n) maps zeta->conj(zeta): Re zeta keeps its sign
   
    lab.append('5' if abs(c.real)<1e-9 else kind)
use=[i for i in range(5) if lab[i]!='5']; T={i:thimble(sd[i],-U) for i in use}
Ks=[K0*(1+1.5*j/23) for j in range(24)]
print(f"dS |u|={U} b={b}, K in [{K0},{2.5*K0}], b_c={2*pi/math.sqrt(3):.4f}; asymptotic series cut at the smallest term")
for name,C in (('C_L',CL),('C_R',CR)):
    nd=nodes(C,-U); A=[]; y=[]; err=0; top=max(float((f.real-T[use[0]][0].real).mid()) for f,w in nd)*Ks[-1]*U/8
    for K in Ks:
        k=arb(K)*arb(U)/8; ref=(-k*T[use[0]][0].real).exp()*(k/(2*PI)).sqrt(); row=[]
        for i in use: v,e=series(T[i],k); err=max(err,e/float(abs(T[i][1][0]).mid())); row.append(complex((v*(k*T[i][0]).exp()*ref).mid()))
        A.append(row); y.append(complex((Z(nd,k)*ref).mid()))
    n,res,_,_=np.linalg.lstsq(np.array(A),np.array(y),rcond=None); fit=np.abs(np.array(A)@n-np.array(y)).max()/np.abs(y).max()
    print(f"  {name}: "+'  '.join(f"n({lab[i]})={n[j].real:+.6f}{n[j].imag:+.6f}i" for j,i in enumerate(use))+f"   residual {fit:.1e}, smallest series term {err:.1e}, highest exponent on the contour above the saddles {top:.1f} (300 bits = 208)")
# --- AdS, same u, circle size b_ads below the merger so that the large black hole dominates
bA=float(sys.argv[5]) if len(sys.argv)>5 else 1.0; bb=arb(bA); b=bA; npa=2*math.pi/(U*b)
r=1/math.sqrt(1+U); q=max(r,1.6*npa); L=200/(kmin*b*(3*U+4))+1; sA=saddles(U); xs=[horizon(z,U) for z in sA]
i=max((j for j in range(5) if abs(xs[j].imag)<1e-9 and complex(sA[j].mid()).imag<0),key=lambda j:xs[j].real); TT=thimble(sA[i],U)
for name,sg in (('C_L',-1),('C_R',1)):
    p=start(r)+arc(r,-pi/2,-pi/2+sg*pi/2,8)[1:]+refine([sg*r+0j,sg*q+0j,sg*q+1.5j*q],8)[1:]; nd=nodes(p+tail(p[-1],1,L),U); o=[]
    for K in (K0,2.5*K0): k=arb(K)*arb(U)/8; v,e=series(TT,k); o.append(complex((Z(nd,k)*(-k*TT[0]).exp()/v).mid()))
    print(f"AdS u={U} b={bA} {name}: Z/(series of the large black hole, r_+/l={xs[i].real*math.sqrt(U):.3f}) = {o[0]:.8f} , {o[1]:.8f}")
