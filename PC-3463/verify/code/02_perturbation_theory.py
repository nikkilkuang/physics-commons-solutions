"""Slow-rotation perturbation theory about non-extremal RNT through third order, general Chern-Simons coupling lambda.
   Derives (from L_eff = P K - F w/P) and prints: h2, W=F2-P2, F2, P2 and the third-order source S3 = S31*l + S30,
   and saves them in pert.pkl.  Everything is exact (sympy, field Q(u,v,lambda)(x)[l]).  h2 was found by an ansatz (rational + rational*l) and
   is verified here against all four second-order equations."""
import sympy as sp, pickle, time
from cas import *
t0=time.time()
al=sp.Symbol('alpha'); f=De/x**2
Fn={n:sp.Function(n)(x) for n in ['F','B','P','A','b']}
F,B,P,A,b=[Fn[n] for n in ['F','B','P','A','b']]; J=sp.Symbol('J'); D=lambda g: sp.diff(g,x)
# a = sqrt3 b, Q = sqrt3 q/8, kappa = 2 lam/sqrt3
K=D(F)*D(B)/(2*F*B)+D(F)*D(A)/(F*A)+D(A)*D(B)/(A*B)+D(A)**2/(2*A**2)-6*D(b)**2/B
w=-B*(2*A-B/2)+(J+R_(3,2)*q*b-8*lam*b**3)**2/(2*B)+6*(q/8-2*lam*b**2)**2+6*B*b**2
Leff=P*K-F*w/P
EL=lambda y: sp.diff(Leff,y)-D(sp.diff(Leff,D(y)))
eq={n:EL(Fn[n]) for n in ['F','B','A','P','b']}
F2,h2f,P2,b3=[sp.Function(n)(x) for n in ['F2','h2','P2','b3']]
sub={F:f*(1+al**2*F2),B:x/4*(1+al**2*h2f),A:x/4,P:De/4*(1+al**2*P2),b:al*b1+al**3*b3}
def order(e,k):
    e=e.subs(J,al*J1).subs(sub).doit()
    return sp.diff(e,al,k).subs(al,0)/sp.factorial(k)
print('order 0 :',[sp.simplify(order(eq[n],0)) for n in ['F','B','A','P']])
print('order 1 (b-eq):',sp.simplify(order(eq['b'],1)))
o2={n:sp.numer(sp.together(sp.simplify(order(eq[n],2)))) for n in ['F','P','B','A']}
o3=sp.simplify(order(eq['b'],3))
print('expanded %.0fs'%(time.time()-t0))
def lin(e,unk):
    """e linear in functions unk and derivatives (sympy) -> dict {(name,order):coef}, source"""
    e=sp.expand(e); c={}
    for g in unk:
        for k in (2,1):
            c[(str(g.func),k)]=can(sp.diff(e,sp.Derivative(g,(x,k)) if k>1 else sp.Derivative(g,x)))
        e0=e.subs({sp.Derivative(g,(x,2)):0,sp.Derivative(g,x):0}); c[(str(g.func),0)]=can(sp.diff(e0,g))
    z=e
    for g in unk: z=z.subs({sp.Derivative(g,(x,2)):0,sp.Derivative(g,x):0}).subs(g,0)
    return c,can(z)
def evalin(c,src,dat):
    r=[src]
    for (n,k),co in c.items():
        if co==0: continue
        g=dat[n]
        for _ in range(k): g=der(g)
        r=add(r,scal(co,g))
    return r
lins={n:lin(o2[n],[F2,h2f,P2]) for n in o2}
def resint(A):
    A=list(norm(A)); out=[0]
    def split(r):
        rat,res=0,{0:0,xm:0,xp:0}
        for t in sp.Add.make_args(sp.apart(sp.together(r),x)):
            t=can(t); n,d=sp.fraction(t); m=sp.Poly(d,x).degree()
            if m==0: rat+=sp.integrate(sp.expand(n/d),x); continue
            for c in res:
                cst=can(t*(x-c)**m)
                if not cst.has(x):
                    if m==1: res[c]+=cst
                    else: rat+=cst*(x-c)**(1-m)/(1-m)
                    break
            else: raise ValueError(t)
        return can(rat),*[can(res[c]) for c in (0,xm,xp)]
    while True:
        k=len(A)-1; r,r0,rm,rp=split(A[k]); assert rp==0 and can(r0+rm)==0,('does not close',k,r0,rm,rp)
        out=add(out,[0]*k+[r]); out=add(out,[0]*(k+1)+[rm/(k+1)])
        if k==0: return norm(out)
        A[k-1]=can(A[k-1]-k*r*dl); A.pop()
