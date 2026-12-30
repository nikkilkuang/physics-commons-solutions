# Uniform invertibility test: gauge-fixed operator L k = DEin(k)+3k-1/2 Lie_{div k} g on exact Schwarzschild-de Sitter f=1-2m/r-r^2,
# mode l, weighted norms r^{-nu}|k| and r^{2-nu}|Lk| in L^2(dt), t=log r. min ratio over regular tensors, as m->0.
import sympy as sp, numpy as np, sys
from numpy.polynomial import chebyshev as Ch
r,m=sp.symbols('r m',positive=True)
f=1-2*m/r-r**2; fp=sp.diff(f,r); h=sp.Rational(1,2); Lam=3
def build(l,f=f):
    fp=sp.diff(f,r)
    LL=l*(l+1)
    A,B,I,J,G=[sp.Function(n)(r) for n in 'A B I J G'.split()]
    if l==0: I=sp.Integer(0)
    if l<=1: G=sp.Integer(0)
    D=lambda e,n=1: sp.diff(e,r,n)
    Ett=f*D(J,2)+(3*f/r+fp/2)*D(J)-h*(LL-2)/r**2*J-f/r*D(B)-(f/r**2+fp/r+h*LL/r**2)*B+LL*(f/r**2*D(I)+(f/r+fp/2)*I/r**2-f/2*D(G,2)-(3*f/(2*r)+fp/4)*D(G))
    Err=2*f/r*D(A)-LL/r**2*A+(f/r+fp/2)*D(J)-h*(LL-2)/r**2*J-(f/r**2+fp/r)*B+LL*((f/r+fp/2)*I/r**2-(f/(2*r)+fp/4)*D(G))
    Erth=-D(A)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-I/r**2-D(J)/2+D(G)/2
    EO=f*D(A,2)+(f/r+3*fp/2)*D(A)-LL/r**2*A-(f/(2*r)+fp/4)*D(B)-(f/r**2+fp/r+h*(LL-2)/r**2)*B+f/2*D(J,2)+(f/r+fp/2)*D(J)+LL*(f/r**2*D(I)+fp/r**2*I-f/2*D(G,2)-(f/r+fp/2)*D(G))
    Etf=(-A-B/2+f*D(I)+fp*I)/r**2-f/2*D(G,2)-(f/r+fp/2)*D(G)
    a=LL*G/r-LL*I/r**2-A*fp/f+B*fp/(2*f)+D(B)+2*B/r-2*J/r
    b=(1-LL)*G+fp*I+J+f*D(I)+2*I*f/r if l>0 else sp.Integer(0)
    Fa=D(a) # derivative of a
    eqs=[(Ett-fp*a/2),(Err-f*Fa-fp*a/2)]
    if l==0: eqs+=[EO-f/r*a]; un=[A,B,J]
    elif l==1: eqs+=[(Erth-(a+D(b)-2*b/r)/2),(EO-Etf)-(f/r*a-b/r**2)]; un=[A,B,I,J]
    else: eqs+=[(Erth-(a+D(b)-2*b/r)/2),(EO-f/r*a),(Etf-b/r**2)]; un=[A,B,I,J,G]
    co=[[[sp.lambdify((r,m),sp.simplify(sp.expand(e).coeff(sp.diff(u,r,2))),'numpy'),
          sp.lambdify((r,m),sp.simplify(sp.expand(e).coeff(sp.diff(u,r))),'numpy'),
          sp.lambdify((r,m),sp.simplify(sp.expand(e).subs(sp.diff(u,r,2),0).subs(sp.diff(u,r),0).coeff(u)),'numpy')] for u in un] for e in eqs]
    return co,un
def ratio(co,l,mv,nu,N=120,ne=None,nev=3,roots=None):
    if roots is None:
        rt=np.roots([-1,0,1,-2*mv]); rt=np.sort(rt[rt>0].real); rb,rc=rt[0],rt[1]
        # refine
        for _ in range(5):
            for i in (0,1): rt[i]-= (rt[i]-2*mv-rt[i]**3)/(1-3*rt[i]**2)
        rb,rc=rt
    else: rb,rc=roots
    a_,b_=np.log(rb),np.log(rc)
    ne=ne or 4*N
    y=np.cos(np.pi*(np.arange(ne)+.5)/ne); wq=np.pi/ne*np.sqrt(1-y**2)*(b_-a_)/2
    t=a_+(y+1)/2*(b_-a_); R=np.exp(t); n=N+1; dy=2/(b_-a_)
    T0=np.zeros((ne,n));T1=T0.copy();T2=T0.copy()
    for j in range(n):
        c=np.zeros(n);c[j]=1
        T0[:,j]=Ch.chebval(y,c)
        if j>0: T1[:,j]=dy*Ch.chebval(y,Ch.chebder(c))
        if j>1: T2[:,j]=dy**2*Ch.chebval(y,Ch.chebder(c,2))
    nu_=len(co[0])
    # unknown: physical frame component  A,B,J,G = r^nu * v ; I = r^(1+nu) * v ; d/dr = (1/r) d/dt
    rows=[];V=[]
    ff=1-2*mv/R-R**2 if roots is None else 1-R**2
    sq=np.sqrt(np.abs(ff))
    big=[]
    for e in range(len(co)):
        blk=[]
        for i in range(nu_):
            p=nu+(1 if (nu_>=4 and i==2) else 0)
            c2,c1,c0=[np.broadcast_to(np.asarray(g_(R,mv),float),R.shape) for g_ in co[e][i]]
            # u=r^p v: u'=r^(p-1)(p v+v_t); u''=r^(p-2)(p(p-1)v+(2p-1)v_t+v_tt)
            q=c0*R**p+c1*p*R**(p-1)+c2*p*(p-1)*R**(p-2); q1=c1*R**(p-1)+c2*(2*p-1)*R**(p-2); q2=c2*R**(p-2)
            # frame norm of the equation component: tautau,rr,O,tf: factor r^2 ; r-theta: physical comp sqrt(f)/r * Erth *r^2
            fac=R**(2-nu)*(sq/R if (nu_>=4 and e==2) else 1)
            blk.append((fac*q)[:,None]*T0+(fac*q1)[:,None]*T1+(fac*q2)[:,None]*T2)
        big.append(np.concatenate(blk,1)*np.sqrt(wq)[:,None])
    M=np.concatenate(big,0)
    Vb=[]
    for i in range(nu_):
        z=[np.zeros((ne,n))]*nu_; z=list(z); z[i]=T0*np.sqrt(wq)[:,None]*((sq[:,None]) if (nu_>=4 and i==2) else 1); Vb.append(np.concatenate(z,1))
    # include H^2-type norm? use L2 only
    Vm=np.concatenate(Vb,0)
    Q,Rm=np.linalg.qr(Vm)
    s=np.linalg.svd(M @ np.linalg.inv(Rm),compute_uv=False)
    return s[-nev:][::-1]
if __name__=='__main__':
    nu=-0.1
    print('de Sitter alone is not of this form (centre r=0), see ds_kernel.py')
    for l in (0,1,2,3,4):
        co,un=build(l)
        for mv in (1e-2,1e-3,1e-4,1e-5,1e-6):
            out=[ratio(co,l,mv,nu,N=N) for N in (60,90)]
            print('l=%d m=%.0e  '%(l,mv),' | '.join(' '.join('%.3e'%v for v in o) for o in out),flush=True)
