# Section 2.2: m=S/G_p increasing, interlacing of the roots of n_p, n_q, equivalences with sign E_i, index -2 -- random test
import numpy as np
rng=np.random.default_rng(0)
def index_quad(P2,Q2):
    # winding number of (P2,Q2)(cos t, sin t)
    t=np.linspace(0,2*np.pi,4001)
    X,Y=np.cos(t),np.sin(t)
    p=P2[0]*X*X+P2[1]*X*Y+P2[2]*Y*Y; q=Q2[0]*X*X+Q2[1]*X*Y+Q2[2]*Y*Y
    a=np.unwrap(np.arctan2(q,p)); return (a[-1]-a[0])/(2*np.pi)
cnt=0; bad=0; both=0; cntq=0
stat={}
for trial in range(200000):
    c=np.sort(rng.uniform(-2,2,3)); 
    if min(np.diff(c))<0.05: continue
    l=rng.uniform(0.2,3,3); L=l.sum()
    G=np.poly1d([0.]); H=np.poly1d([0.])
    for i in range(3):
        o=[k for k in range(3) if k!=i]; pr=np.poly1d([1,-c[o[0]]])*np.poly1d([1,-c[o[1]]])
        G=G+l[i]*pr; H=H+2*c[i]*l[i]*pr
    d=10**rng.uniform(-2,0.5)
    S=np.poly1d(rng.normal(size=3)*10**rng.uniform(-2,1))
    # index at p: field d^2x^2 (G(c),S(c)) with y=-c d x
    def quadp(sg,Sx): # y = sg*c*d*x ; P2 = d^2 x^2 G(c)
        # G(c)=G2c^2+G1c+G0, c=sg*y/(d x)
        g=np.zeros(3);g[3-len(G.c):]=G.c; s=np.zeros(3); s[3-len(Sx.c):]=Sx.c
        return (np.array([d*d*g[2],sg*d*g[1],g[0]]),np.array([d*d*s[2],sg*d*s[1],s[0]]))
    E=np.array([S(ci)+d*ci*G(ci) for ci in c])
    g=np.sort(np.roots(G.c).real)
    P2,Q2=quadp(-1,S)
    ip=index_quad(P2,Q2)
    Sq=S+d*H
    P2q,Q2q=quadp(+1,Sq); iq=index_quad(P2q,Q2q)
    if abs(ip+2)<0.1:
        cnt+=1
        n=S+d*np.poly1d([1,0])*G; ro=np.roots(n.c)
        if np.max(np.abs(ro.imag))>1e-9: bad+=1; print('complex roots at p'); continue
        ro=np.sort(ro.real)
        # monotonicity
        num=(S.deriv()*G-S*G.deriv())
        test=np.concatenate([np.linspace(-50,50,2001),np.linspace(-3,3,2001)])
        if np.min(num(test))<=0: bad+=1; print('m not increasing')
        if not (ro[0]<g[0]<ro[1]<g[1]<ro[2]): bad+=1; print('order p')
        if (E[0]>0)!=(ro[0]<c[0]) or (E[1]>0)!=(ro[1]>c[1]) or (E[2]>0)!=(ro[2]<c[2]): bad+=1; print('equiv p')
    if abs(iq+2)<0.1:
        cntq+=1
        n=Sq-d*np.poly1d([1,0])*G; ro=np.roots(n.c)
        if np.max(np.abs(ro.imag))>1e-9: bad+=1; print('complex roots at q'); continue
        ro=np.sort(ro.real)
        num=(Sq.deriv()*G-Sq*G.deriv())
        test=np.concatenate([np.linspace(-50,50,2001),np.linspace(-3,3,2001)])
        if np.max(num(test))>=0: bad+=1; print('m_q not decreasing')
        if not (ro[0]<g[0]<ro[1]<g[1]<ro[2]): bad+=1; print('order q')
        if (E[0]>0)!=(ro[0]>c[0]) or (E[1]>0)!=(ro[1]<c[1]) or (E[2]>0)!=(ro[2]>c[2]): bad+=1; print('equiv q')
    if abs(ip+2)<0.1 and abs(iq+2)<0.1:
        both+=1; k=tuple(np.sign(E).astype(int)); stat[k]=stat.get(k,0)+1
    if trial>9000: break
print('samples with index -2 at p:',cnt,' at q:',cntq,' at both:',both,' violations:',bad)
print('sign patterns of (E1,E2,E3) among samples with index -2 at both:',stat)
