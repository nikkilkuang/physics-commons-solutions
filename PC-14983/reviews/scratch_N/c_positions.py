# 2.2: random (c,l), random S with index -2 at p and q (homogeneous case, d=1): interlacing, signs, positions of all twelve separatrices rel. to Pi_i,
# obtained from the directions of the actual quadratic parts; plus one-sidedness of the crossing of Pi_i.
import numpy as np
rng=np.random.default_rng(0)
def poly(rts,lead): return lead*np.poly1d(np.poly(rts))
n=0;bad=0;tot=0;minus=[0,0,0];plus=[0,0,0]
while n<4000:
    c=np.sort(rng.uniform(-2,2,3)); 
    if min(np.diff(c))<0.2: continue
    l=np.exp(rng.uniform(-1,1,3)); L=l.sum()
    G=np.poly1d(sum(l[i]*np.poly([c[j] for j in range(3) if j!=i]) for i in range(3)))
    H=np.poly1d(sum(2*c[i]*l[i]*np.poly([c[j] for j in range(3) if j!=i]) for i in range(3)))
    F=np.poly1d(-2*L*np.poly(c))
    # S = -cG-F/2 + k*G + small random quadratic
    k=float(rng.normal()*3); S=np.poly1d(np.polyadd(np.polyadd(np.polysub(-np.polymul([1,0],G.coeffs),F.coeffs/2),k*G.coeffs),rng.normal()*0.5*rng.normal(size=3)))
    S=np.poly1d(S.coeffs[-3:])
    tot+=1
    # field near p: (x,y) small, c=-y/x : P=x^2 G(c), Q=x^2 S(c); near q: c=y/x', P=x'^2 G, Q=x'^2 (S+H)
    def index(Pf,Qf):
        t=np.linspace(0,2*np.pi,721); a=np.unwrap(np.arctan2(Qf(np.cos(t),np.sin(t)),Pf(np.cos(t),np.sin(t)))); return int(round((a[-1]-a[0])/(2*np.pi)))
    g2,g1,g0=G.coeffs; s=S.coeffs; s=np.append(np.zeros(3-len(s)),s); sq=(S+H).coeffs; sq=np.append(np.zeros(3-len(sq)),sq)
    Pp=lambda x,y:g2*y*y-g1*x*y+g0*x*x; Qp=lambda x,y:s[0]*y*y-s[1]*x*y+s[2]*x*x
    Pq=lambda x,y:g2*y*y+g1*x*y+g0*x*x; Qq=lambda x,y:sq[0]*y*y+sq[1]*x*y+sq[2]*x*x
    if index(Pp,Qp)!=-2 or index(Pq,Qq)!=-2: continue
    n+=1
    np_=S+np.poly1d([1,0])*G; nq=S+H-np.poly1d([1,0])*G
    rho=np.roots(np_.coeffs); sig=np.roots(nq.coeffs)
    if np.abs(np.imag(rho)).max()>1e-9 or np.abs(np.imag(sig)).max()>1e-9: bad+=1; continue
    rho=np.sort(rho.real); sig=np.sort(sig.real); g=np.sort(np.roots(G.coeffs).real)
    ok=rho[0]<g[0]<rho[1]<g[1]<rho[2] and sig[0]<g[0]<sig[1]<g[1]<sig[2]
    xi=[S(c[i])+c[i]*G(c[i]) for i in range(3)]
    ok&=all(abs(np_(c[i])-xi[i])<1e-8 and abs(nq(c[i])-xi[i])<1e-8 for i in range(3))
    ok&=((xi[0]>0)==(rho[0]<c[0])) and ((xi[1]>0)==(rho[1]>c[1])) and ((xi[2]>0)==(rho[2]<c[2]))
    ok&=((xi[0]>0)==(sig[0]>c[0])) and ((xi[1]>0)==(sig[1]<c[1])) and ((xi[2]>0)==(sig[2]>c[2]))
    # in/out from the field itself
    for j in range(3):
        for sd in (1,-1):
            x,y=sd,-sd*rho[j]; ra=Pp(x,y)*x+Qp(x,y)*y; ok&=((ra>0)==(((1,-1,1)[j]*sd)>0))
            x,y=sd,sd*sig[j]; ra=Pq(x,y)*x+Qq(x,y)*y; ok&=((ra>0)==(((1,-1,1)[j]*sd)>0))
    # angular rate opposite sign to radial (hyperbolic) at each direction
    if not ok: bad+=1
    for i in range(3):
        if xi[i]>0: plus[i]+=1
        else: minus[i]+=1
print('accepted',n,'of',tot,'violations',bad,'signs of xi (+)',plus,'(-)',minus)
