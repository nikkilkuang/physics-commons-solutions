# Independent count of regular decaying solutions of the GAUGE-FIXED operator L_S k = DEin(k) - 1/2 Lie_{div k} g on Schwarzschild (M=1)
# spectral collocation in x=2/r in [0,1]; unknowns A=x*At etc. (decay), I=It ; smooth at horizon x=1.  No boundary conditions are imposed by hand.
import sympy as sp, numpy as np, sys
r,L=sp.symbols('r L',positive=True); x=sp.Symbol('x')
f=1-2/r; fp=sp.diff(f,r)
def build(l):
    LL=l*(l+1)
    A,B,I,J,G,P,Q=[sp.Function(n)(r) for n in 'A B I J G P Q'.split()]
    if l==0: I=sp.Integer(0)
    if l<=1: G=sp.Integer(0)
    D=lambda e,n=1: sp.diff(e,r,n)
    h=sp.Rational(1,2)
    Ett=f*D(J,2)+(3*f/r+fp/2)*D(J)-h*(LL-2)/r**2*J-f/r*D(B)-(f/r**2+fp/r+h*LL/r**2)*B+LL*(f/r**2*D(I)+(f/r+fp/2)*I/r**2-f/2*D(G,2)-(3*f/(2*r)+fp/4)*D(G))
    Err=2*f/r*D(A)-LL/r**2*A+(f/r+fp/2)*D(J)-h*(LL-2)/r**2*J-(f/r**2+fp/r)*B+LL*((f/r+fp/2)*I/r**2-(f/(2*r)+fp/4)*D(G))
    Erth=-D(A)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-I/r**2-D(J)/2+D(G)/2
    EO=f*D(A,2)+(f/r+3*fp/2)*D(A)-LL/r**2*A-(f/(2*r)+fp/4)*D(B)-(f/r**2+fp/r+h*(LL-2)/r**2)*B+f/2*D(J,2)+(f/r+fp/2)*D(J)+LL*(f/r**2*D(I)+fp/r**2*I-f/2*D(G,2)-(f/r+fp/2)*D(G))
    Etf=(-A-B/2+f*D(I)+fp*I)/r**2-f/2*D(G,2)-(f/r+fp/2)*D(G)
    a=LL*G/r-LL*I/r**2-A*fp/f+B*fp/(2*f)+D(B)+2*B/r-2*J/r
    b=(1-LL)*G+fp*I+J+f*D(I)+2*I*f/r if l>0 else sp.Integer(0)
    ev=[(Ett-fp*a/2)*f*r**3,(Err-f*D(a)-fp*a/2)*f*r**3]
    if l==0:
        ev+= [(EO-f/r*a)*r**3]; un=[A,B,J]; sc=[x,x,x]
    elif l==1:
        ev+= [(Erth-(a+D(b)-2*b/r)/2)*f*r**2,((EO-Etf)-(f/r*a-b/r**2))*r**3]; un=[A,B,I,J]; sc=[x,x,1,x]
    else:
        ev+= [(Erth-(a+D(b)-2*b/r)/2)*f*r**2,(EO-f/r*a)*r**3,(Etf-b/r**2)*r**3]; un=[A,B,I,J,G]; sc=[x,x,1,x,x]
    Ph=P-r**2*D(Q)
    if l>=2:
        pp=(2-LL)*Q/r**2+P*fp/r**2+f*D(P)/r**2+2*P*f/r**3
        od=[(h*(LL-2)/r**2*Ph-r**2*D(pp)/2)*r**2,(D(f*Ph)/(2*r**2)-pp/2)*r**3]; uo=[P,Q]; so=[1,x]
    elif l==1:
        pp=P*fp/r**2+f*D(P)/r**2+2*P*f/r**3
        od=[(-r**2*D(pp)/2)*r**2]; uo=[P]; so=[1]
    else: od=[];uo=[];so=[]
    return (ev,un,sc),(od,uo,so)
