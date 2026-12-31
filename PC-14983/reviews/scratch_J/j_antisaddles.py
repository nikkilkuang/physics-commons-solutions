# Independent check of the remark in 6.3 (ten examples of three parabolas): arrows, exponents, four antisaddles, one in each of the four triangles (point-in-polygon with sampled boundary curves).
import numpy as np
from numpy.polynomial import polynomial as P
from matplotlib.path import Path
TRI={'f1':['I','S1','M'],'f12':["I'",'I','S1'],'f23':['I','S2',"I'"],'f2':["I'","M'",'S2']}
G={('S1','M'),('M','I'),('I','S1'),('S1',"I'"),("I'",'I'),('I','S2'),('S2',"I'"),("I'","M'"),("M'",'S2')}
EXPO={'I':(2,3),'S1':(3,1),'M':(1,2),"I'":(1,2),'S2':(3,1),"M'":(2,3)}      # (3.2), type X
def run(c,l,r12,r23):
    g=[np.array([0.,0.,c[0]])]; g.append(P.polyadd(g[0],(c[1]-c[0])*P.polyfromroots(r12))); g.append(P.polyadd(g[1],(c[2]-c[1])*P.polyfromroots(r23)))
    ev=lambda i,x:P.polyval(x,g[i]); r13=np.sort(P.polyroots(P.polysub(g[0],g[2])).real); X=min(r12)<min(r23)
    V={'M':(0,1,min(r12)),'S1':(0,2,r13[0]),'I':(1,2,min(r23)),"I'":(0,1,max(r12)),'S2':(0,2,r13[1]),"M'":(1,2,max(r23))} if X else {'M':(1,2,min(r23)),'S1':(0,2,r13[0]),'I':(0,1,min(r12)),"I'":(1,2,max(r23)),'S2':(0,2,r13[1]),"M'":(0,1,max(r12))}
    def f(x,y):
        d=[y-ev(i,x) for i in range(3)]; p=[l[0]*d[1]*d[2],l[1]*d[0]*d[2],l[2]*d[0]*d[1]]; return sum(p),sum(p[i]*P.polyval(x,P.polyder(g[i])) for i in range(3))
    def jac(x,y,h=1e-6): a=f(x+h,y);b=f(x-h,y);c_=f(x,y+h);d=f(x,y-h); return np.array([[a[0]-b[0],c_[0]-d[0]],[a[1]-b[1],c_[1]-d[1]]])/(2*h)
    arr={}; 
    for i in range(3):
        v=sorted([n for n in V if i in V[n][:2]],key=lambda n:V[n][2])
        for a,b in zip(v,v[1:]):
            xm=(V[a][2]+V[b][2])/2; s=f(xm,ev(i,xm))[0]; arr[(a,b) if s>0 else (b,a)]=i
    assert set(arr)==G
    sw=(lambda i:i) if X else (lambda i:4-i)
    for v,(i,j,x) in V.items():
        w=np.linalg.eigvals(jac(x,ev(i,x))).real; lam=-w.min()/w.max(); a,b=EXPO[v]; assert abs(lam-l[sw(a)-1]/l[sw(b)-1])<1e-6,(v,lam)
    # antisaddles: Newton from many starts, inside a box around the six saddles
    pts=[]; rng=np.random.default_rng(1); xs=[V[v][2] for v in V]; ys=[ev(V[v][0],V[v][2]) for v in V]
    X0=rng.uniform(min(xs)-.5,max(xs)+.5,20000); Y0=rng.uniform(min(ys)-3,max(ys)+3,20000); h=1e-6
    with np.errstate(all='ignore'):
        for it in range(60):
            p,q=f(X0,Y0); px=(f(X0+h,Y0)[0]-f(X0-h,Y0)[0])/(2*h); py=(f(X0,Y0+h)[0]-f(X0,Y0-h)[0])/(2*h); qx=(f(X0+h,Y0)[1]-f(X0-h,Y0)[1])/(2*h); qy=(f(X0,Y0+h)[1]-f(X0,Y0-h)[1])/(2*h)
            D=px*qy-py*qx; X0=X0-(qy*p-py*q)/D; Y0=Y0-(px*q-qx*p)/D
        ok=np.isfinite(X0)&np.isfinite(Y0)&(np.abs(X0)<1e3)&(np.abs(Y0)<1e3); X0,Y0=X0[ok],Y0[ok]; p,q=f(X0,Y0); ok=(np.abs(p)<1e-9)&(np.abs(q)<1e-9)
    for z in zip(X0[ok],Y0[ok]):
        z=np.array(z)
        if all(np.abs(z-w).max()>1e-6 for w in pts): pts.append(z)
    anti=[z for z in pts if np.linalg.det(jac(*z))>1e-9]; sad=[z for z in pts if np.linalg.det(jac(*z))<-1e-9]; assert len(anti)==4 and len(sad)==6 and len(pts)==10,(len(anti),len(sad),len(pts))
    cnt={}
    for t,vs in TRI.items():
        poly=[]
        for a,b in zip(vs,vs[1:]+vs[:1]): i=arr[(a,b)]; x=np.linspace(V[a][2],V[b][2],4000); poly+=list(zip(x,ev(i,x)))
        cnt[t]=int(sum(Path(poly).contains_point(z) for z in anti))
    assert set(cnt.values())=={1}; return 'X' if X else 'X*',cnt
n=0
for l in ((3,1,4),(1.5,1,1.7),(4,1,3)):
    for r12,r23 in (((-1,1),(-.9,1.1)),((-1,1),(-.5,2)),((-.9,1.1),(-1,1))): print(l,r12,r23,run((0,1,3),l,r12,r23)); n+=1
print((3,1,4),run((-1,.3,1.4),(3,1,4),(-1,1),(-.95,1.05))); n+=1; print(n,'examples confirmed')
