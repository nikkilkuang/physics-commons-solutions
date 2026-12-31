"""Section 4.2, claim 'all sufficiently small x_k satisfy (4.2)', tested on adversarial gap functions in scale-free variables.
Block m: x = l_m*s, gap g# = l_m^{3/2} G_m(s), G_m(s) = c_m*eta(s) + eps1*l_m^{1/2}*s^2 ; condition (4.2):
   (i) G^{2/3} <= s/4 ; (ii) min_{|h|<=G(s)^{2/3}} G(s+h) >= (2/3) G(s).
eta >= 0 may vanish on a set of positive measure (contact set of z^0), c_m^2 summable => (g#)'' in L^2."""
import numpy as np
def bump(t): 
    o = np.zeros_like(t); i = np.abs(t)<1; o[i] = np.exp(1-1/(1-t[i]**2)); return o
def eta_single(s): return bump((s-3.0)/1.0)
def fatcantor(level=7):
    I=[(2.0,4.0)]; gaps=[]
    for l in range(level):
        J=[]
        for a,b in I:
            w=(b-a)*0.25**(l+1)*1.0; c=(a+b)/2; gaps.append((c-w/2,c+w/2,l)); J+=[(a,c-w/2),(c+w/2,b)]
        I=J
    return gaps, sum(b-a for a,b in I)
G_, meas = fatcantor()
def eta_cantor(s):
    out=np.zeros_like(s)
    for a,b,l in G_:
        L=(b-a)/2; out+= 0.7**l*L**1.5*bump((s-(a+b)/2)/L)      # H^2-size of each bump 0.7^l * const, 2^l of them: (0.49*2)^l summable
    return out
def test(eta, c, l, eps1, S):
    f=lambda s: c*eta(s)+eps1*np.sqrt(l)*s*s
    fine=np.linspace(1.9,4.3,400001); F=f(fine); bad1=bad2=0; worst=9
    g=f(S); w=g**(2/3); r1=(4*w/S).max()
    from numpy.lib.stride_tricks import sliding_window_view
    h=fine[1]-fine[0]
    for s,gg,ww in zip(S,g,w):
        a=max(0,int((s-ww-fine[0])/h)); b=min(len(fine)-1,int((s+ww-fine[0])/h)+1); worst=min(worst,F[a:b+1].min()/gg)
    return r1, worst
S=np.linspace(2.05,3.95,1500)
print("contact set of positive measure in each block:", round(meas,4), "of 2")
for name,eta in (("single bumps (infinitely many contact points)",eta_single),("fat Cantor contact sets",eta_cantor)):
    print(name)
    for c,l in ((1,1e-1),(0.3,1e-2),(0.1,1e-4),(0.03,1e-8),(0.01,1e-12),(0.003,1e-16),(0.001,1e-24)):
        r1,r2=test(eta,c,l,0.05,S); print(f"  c_m={c:<6} l_m={l:.0e}:  max 4 delta^(2/3)/x = {r1:.3f} (need <=1)   min over windows g/delta = {r2:.3f} (need >= 0.667)  {'OK' if r1<=1 and r2>=2/3 else 'not yet small enough'}")
