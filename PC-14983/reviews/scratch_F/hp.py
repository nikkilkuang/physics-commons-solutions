# Hidden pair in an actual polynomial field: own independent code (sections x=const on the nine arcs).
import gmpy2, json, sys, time, os
from gmpy2 import mpfr
from multiprocessing import Pool
from ode import *
R=(mpfr('-1.3'),mpfr('0.7')); S=(mpfr('-0.7'),mpfr('1.3'))
def polymul(a,b):
    r={}
    for (i,j),c in a.items():
        for (k,m),d in b.items(): r[(i+k,j+m)]=r.get((i+k,j+m),mpfr(0))+c*d
    return r
def polyadd(*ps):
    r={}
    for p in ps:
        for k,c in p.items(): r[k]=r.get(k,mpfr(0))+c
    return r
def scal(s,p): return {k:s*c for k,c in p.items()}
def base(l):
    # g1=-(x-r1)(x-r2), g2=0, g3=(x-s1)(x-s2)   (c=(-1,0,1))
    g=[{(2,0):mpfr(-1),(1,0):R[0]+R[1],(0,0):-R[0]*R[1]},{(0,0):mpfr(0)},{(2,0):mpfr(1),(1,0):-(S[0]+S[1]),(0,0):S[0]*S[1]}]
    f=[polyadd({(0,1):mpfr(1)},scal(mpfr(-1),gi)) for gi in g]
    dg=[{(i-1,j):i*c for (i,j),c in gi.items() if i>0} or {(0,0):mpfr(0)} for gi in g]
    P={};Q={}
    for i in range(3):
        j,k=[a for a in range(3) if a!=i]; w=scal(l[i],polymul(f[j],f[k])); P=polyadd(P,w); Q=polyadd(Q,polymul(w,dg[i]))
    clean=lambda p:{k:c for k,c in p.items() if c!=0}
    return clean(P),clean(Q)
sad0={'M':(-1.3,0),'I':(-0.7,0),"I'":(0.7,0),"M'":(1.3,0),'S1':(-0.9539392014169457,None),'S2':(0.9539392014169457,None)}
for k in ('S1','S2'):
    x=sad0[k][0]; sad0[k]=(x,-(x+1.3)*(x-0.7))
#        arrow: (tail, head, section x, direction of motion, side of head from which it arrives)
AR={'S1M':('S1','M',-1.127,-1),'IS1':('I','S1',-0.827,-1),'MI':('M','I',-1.0,1),"I'I":("I'",'I',0.0,-1),"S1I'":('S1',"I'",-0.127,1),
    'IS2':('I','S2',0.127,1),"S2I'":('S2',"I'",0.827,-1),"I'M'":("I'","M'",1.0,1),"M'S2":("M'",'S2',1.127,-1)}
