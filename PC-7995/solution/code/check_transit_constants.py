"""Constants in Lemma 4.4 of solution.md.  Units M = 1; eta = M_ADM - M', eta + |M'-M| <= 1/100, so 2 M_ADM <= c = 2.02; 5/2 <= r <= 6.
Every integrand below is a bound for the modulus of one term of (4.7) per unit of |dr|, divided by eta.  They all decrease in r, so left Riemann
sums are upper bounds for the integrals; adaptive quadrature is shown for comparison."""
import numpy as np
from scipy.integrate import quad
h=0.01; c=2.02; a,b=2.5,6.0; aL=2.75                      # h: largest eta;  aL: lower bound for a_L
s=lambda r: np.maximum(c/(r*(r-c)),1/r)                    # |F| <= s(r) eps
f={"I1: |r'| E/((r-2m)(r-2M_ADM))   ":lambda r:1/(r-c)**2,
   "I2: |Pi r'|/r^2                 ":lambda r:1/(r*(r-c)),
   "I3: |u| |F|/r, |u|dt=e^(lam-mu)|dr|":lambda r:np.exp(2*h/(r-c))*s(r)/(r-c)}
up={}
for k,g in f.items():
    n=400000; x=np.linspace(a,b,n+1); G=g(x); assert np.all(np.diff(G)<=0)
    up[k[:2]]=np.sum(G[:-1])*(b-a)/n; print(f"{k}: quadrature {quad(g,a,b,limit=400,points=[2*c])[0]:.5f}, upper sum {up[k[:2]]:.5f}")
p=1/(a-c); pa=1/(aL-c)                                     # |Pi|/r <= p eta for r>=5/2 and <= pa eta for r>=11/4
tv=1+pa*h+2*up['I2']*h                                     # total variation of tanh(theta-hat)
I4=p*np.exp(2*p*h)*tv
print(f"|Pi|/(r eta) <= {p:.4f} (r>=5/2), {pa:.4f} (r>=a_L);  total variation of tanh(theta-hat) <= {tv:.4f};  I4 (second term of (4.7)): {I4:.4f}")
bd=p+p+pa; print(f"boundary terms: first part of beta in [0,{p:.4f} eta], second part at most |Pi|/r at both ends: together {bd:.4f}")
tot=up['I1']+up['I2']+up['I3']+I4+bd; print(f"SUM: |ln eps(t)-ln eps(t_0)| <= {tot:.3f} eta   (text: 12 eta);  with the loss at t_0: {tot+pa:.3f} eta + {pa:.3f} |M'-M|   (text: 14 (eta+|M'-M|))")
print(f"(4.1): 1-2m/r >= {1-c/a:.4f}, e^(2 lam) <= {1/(1-c/a):.4f}, e^mu >= {np.exp(-2*h*p)*np.sqrt(1-c/a):.4f}, e^(mu-lam) >= {np.exp(-2*h*p)*(1-c/a):.4f} (1/6={1/6:.4f});  1/(r-2m) at r>=4: {1/(4-c):.4f};  e^lam at r>=11/4: {(1-c/aL)**-.5:.4f}")
