"""Second-order cylinder perturbation theory for a scalar operator V=sqrt2 cos (charge +-p), chiral weight h=D/2, in the S^1/Z_2 orbifold:
 delta x_j = g C_j l^{-w} - g^2 (S_j-S_0) l^{-2w},  w=D-2,   S_j = sum over zero-momentum intermediate states |<m|V|j>|^2/(x_m-x_j), zeta-regularised.
 kind 'e' : V=(4,0), D=16 x_p ; kind 'm' : V=(0,2), D=1/x_p."""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cpt import *
def chan(D,e0,sh1=0,sh2=0,skip=0,N=NM):
    """sum_n a_{n+sh1} a_{n+sh2} /(e0+2n), a_n=(D)_n/n! (chiral momentum p^2=D); e0 = energy denominator of the n=0 term; skip leading terms"""
    a=ser_pow(-D,N+abs(sh1)+abs(sh2)+2); t=[a[n+sh1]*a[n+sh2] for n in range(N)]; return regsum(t,e0,2,2*D-2-1,skip)
def Svec(x,kind):
    x=mp.mpf(x); r=mp.sqrt(x)
    # momenta (kL,kR) with weight k^2/2: state (n,m): n r + m/(2r), n r - m/(2r)
    st={'0':(0,0),'p':(1,0),'t':(2,0),'pl':(0,1)}; V=(4,0) if kind=='e' else (0,2); D=16*x if kind=='e' else 1/x
    mom=lambda s:(s[0]*r+s[1]/(2*r),s[0]*r-s[1]/(2*r)); pL,pR=mom(V); out={}
    for k,s in st.items():
        kL,kR=mom(s); tot=mp.mpf(0)
        for sg in (1,-1):
            eL=sg*pL*kL+D/2; eR=sg*pR*kR+D/2     # h'-h, hbar'-hbar of the lowest intermediate state
            d=int(mp.nint(eR-eL)); assert abs(eR-eL-d)<mp.mpf(10)**-20      # zero momentum: eL+n=eR+nb
            s1,s2=(d,0) if d>=0 else (0,-d); e0=2*max(eL,eR); skip=0
            if abs(e0)<mp.mpf(10)**-20: skip=1    # degenerate partner (k -> -k), treated at first order
            tot+=chan(D,e0,s1,s2,skip)/2
        out[k]=tot
    # twisted: 2*4^{-2D} sum_{k>=1} b_k^2/k,  b: [(1+s)/(1-s)]^D
    u=ser_pow(-D); v=[(-1)**k*c for k,c in enumerate(ser_pow(D))]; b=mul(u,v); t=[c*c for c in b]
    fam=[(1,2*D-3),(1,-2*D-3),(-1,mp.mpf(-3))]
    out['s']=2*mp.mpf(4)**(-2*D)*regsum_multi(t,0,1,fam); out['s_K9']=2*mp.mpf(4)**(-2*D)*regsum_multi(t,0,1,fam,K=9)
    return out
def C1(x,kind):
    x=float(x); D=16*x if kind=='e' else 1/x; c={'p':0.,'t':0.,'pl':0.,'s':2**.5*4**(-D)}; c['t' if kind=='e' else 'pl']=2**-.5; return c
if __name__=='__main__':
    for kind,xs in (('e',(0.13,0.14,0.16,0.18,0.2,0.218,0.232,0.25)),('m',(0.48,0.45,0.4,0.36,0.32,0.29,0.275,0.25))):
        for x in xs:
            s=Svec(x+1e-5,kind); w=(16*x-2) if kind=='e' else 1/x-2
            print(kind,x,f'w={w:.3f}',' '.join(f"{k}:{float(s[k]-s['0']):+.5f} (x2w {float(s[k]-s['0'])*2*w:+.4f})" for k in ('s','p','t','pl')),f"S0={float(s['0']):+.5f} K9 check {float(s['s_K9']-s['s']):.1e}")
