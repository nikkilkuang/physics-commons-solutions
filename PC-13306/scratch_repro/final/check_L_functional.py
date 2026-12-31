"""Functional L(z) of [JZ, (1.11)] for two unit discs (upper one with a bump of H2 size of order b at scale d) at gap d -> 0.
Opposite signs: exterior patches lie in Sigma, so L has no distance term and must stay bounded. Same signs: the term 1/Delta blows up."""
import numpy as np
def curve(cy,d,b,side,N=6000):
    s=np.sinh(np.linspace(-np.arcsinh(np.pi/d),np.arcsinh(np.pi/d),N,endpoint=False))*d      # graded at the contact
    x=np.sin(s)
    if side>0:
        y=2*np.sin(s/2)**2+d; m=np.abs(s)<d
        y=y+np.where(m,b*d**1.5*np.exp(1-1/np.maximum(1-(s/d)**2,1e-300))/7.0,0)
        return x,y,s
    return -x,-2*np.sin(s/2)**2,s
def geom(x,y):
    dx,dy=np.roll(x,-1)-x,np.roll(y,-1)-y; e=np.hypot(dx,dy); th=np.unwrap(np.arctan2(dy,dx)); dth=th-np.roll(th,1); dth=(dth+np.pi)%(2*np.pi)-np.pi
    w=.5*(e+np.roll(e,1)); return np.cumsum(e)-e,e.sum(),np.sum(dth**2/w)
def selfdist(x,y,S,l,h,m=700):
    i=np.unique(np.linspace(0,len(x)-1,m).astype(int)); D=np.hypot(x[i][:,None]-x[None],y[i][:,None]-y[None]); a=np.abs(S[i][:,None]-S[None]); a=np.minimum(a,l-a)
    return D[a>=h].min()
print("   d       Q       1/Delta_{1/Q}: curve 1, curve 2     L (opposite signs)   L (same signs)")
for d in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6):
    c=[curve(0,d,.1,-1),curve(0,d,.1,1)]; g=[geom(*q[:2]) for q in c]; Q=g[0][2]+g[1][2]
    s=[1/selfdist(c[i][0],c[i][1],g[i][0],g[i][1],1/Q) for i in (0,1)]; opp=max(2*Q,*s); print(f"{d:7.0e} {Q:8.4f}      {s[0]:8.4f} {s[1]:8.4f}            {opp:10.4f}      {max(opp,1/d):12.4e}")
