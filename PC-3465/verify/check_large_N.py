"""Proposition 3.6 (the exceptional set for large N; E is dense in D).
 (1) symbolic: the limit operator L_inf=(1/2)(4D^2-T)^2-(8/3)D T D, D=-i d/ds, is 8 times the third symmetric power of u''+(T/12)u, for every function T(s);
     w=3-T is the product of two solutions of u''+(T/12)u=0 if (d eta/ds)^2=G, T=1-G'', and 2ww''-w'^2+(T/3)w^2=c0^2=(4/3)(1+a+b)(1+a-2b)(1+b-2a)
 (2) numerical: monodromy of L_inf f=0 over the period 2 I_0 against exp(+-i I_1), exp(+-3i I_1)
 (3) numerical: number of negative eigenvalues of L_N (matrices of exceptional_dense.py) = number of negative eigenvalues of L_inf on functions with f(s+2 I_0)=-exp(-2i n I_0)f(s), at random points of D, N=30...60;
     points at which L_inf has an eigenvalue in (-1/4,1/4) are skipped (close to a zero of the formula the two numbers can differ at finite N)
 (4) numerical: zeros of L_N on the lines a-b=0.1 and 0.05 against (cos 2nI_0+cos I_1)(cos 2nI_0+cos 3I_1)=0; the deviation has to decrease like 1/n^2  (N=11: b>=0.01, N=21: b>=0.1, N=41: b>=0.25)
 (5) the curve C_2 (I_0=2 pi) through (1/4,1/4): (a,b)=m(e)^2/4 (1+e,1-e); I_1 on it, and n_-(L_N) constant along it for N<=60 [N]
 (6) part (d), exact rational arithmetic: series in e of w, f, h, k_0 and their norms for |e|<=1/200, lower bounds for |c(n,l;1/4)|, and the comparison of the two; the constants of the tail bound are closed expressions evaluated in floating point"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys, numpy as np, sympy as sp
from fractions import Fraction as Fr
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from exceptional_dense import mats, nneg, k2
ok=True
def test(name,c):
    global ok
    ok&=bool(c); print(('ok   ' if c else 'FAIL ')+name,flush=True)
# (1)
s=sp.symbols('s'); T=sp.Function('T')(s); u,v,f=[sp.Function(n)(s) for n in 'uvf']; D=lambda x,n=1: sp.diff(x,s,n); R=sp.Rational
Linf=lambda f: R(1,2)*(4*D(4*D(f,2)+T*f,2)+T*(4*D(f,2)+T*f))+R(8,3)*D(T*D(f))
test("L_inf=8[f''''+(5/6)(Tf')'+(T^2/16+T''/4)f]",sp.expand((Linf(f)/8-(D(f,4)+R(5,6)*D(T*D(f))+(T**2/16+D(T,2)/4)*f)).doit())==0)
def red(e):
    for _ in range(3):
        for g in (u,v):
            for n in (4,3,2): e=e.subs(D(g,n),D(-T*g/12,n-2)).doit()
    return sp.expand(e)
test("u^3,u^2v,uv^2,v^3 solve L_inf f=0 if u,v solve u''+(T/12)u=0",all(red(sp.expand(Linf(w).doit()))==0 for w in (u**3,u**2*v,u*v**2,v**3)))
a,b,x=sp.symbols('a b x'); G=(1-x**2)*((1+x)*a+(1-x)*b)/2; Tx=1-sp.diff(G,x,2); w=3-Tx; w2=sp.diff(w,x,2)*G+sp.diff(w,x)*sp.diff(G,x)/2
test("w=3-T: w'''+(T/3)w'+(T'/6)w=0",sp.expand(sp.diff(w2,x)+Tx/3*sp.diff(w,x)+sp.diff(Tx,x)*w/6)==0)
test("2ww''-w'^2+(T/3)w^2=(4/3)(1+a+b)(1+a-2b)(1+b-2a)",sp.expand(2*w*w2-sp.diff(w,x)**2*G+Tx/3*w**2-R(4,3)*(1+a+b)*(1+a-2*b)*(1+b-2*a))==0)
# integrals
def I01(a,b):
    g=lambda t:((1+np.sin(t))*a+(1-np.sin(t))*b)/2; I=lambda h: quad(h,-np.pi/2,np.pi/2,epsabs=1e-13,epsrel=1e-13)[0]
    return I(lambda t:g(t)**-.5),(4/3*(1+a+b)*(1+a-2*b)*(1+b-2*a))**.5*I(lambda t:g(t)**-.5/(2-a-b-3*(a-b)*np.sin(t)))
rng=np.random.default_rng(7); P=[]
while len(P)<12:
    q=rng.uniform(.06,.95,2)
    if k2(*q)>.02: P.append(tuple(q))
# (2)
def mono(a,b,I0):
    dG=lambda x:-x*((1+x)*a+(1-x)*b)+(1-x*x)*(a-b)/2
    def F(s,y):
        T=1+a+b+3*(a-b)*y[0]; Tp=3*(a-b)*y[1]; U,Up,W,Wp=y[2:].reshape(4,4); Upp=(W-T*U)/4; return np.concatenate([[y[1],dG(y[0])/2],Up,Upp,Wp,(-(16/3)*(T*Upp+Tp*Up)-T*W)/4])
    return np.linalg.eigvals(solve_ivp(F,(0,2*I0),np.concatenate([[-1,0],np.eye(4).ravel()]),rtol=1e-11,atol=1e-12,method='DOP853').y[2:,-1].reshape(4,4))
d=0
for q in P[:6]:
    I0,I1=I01(*q); mu=mono(*q,I0); d=max([d]+[min(abs(m-np.exp(1j*k*I1)) for k in (1,-1,3,-3)) for m in mu]+[min(abs(m-np.exp(1j*k*I1)) for m in mu) for k in (1,-1,3,-3)])
test('Floquet multipliers of L_inf f=0 are exp(+-i I_1), exp(+-3i I_1): largest deviation %.0e at 6 random points'%d,d<1e-4)
# (3)
def nlim(a,b,I0,n,J=60):
    M=4000; th=np.pi*(np.arange(M)+.5)/M; ph=np.linspace(0,np.pi,4001); g=1/np.sqrt((a+b-(a-b)*np.cos(ph))/2); c=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(ph))]); Tth=1+a+b-3*(a-b)*np.cos(np.interp(th*c[-1]/np.pi,c,ph))
    k=np.array([np.mean(Tth*np.cos(j*th)) for j in range(2*J+1)]); i=np.arange(-J,J+1); l0=round(n*I0/np.pi-.5); p=np.pi/I0*(l0+i+.5)-n; That=k[abs(i[:,None]-i)]; S=np.diag(4*p*p)-That; e=np.linalg.eigvalsh(S@S/2-(8/3)*p[:,None]*That*p); return int((e<0).sum()),abs(e).min()
bad=tot=skip=0
for q in P:
    I0,I1=I01(*q)
    for N in (30,41,52,60):
        n=N-1; m,e=nlim(*q,I0,n); M=int(1.6*N/np.sqrt(min(q)))+30
        if e<.25: skip+=1; continue
        tot+=1; bad+=nneg(N,mats(*q,M),M)!=m
test('n_-(L_N)=n_-(L_inf) at 12 random points, N=30,41,52,60, if L_inf has no eigenvalue in (-1/4,1/4): %d comparisons, %d disagree (%d skipped)'%(tot,bad,skip),tot>15 and bad==0)
# (4)
nm=lambda N,a,b: (lambda M:nneg(N,mats(a,b,M),M))(int(1.6*N/np.sqrt(min(a,b)))+30); dev={}
for d_ in (.1,.05):
    hi=brentq(lambda q:k2(q+d_,q),.35,.99)-1e-6 if k2(.35+d_,.35)>0 else brentq(lambda q:k2(q+d_,q),.1,.35)-1e-6
    for N,lo in ((11,.01),(21,.1),(41,.25)):
        n=N-1; X=np.linspace(lo,hi,400); J0=[I01(q+d_,q)[0] for q in X]; npt=int(n*(J0[0]-J0[-1])/.08); g=np.interp(np.linspace(J0[0],J0[-1],npt),J0[::-1],X[::-1]); vv=[nm(N,q+d_,q) for q in g]; Z=[]      # equidistant in n I_0, step 0.08
        for i in range(len(g)-1):
            if vv[i]!=vv[i+1]:
                y0,y1=g[i],g[i+1]
                for _ in range(22):
                    z=(y0+y1)/2
                    if nm(N,z+d_,z)==vv[i]: y0=z
                    else: y1=z
                Z.append((y0+y1)/2)
        h=lambda q,j:(lambda I0,I1:np.cos(2*n*I0)+np.cos(j*I1))(*I01(q+d_,q)); gg=np.concatenate([np.linspace(.8*lo,lo,20)[:-1],np.interp(np.linspace(J0[0],J0[-1],4*npt),J0[::-1],X[::-1])]); FZ=[]
        for j in (1,3):
            hv=[h(q,j) for q in gg]; FZ+=[brentq(h,gg[i],gg[i+1],args=(j,)) for i in range(len(gg)-1) if hv[i]*hv[i+1]<0]
        D_=[(min(abs(z-y) for y in FZ)*n*n,z+d_) for z in Z]; dev.setdefault(d_,[]).append(max(D_)[0]); print('     a-b=%g, N=%d, %.2f<=b<=%.3f: %d zeros of L_N; n^2*(largest distance to a zero of the formula)=%.4f (at a=%.4f)'%(d_,N,lo,hi,len(Z),*max(D_)),flush=True)
test('zeros of L_N: distance to the zeros of the asymptotic formula less than 0.16/n^2',all(max(v)<.16 for v in dev.values()))
# (5)
m=lambda e: quad(lambda t:(1-e*np.cos(t))**-.5,0,np.pi,epsabs=1e-13)[0]/np.pi; C=lambda e:(m(e)**2/4*(1+e),m(e)**2/4*(1-e)); E=np.linspace(0,.5,26); Q=[C(e) for e in E if k2(*C(e))>0]; I=[I01(*q) for q in Q]
test('C_2: I_0=2 pi for (a,b)=m(e)^2/4 (1+e,1-e), %d points, a-b up to %.3f'%(len(Q),Q[-1][0]-Q[-1][1]),max(abs(i[0]-2*np.pi) for i in I)<1e-10); r=[i[1]/np.pi for i in I]
test('C_2: I_1/pi from %.4f to %.4f, inside (1,5/3), so (1+cos I_1)(1+cos 3I_1)>0'%(r[0],r[-1]),min(r)>1 and max(r)<5/3)
t={N:{nm(N,*q) for q in Q[::2]} for N in range(2,61)}; test('C_2: n_-(L_N) is the same at every second of these points for every N=2...60 [N]',all(len(v)==1 for v in t.values()))
# (6) exact arithmetic: power series in e with polynomial coefficients in x=-cos(theta); (1-x^2) eta_x^2=m(e)^2 (1-eta^2)(1+e eta)
K=6; x_,e_=sp.symbols('x e'); Po=lambda q: sp.Poly(q,x_,domain='QQ'); X1=Po(x_); W1=Po(1-x_**2)
def mul(A,B): return [sum((A[i]*B[k-i] for i in range(k+1)),Po(0)) for k in range(K+1)]
def add(*L): return [sum((l[k] for l in L),Po(0)) for k in range(K+1)]
def sc(c,A): return [q*Po(c) for q in A]
def con(c): return [Po(q) for q in c]
def powr(A,al):                                                   # A=1+O(e): A^al
    B=[Po(1)]+[Po(0)]*K
    for k in range(1,K+1): B[k]=sum((A[i]*B[k-i]*Po(al*i-(k-i)) for i in range(1,k+1)),Po(0))*Po(R(1,k))
    return B
ms=sp.series(sum(sp.rf(R(1,2),i)/sp.factorial(i)*e_**i*(sp.binomial(i,i//2)*R(1,2)**i if i%2==0 else 0) for i in range(K+1)),e_,0,K+1).removeO(); mm=[sp.expand(ms**2).coeff(e_,k) for k in range(K+1)]
et=[X1]+[Po(0)]*K; good=True
for k in range(1,K+1):                                            # order e^k: 2(1-x^2)eta_k'+2x eta_k = known, eta_k=(1-x^2)z_k, z_k a polynomial of degree <=k-1
    de=[q.diff() for q in et]; r=(mul(con(mm),mul(add(con([1]+[0]*K),sc(-1,mul(et,et))),add(con([1]+[0]*K),[Po(0)]+et[:K])))[k]-W1*mul(de,de)[k]); q,rem=sp.div(r,W1); good&=rem.is_zero
    z=sp.symbols('z0:%d'%k); Z=sum(c*x_**i for i,c in enumerate(z)); sol=sp.solve(sp.Poly(sp.expand(2*(1-x_**2)*sp.diff(Z,x_)-2*x_*Z-q.as_expr()),x_).coeffs(),z,dict=True); good&=len(sol)==1; et[k]=W1*Po(Z.subs(sol[0]))
de=[q.diff() for q in et]; res=add(mul([W1]+[Po(0)]*K,mul(de,de)),sc(-1,mul(con(mm),mul(add(con([1]+[0]*K),sc(-1,mul(et,et))),add(con([1]+[0]*K),[Po(0)]+et[:K])))))
test('series of eta(x,e) to order e^%d with m(e)^2=%s+...: equation solved exactly'%(K,'+'.join('%s e^%d'%(c,k) if k else str(c) for k,c in enumerate(mm) if c and k<5)),good and all(q.is_zero for q in res))
Hx=lambda A: [-(W1*q.diff()).diff() for q in A]; Jh=powr(de,R(1,2)); Ji=powr(de,R(-1,2)); ww=sc(R(-1,4),mul(Ji,Hx(Jh))); sg=[c/2 for c in mm]; ep=[0]+sg[:K]; De=[sg[0]-R(1,2)]+sg[1:]                # a+b=m^2/2, a-b=e m^2/2
ff=add(sc(R(3,2),mul(con(ep),et)),sc(-1,ww),sc(R(1,2),con(De))); hh=add(con(De),sc(3,mul(con(ep),et))); Gp=add(sc(-1,mul(et,add(con(sg),mul(con(ep),et)))),sc(R(1,2),mul(con(ep),add(con([1]+[0]*K),sc(-1,mul(et,et))))))
kk=add(mul(ww,ww),sc(-1,mul(con(sg),ww)),sc(-3,mul(con(ep),mul(et,ww))),sc(R(-3,2),mul(con(ep),Gp))); print('     first order in e: w=%s e, f=%s e, h=%s e, k_0=%s e'%tuple(A[1].as_expr() for A in (ww,ff,hh,kk)))
def cheb(q):                                                      # Chebyshev coefficients of a polynomial, exact
    q=q.as_expr(); c={}
    while q!=0:
        d=sp.Poly(q,x_).degree(); l=sp.Poly(q,x_).LC(); c[d]=l/(2**(d-1) if d else 1); q=sp.expand(q-c[d]*sp.chebyshevt(d,x_))
    return c
e0=R(1,200); e1=R(1,20); TAIL=R(33,2)*(e0/e1)**(K+1)/(1-e0/e1)            # |coefficient of e^k|<=16.5 e1^{-k} (Step 6)
nrm=lambda A,wt=lambda k:1: sum(sum(abs(c)*wt(k) for k,c in cheb(q).items())*e0**i for i,q in enumerate(A))+TAIL
W,Fs,HF,FX,Hh,K0=nrm(ww),nrm(ff),nrm(Hx(ff)),nrm(ff,lambda k:k),nrm(hh),nrm(kk); B=[R(26,100),R(102,100),R(205,100),R(102,100),R(153,100),R(52,100)]; print('     bounds for |e|<=1/200, divided by 1/200: w %.4f, f %.4f, Hf %.4f, sqrt(1-x^2)f_x %.4f, h %.4f, k_0 %.4f'%tuple(float(q/e0) for q in (W,Fs,HF,FX,Hh,K0)))
test('|e|<=1/200: sup norms of w, f, Hf, sqrt(1-x^2)f_x, h, k_0 at most (.26, 1.02, 2.05, 1.02, 1.53, .52)/200',all(q<=b*e0 for q,b in zip((W,Fs,HF,FX,Hh,K0),B)))
q3=R(4,5)**R(-1,2); x0=float(1/(1-4/20)**.5-1)/(1-(1/(1-1/20)**.5-1)); j1=3*(np.exp(x0)-1)*4/3*8/9; jh=(1-j1)**-.5; wb=.25*jh*5.54*(1-(1-j1)**.5); em=1.0261**2/40; fb=1.5*em*(1.25+3*(np.exp(x0)-1))+wb+(1.0261**2-1)/4
test('constants of the tail bound for |e|<=1/20: |psi|_3<=%.4f, |J-1|_2<=%.3f, |w|_{5/4}<=%.3f, |f|_{5/4}<=%.3f, |Hf|<=%.1f<=16.5'%(x0,j1,wb,fb,21.8*fb),3*np.exp(x0)<4 and j1<1 and 21.8*fb<=16.5 and max((k*k+(1+2/(25/16-1))*k)*.625**k for k in range(1,80))<5.54 and max(2*k*k*.8**k for k in range(1,200))<21.8 and max(k*(2/3)**k for k in range(1,99))<8/9+1e-12)
W,Fs,HF,FX,Hh,K0=[b*e0 for b in B]
def ev(n,l):
    Y=Fr(4*n*n-l*(l+1),4); return Y,Y*Y+n*n,(Y*Y+Y/2-Fr(3,2)*n*n)**2/2-n*n*(Y-1)**2
def allgap(n,g):                                                  # |c(n,l;1/4)|>=g P^2 for all l (except (1,0)): |Y|<5n exact, |Y|>=5n by the estimate in Step 6
    return all(abs(ev(n,l)[2])>=g*ev(n,l)[1]**2 for l in range(0,6*n+4) if (n,l)!=(1,0)) and ev(n,6*n+4)[0]<-5*n
test('gap: |c(n,l;1/4)|>=(4/25)P^2 for n=1, l>=1; >=(53/2000)P^2 for n=2',allgap(1,Fr(4,25)) and allgap(2,Fr(53,2000)))
nn=sp.symbols('n'); g3=True                                       # n>=3: l=2n-1/2-y, y half-integer, Y=ny-(y^2-1/4)/4, |y|<=19/2
for y2 in range(-9,20,2):
    y=R(y2,2); Y=nn*y-(y*y-R(1,4))/4; PP=Y**2+nn**2; cc=(Y**2+Y/2-R(3,2)*nn**2)**2/2-nn**2*(Y-1)**2; n0=max(3,int(sp.ceiling((y+R(1,2))/2)))
    for sgn in (1,-1):
        p_=sp.Poly(sgn*cc-R(1,25)*PP**2,nn)
        if p_.LC()>0: break
    big=1+max(abs(c/p_.LC()) for c in p_.all_coeffs()); g3&=all(abs(cc.subs(nn,i))>=R(1,25)*PP.subs(nn,i)**2 for i in range(n0,int(big)+2)) and p_.LC()>0
test('gap: |c(n,l;1/4)|>=P^2/25 for all n>=3 (15 polynomials in n, Cauchy root bound)',g3)
def bound(n,s0,v0,y0,h0): sig=2*Fs*y0+(HF/n**2+2*FX*h0)/4+K0/n**2+Hh; return s0*sig+sig**2/2+R(2,3)*((v0+W/n)**2*Hh+R(3,2)*(2*v0*W/n+W**2/n**2))
def sups(n):                                                      # suprema over l, by the exact values for |Y|<5n; for |Y|>=5n: |S0|/P<=1+1/(4n), n|Y-1|/P<=(5+1/n)/26, |Y|/P<=5/(26n), sqrt(l(l+1))/P<=sqrt(l(l+1))/Y^2
    r=[ev(n,l) for l in range(0,6*n+4)]; return tuple(R(q.numerator,q.denominator) for q in (max([abs(Y*Y+Y/2-Fr(3,2)*n*n)/P_ for Y,P_,_ in r]+[1+Fr(1,4*n)]),max([n*abs(Y-1)/P_ for Y,P_,_ in r]+[(5+Fr(1,n))/26]),max([abs(Y)/P_ for Y,P_,_ in r]+[Fr(5,26*n)])))+(sp.sqrt(max(R(l*(l+1))*R(r[l][1].denominator,r[l][1].numerator)**2 for l in range(len(r)))),)
b1,b2=[float(bound(n,*sups(n))) for n in (1,2)]; b3=float(bound(3,R(8,5),R(5,6),R(1,6),R(217,300)))
test('perturbation bound: n=1: %.4f < 0.16, n=2: %.4f < 0.0265, n>=3: %.4f < 0.04'%(b1,b2,b3),b1<.16 and b2<.0265 and b3<.04)
print('ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED'); sys.exit(not ok)