def coeffs(eqs,un,sc):
    # substitute u = sc(x)*w(x), r=2/x ; return coefficient functions c[e][u][order](x)
    W=[sp.Function('w%d'%i)(x) for i in range(len(un))]
    res=[]
    w=[sp.Symbol('w%d_%d'%(i,j)) for i in range(len(un)) for j in range(3)]
    for e in eqs:
        row=[]
        e=sp.expand(e)
        for i,u in enumerate(un):
            c0=e.coeff(sp.diff(u,r,2)); c1=e.coeff(sp.diff(u,r)); 
            c_=sp.expand(e-0)
            c00=sp.expand(e).subs(sp.diff(u,r,2),0).subs(sp.diff(u,r),0).coeff(u)
            # u=s*w; d/dr = -(x^2/2) d/dx
            s=sp.sympify(sc[i]); wf=W[i]
            d1=lambda q: -(x**2/2)*sp.diff(q,x)
            uu=s*wf; u1=d1(uu); u2=d1(u1)
            ex=sp.expand(sp.simplify((c0.subs(r,2/x))*u2+(c1.subs(r,2/x))*u1+(c00.subs(r,2/x))*uu))
            q2=sp.simplify(ex.coeff(sp.diff(wf,x,2))); q1=sp.simplify(ex.coeff(sp.diff(wf,x))); 
            q0=sp.simplify(ex.subs(sp.diff(wf,x,2),0).subs(sp.diff(wf,x),0).coeff(wf))
            row.append([sp.lambdify(x,sp.cancel(q),'numpy') for q in (q0,q1,q2)])
        res.append(row)
    return res

from numpy.polynomial import chebyshev as Ch
def sing(co,N,nu,fac=3,ret=False):
    ne=fac*(N+1); y=np.cos(np.pi*(np.arange(ne)+.5)/ne); xs=(y+1)/2; n=N+1
    T0=np.zeros((ne,n));T1=T0.copy();T2=T0.copy()
    for j_ in range(n):
        c=np.zeros(n); c[j_]=1
        T0[:,j_]=Ch.chebval(y,c); T1[:,j_]=2*Ch.chebval(y,Ch.chebder(c)) if j_>0 else 0; T2[:,j_]=4*Ch.chebval(y,Ch.chebder(c,2)) if j_>1 else 0
    M=np.zeros((nu*ne,nu*n))
    for e in range(len(co)):
        for i in range(nu):
            fs=[np.broadcast_to(np.asarray(g_(xs),float),xs.shape) for g_ in co[e][i]]
            M[e*ne:(e+1)*ne,i*n:(i+1)*n]=fs[0][:,None]*T0+fs[1][:,None]*T1+fs[2][:,None]*T2
    M/=np.sqrt(ne)
    S=np.tile(1/(1.+np.arange(n))**2,nu)
    U,s,Vt=np.linalg.svd(M*S[None,:],full_matrices=False)
    if ret: return s,(Vt[-1]*S).reshape(nu,n)
    return s
for l in range(0,8):
    (ev,un,sc),(od,uo,so)=build(l)
    ce=coeffs(ev,un,sc)
    out=[]
    for N in (24,40,60,80):
        s=sing(ce,N,len(un)); out.append('N=%d: '%N+' '.join('%.2e'%v for v in s[-3:][::-1]))
    print('l=%d even  smallest sing. values  '%l,' | '.join(out),flush=True)
    if od:
        co=coeffs(od,uo,so)
        out=[]
        for N in (24,40,60,80):
            s=sing(co,N,len(uo)); out.append('N=%d: '%N+' '.join('%.2e'%v for v in s[-3:][::-1]))
        print('l=%d odd   smallest sing. values  '%l,' | '.join(out),flush=True)

# identify the l=1 null vector with T^(v): A=(r-1)'*f'/2..., compare
(ev,un,sc),_=build(1); ce=coeffs(ev,un,sc)
s,v=sing(ce,40,4,ret=True)
xx=np.linspace(0.02,1,7); rr=2/xx
vals=np.array([Ch.chebval(2*xx-1,v[i]) for i in range(4)]) ; vals=vals*np.array([xx,xx,np.ones_like(xx),xx])
# T=Lie_{d phi}, phi=(r-1)Y : xi=dphi = Y dr+(r-1)dY => a=1,b=r-1 : A=f'/2,B=f',I=1+1-2(r-1)/r=2/r, J=2f/r-2(r-1)/r^2=-2/r^2
fp_=2/rr**2
Tm=np.array([fp_/2,fp_,2/rr,-2/rr**2])
print('ratio of numerical null vector to T^(v) (constant expected):'); print((vals/Tm).round(10))