order=["S2I'","I'I",'IS1','S1M','MI','IS2',"S1I'","I'M'","M'S2"]
MON=[('P',m) for m in [(0,0),(1,0),(0,1),(2,0),(3,0),(1,1)]]+[('Q',m) for m in [(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]]
def field(l,al):
    P,Q=base(l); P=dict(P);Q=dict(Q)
    for (w,m),a in zip(MON,al):
        if a!=0:
            d=P if w=='P' else Q; d[m]=d.get(m,mpfr(0))+a
    return P,Q
def manifold(p,q,z0,mu,v,order=36):
    """series z(s) of the invariant manifold, F(z(s))=mu s z'(s)"""
    # shift the polynomials to z0
    X=[z0[0],v[0]];Y=[z0[1],v[1]]; d=DF(p,q,*z0)
    mons=sorted(set(p)|set(q))
    pw={}
    def coeff(n):
        # coefficient n of x^a y^b via cached power series
        names=[('x2',X,X),('y2',Y,Y),('xy',X,Y)]
        c={}
        c[(1,0)]=X[n];c[(0,1)]=Y[n];c[(0,0)]=mpfr(1 if n==0 else 0)
        x2=S_['x2'];y2=S_['y2'];xy=S_['xy'];x4=S_['x4']
        def put(L,val):
            if len(L)>n: L[n]=val
            else: L.append(val)
        put(x2,conv(X,X,n));put(y2,conv(Y,Y,n));put(xy,conv(X,Y,n));put(x4,conv(x2,x2,n))
        c[(2,0)]=x2[n];c[(0,2)]=y2[n];c[(1,1)]=xy[n];c[(4,0)]=x4[n]
        c[(3,0)]=conv(x2,X,n);c[(5,0)]=conv(x4,X,n);c[(2,1)]=conv(x2,Y,n);c[(3,1)]=conv(x2,xy,n);c[(1,2)]=conv(xy,Y,n)
        return sum(a*c[m] for m,a in p.items()),sum(a*c[m] for m,a in q.items())
    S_={'x2':[],'y2':[],'xy':[],'x4':[]}
    coeff(0);coeff(1)
    for n in range(2,order+1):
        X.append(mpfr(0));Y.append(mpfr(0)); r=coeff(n)
        a,b,c,e=n*mu-d[0][0],-d[0][1],-d[1][0],n*mu-d[1][1]; det=a*e-b*c
        X[n]=(e*r[0]-b*r[1])/det; Y[n]=(a*r[1]-c*r[0])/det
        coeff(n)
    return X,Y
def saddles(p,q): return {k:newton(p,q,mpfr(v[0]),mpfr(v[1])) for k,v in sad0.items()}
def eig(p,q,z):
    d=DF(p,q,*z); tr=d[0][0]+d[1][1]; det=d[0][0]*d[1][1]-d[0][1]*d[1][0]; D=gmpy2.sqrt(tr*tr-4*det); return (tr+D)/2,(tr-D)/2,d
def sep(p,q,z,arrow,kind):
    """y-position on the section of `arrow` of the outgoing separatrix of the tail (kind out) or incoming separatrix of the head (kind in)"""
    tail,head,xs,dr=AR[arrow]; lp,lm,d=eig(p,q,z)
    mu=lp if kind=='out' else lm
    v=(d[0][1],mu-d[0][0])
    if abs(v[0])<mpfr(10)**-20: v=(mu-d[1][1],d[1][0])
    n=gmpy2.sqrt(v[0]**2+v[1]**2); v=(v[0]/n,v[1]/n)
    want=dr if kind=='out' else -dr
    if (v[0]>0)!=(want>0): v=(-v[0],-v[1])
    X,Y=manifold(p,q,z,mu,v)
    m=max(abs(X[-1]),abs(Y[-1])); s=gmpy2.exp((-62*gmpy2.log(mpfr(10))-gmpy2.log(m))/(len(X)-1)); s=min(s,mpfr('0.05'))
    x,y=horner(X,s),horner(Y,s)
    r=to_section(p,q,x,y,mpfr(str(xs)),1 if kind=='out' else -1)
    return r[0]
def follow(p,q,a,y,targets,sg=1,maxstep=4000):
    """from the section of arrow a at height y to the first of the target arrows"""
    x=mpfr(str(AR[a][2]))
    T=[(t,mpfr(str(AR[t][2])),AR[t][3]*sg) for t in targets]
    first=True
    for k in range(maxstep):
        X,Y=taylor(p,q,x,y,ORDER,sg); h=stepsize(X,Y,-62)
        # restrict the step so that x is monotone enough: sample
        xn=horner(X,h);yn=horner(Y,h)
        for t,xs,dr in T:
            if (xn-xs)*dr>0 and (x-xs)*dr<=0 and not(first and x==xs):
                lo,hi=mpfr(0),h; s=h/2; dX=[i*X[i] for i in range(1,len(X))]
                for _ in range(250):
                    f=horner(X,s)-xs
                    if f*dr<0: lo=s
                    else: hi=s
                    g=horner(dX,s); sn=s-f/g if g!=0 else (lo+hi)/2
                    if not(lo<=sn<=hi): sn=(lo+hi)/2
                    if abs(sn-s)<mpfr(10)**-64*h: s=sn;break
                    s=sn
                return t,horner(Y,s),k+1
        x,y=xn,yn; first=False
        if abs(x)>20 or abs(y)>200: return None,None,k+1
    return 'max',None,maxstep
def job(args):
    l,al,kind,arrow=args
    p,q=field(l,al); z=saddles(p,q); t=AR[arrow]
    return sep(p,q,z[t[0] if kind=='out' else t[1]],arrow,kind)
def left(a): return 1 if AR[a][3]>0 else -1     # left of the motion is +y for motion to the right