def liminf(A):
    ls=-sum(xm**k/(k*x**k) for k in range(1,8)); return sp.limit(sp.together(sum(c*ls**k for k,c in enumerate(A))),x,sp.oo)
cF,sF=lins['F']; cP,sP=lins['P']
# F-eq + P-eq :  3x^4 Delta (F2'-P2') - x^5 Delta h2'' + sources = 0
W1=add(scal(-cF[('h2',2)]/(3*x**4*De),der(der(h2))),[-(sF+sP)/(3*x**4*De)])
chk=can(cF[('h2',1)]+cP[('h2',1)]); chk2=can(cF[('F2',0)]+cP[('F2',0)]); print('structure checks (0,0):',chk,chk2)
W=resint(W1); W=add(W,[-liminf(W)])                                   # W=F2-P2 -> 0 at infinity (F->1, G->1)
# P-eq as equation for F2 with P2=F2-W :  3 x^5 (Delta/x F2)' + ... = 0
R=add([-sP],scal(-cP[('h2',1)],der(h2))); R=add(R,scal(-cP[('h2',0)],h2)); R=add(R,scal(cP[('P2',0)],W)); R=scal(1/(3*x**5),R)
Gc=resint(R); Gp=sum(can(c).subs(x,xp)*lp**k for k,c in enumerate(Gc))
F2=scal(x/De,add(Gc,[-Gp])); P2=add(F2,W,-1)
dat={'F2':F2,'h2':h2,'P2':P2}
for n in ['F','P','B','A']: print('second-order residual of',n,'equation:',evalin(*lins[n],dat))
fac=lambda A:[sp.factor(c) for c in A]
print('h2 =',fac(h2)); print('W  =',fac(W)); print('(Delta/x)F2 + const =',fac(Gc))
# third-order b equation
g=sp.Function('b3')(x); e=sp.expand(sp.numer(sp.together(o3))); 
fs=[sp.Function(n)(x) for n in ['F2','h2','P2']]
z={sp.Derivative(k,x):0 for k in fs}; 
def coeff_of(e,g,k):
    if k==2: return can(sp.diff(e,sp.Derivative(g,(x,2))))
    e=e.subs(sp.Derivative(g,(x,2)),0)
    if k==1: return can(sp.diff(e,sp.Derivative(g,x)))
    return can(sp.diff(e.subs(sp.Derivative(g,x),0),g))
c2,c1,c0=[coeff_of(e,g,k) for k in (2,1,0)]
nrm=can(c2/(De/x)); print('b3 operator check (0,0):',can(c1/nrm-sp.diff(De/x,x)),can(c0/nrm-(-1/x-3*q**2/x**3+2*lam*q/x**2)))
src=e.subs({sp.Derivative(g,(x,2)):0,sp.Derivative(g,x):0}).subs(g,0)
zero={sp.Derivative(k,x):0 for k in fs}
S0=can(src.subs(zero).subs({k:0 for k in fs})); S3=[-S0/nrm]
for k in fs:
    d1=can(sp.diff(src,sp.Derivative(k,x))); d0=can(sp.diff(src.subs(zero),k)); n=str(k.func)
    S3=add(S3,scal(-d1/nrm,der(dat[n]))); S3=add(S3,scal(-d0/nrm,dat[n]))
S3=fac(S3); print('S31 =',S3[1]); print('S30 =',S3[0]); print('ell-degree of S3:',len(S3)-1)
pickle.dump({'h2':h2,'W':W,'Gc':Gc,'Gp':Gp,'F2':F2,'P2':P2,'S3':S3},open('pert.pkl','wb')); print('time %.0fs'%(time.time()-t0))
