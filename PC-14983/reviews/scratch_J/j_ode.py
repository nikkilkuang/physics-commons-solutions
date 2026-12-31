# Independent Taylor integrator (python-flint, ball arithmetic; series solution of the ODE by Newton's method with the variational equation; other algorithm and other library
# than the author's taylor.py/local_model.py).  Balls are used only as error monitor: after every step the midpoints are kept.
import flint
from flint import arb, arb_series, ctx, fmpq
def setprec(b): ctx.prec=b
def S(c,n): return arb_series(c,n)
def co(s,n):
    c=list(s.coeffs()) if hasattr(s,'coeffs') else [s[i] for i in range(len(s))]
    c=c[:n]; return c+[arb(0)]*(n-len(c))
def ext(s,n): return arb_series(co(s,n),n)
class Field:
    def __init__(s,P,Q):
        s.P={k:arb(v) for k,v in P.items() if v!=0}; s.Q={k:arb(v) for k,v in Q.items() if v!=0}
        d=lambda D,w:{((a-1,b) if w==0 else (a,b-1)):c*(a if w==0 else b) for (a,b),c in D.items() if (a if w==0 else b)}
        s.dP=(d(s.P,0),d(s.P,1)); s.dQ=(d(s.Q,0),d(s.Q,1))
        al=list(s.P)+list(s.Q); s.ma=max(a for a,b in al); s.mb=max(b for a,b in al)
    def ev(s,D,px,py):
        r=0
        for b in range(s.mb+1):
            t=None
            for (a,bb),c in D.items():
                if bb==b:
                    u=px[a]*c if a else c
                    t=u if t is None else t+u
            if t is not None: r=r+(t*py[b] if b else t)
        return r
    def powers(s,X,Y):
        px=[None,X]; py=[None,Y]
        for a in range(2,s.ma+1): px.append(px[a//2]*px[a-a//2])
        for b in range(2,s.mb+1): py.append(py[b//2]*py[b-b//2])
        return px,py
    def F(s,x,y): p=s.powers(x,y); return s.ev(s.P,*p),s.ev(s.Q,*p)
    def J(s,x,y): p=s.powers(x,y); return [s.ev(s.dP[0],*p),s.ev(s.dP[1],*p),s.ev(s.dQ[0],*p),s.ev(s.dQ[1],*p)]
def asS(v,n): return v if isinstance(v,arb_series) else arb_series([v],n)
def mm(A,B): return [A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]]
def series(F,x0,y0,N,sg=1):
    """coefficients of the solution of x'=sg P, y'=sg Q up to t^(N-1)"""
    X,Y=arb_series([x0],1),arb_series([y0],1); m=1
    one,zero=arb_series([1],1),arb_series([0],1); Ph=[one,zero,zero,one]; Ps=list(Ph); h=1
    while m<N:
        m2=min(2*m,N); ctx.cap=m
        if m>1:   # Phi, Psi from order h to order m
            Xs,Ys=ext(X,m),ext(Y,m); Ja=[asS(v,m)*sg for v in F.J(Xs,Ys)]; Ph=[ext(v,m) for v in Ph]; Ps=[ext(v,m) for v in Ps]
            E=[ext(a-ext(b.derivative(),m),m-1) for a,b in zip(mm(Ja,Ph),Ph)]; ctx.cap=m
            D=[ext(v,m-1).integral() for v in mm([ext(v,m-1) for v in Ps],E)]; D=[ext(v,m) for v in D]
            Ph=[a+b for a,b in zip(Ph,mm(Ph,D))]; T=mm(Ph,Ps); T=[2-T[0],-T[1],-T[2],2-T[3]]; Ps=mm(Ps,T); h=m
        ctx.cap=m2
        X2,Y2=ext(X,m2),ext(Y,m2); a,b=F.F(X2,Y2); a,b=asS(a,m2)*sg,asS(b,m2)*sg
        rx=ext(a-ext(X2.derivative(),m2),m2-1); ry=ext(b-ext(Y2.derivative(),m2),m2-1)
        q=[ext(v,m2-1) for v in Ps]; u=ext((q[0]*rx+q[1]*ry).integral(),m2); v=ext((q[2]*rx+q[3]*ry).integral(),m2); f=[ext(w,m2) for w in Ph]
        X=X2+f[0]*u+f[1]*v; Y=Y2+f[2]*u+f[3]*v; m=m2
    return co(X,N),co(Y,N)
def horner(c,t):
    r=arb(0)
    for a in reversed(c): r=r*t+a
    return r
def dhorner(c,t):
    r=arb(0)
    for k in range(len(c)-1,0,-1): r=r*t+c[k]*k
    return r
class Orbit:
    """integrates and stops at vertical sections"""
    def __init__(s,F,N=None): s.F=F; s.N=N or int(ctx.prec*0.9); s.steps=0
    def step(s,x,y,sg):
        X,Y=series(s.F,x.mid(),y.mid(),s.N,sg); N=s.N; tol=arb(2)**(12-ctx.prec)
        h=None
        for k in (N-1,N-2,N-3):
            m=max(abs(X[k].mid()),abs(Y[k].mid()),key=lambda z: float(z.log()) if z>0 else -1e9)
            if m>0:
                g=((tol/m).log()/k).exp(); h=g if h is None or g<h else h
        if h is None or h>4: h=arb(4)
        return X,Y,h.mid()
    def go(s,x,y,sg,secs,nmax=4000,box=60):
        """secs: name->(xs,ylo,yhi). returns name,y,crossing direction, x,y after the step"""
        for n in range(nmax):
            X,Y,h=s.step(x,y,sg); s.steps+=1; x1=horner(X,h).mid(); y1=horner(Y,h).mid(); best=None
            for nm,(xs,lo,hi) in secs.items():
                if (x-xs)*(x1-xs)<0:
                    a,b=arb(0),h; t=h*(xs-x)/(x1-x); t=t.mid(); s0=1 if x>xs else -1
                    for it in range(300):
                        f=(horner(X,t)-xs).mid()
                        if f*s0>0: a=t
                        else: b=t
                        d=dhorner(X,t).mid(); tn=(t-f/d).mid() if d!=0 else ((a+b)/2).mid()
                        if not (a<=tn and tn<=b): tn=((a+b)/2).mid()
                        if abs(tn-t)<=h*arb(2)**(14-ctx.prec): t=tn; break
                        t=tn
                    yy=horner(Y,t).mid()
                    if lo<yy and yy<hi and (best is None or t<best[0]): best=(t,nm,yy,1 if x1>x else -1)
            if best: return best[1],best[2],best[3],x1,y1
            x,y=x1,y1
            if abs(x)>box or abs(y)>box*20: return 'exit',y,0,x,y
        return 'max',y,0,x,y
def saddle(F,x,y):
    x,y=arb(x),arb(y)
    for it in range(80):
        a,b=F.F(x,y); J=F.J(x,y); D=J[0]*J[3]-J[1]*J[2]; dx=((J[3]*a-J[1]*b)/D).mid(); dy=((-J[2]*a+J[0]*b)/D).mid(); x=(x-dx).mid(); y=(y-dy).mid()
        if abs(dx)+abs(dy)<arb(2)**(10-ctx.prec): break
    J=[v.mid() if hasattr(v,'mid') else arb(v) for v in F.J(x,y)]; T=J[0]+J[3]; D=J[0]*J[3]-J[1]*J[2]; R=(T*T/4-D).sqrt()
    return dict(x=x,y=y,J=J,mm=(T/2-R).mid(),mp=(T/2+R).mid(),det=D)
def separatrix(F,s,kind,xdir,K=None):
    """point on the separatrix of the saddle s (kind 'u'/'s') on the side xdir, by the parametrisation method: lam*u*(d/du)(X,Y)=(P,Q)(X,Y)"""
    lam=s['mp'] if kind=='u' else s['mm']; J=s['J']; K=K or max(40,ctx.prec//5)
    e=(J[1],lam-J[0]) if abs(J[1])>abs(J[2]) else (lam-J[3],J[2]); n=(e[0]*e[0]+e[1]*e[1]).sqrt(); sg=1 if e[0]*xdir>0 else -1
    X=[s['x'],(sg*e[0]/n).mid()]; Y=[s['y'],(sg*e[1]/n).mid()]
    for k in range(2,K):
        ctx.cap=k+1; a,b=F.F(arb_series(X+[arb(0)],k+1),arb_series(Y+[arb(0)],k+1)); a,b=a[k].mid(),b[k].mid()   # coefficient k with X_k=Y_k=0
        A,B,C,D=k*lam-J[0],-J[1],-J[2],k*lam-J[3]; de=A*D-B*C; X.append(((D*a-B*b)/de).mid()); Y.append(((-C*a+A*b)/de).mid())
    m=max(abs(X[-1]),abs(Y[-1]),abs(X[-2]),abs(Y[-2]),key=lambda z: float(z.log()) if z>0 else -1e9); u=((arb(2)**(8-ctx.prec)/m).log()/(K-2)).exp()/2; u=u.mid()
    return horner(X,u).mid(),horner(Y,u).mid()
