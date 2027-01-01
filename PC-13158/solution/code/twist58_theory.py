"""Levels of dimension 5/8, weights (9/16,1/16) and (1/16,9/16), in the sector psi -> -psi (odd N, momentum pi +- pi/N): prediction without a new parameter, couplings from the reference fits to the other levels.
E = 5/8 - 1/12 + C1 g + D g^2 - gam^2 (S_O - S_O,0) - [b_T T + b_W W] + b_T^2 TT/2,  T Tbar: e = E + u (E^2-P^2)/4, P=1/2 spin.   Not included: g^3, gam^2 g, gam^4, g12^2, b_T gam^2 and other products
T = sum over the chiralities of h^2-h/4+27/2880;  W: zero mode (J^4) - (5/2) sum_r r^2 alpha_-r alpha_r (zeta regularised), which gives k^4-k^2/2 for vertex operators, 3/128 for 1/16 and -45/128 for 9/16
V=(0,2) or (4,0), dimension Delta=2+w, chiral charges +-k, k^2=Delta.  Chiral correlators in the twisted sector, s=sqrt z:  ground state (1/16) ((1+s)/(1-s))^(k^2) for opposite charges;  excited state sqrt2 alpha_{-1/2}|sigma> (9/16): the same times 1-2(sum k_i z_i^1/2)(sum k_i z_i^-1/2)
first order: C1 = C_sigma (1-2k^2) = -(3+2w) C_sigma,  C_sigma=sqrt2 4^-(2+w)
second order in g: S = 2 4^(-2 Delta) sum_{n>=1} a_n b_n / n,  a_n, b_n: power series in s of the two chiral factors;  analytic continuation in Delta (power divergences removed), check: sigma itself (a=b) against theory.Dv
D = -(S-S_0) - (9/4)((h-1/24)(hbar-1/24)-1/576)/(w-1)   (the pole at w=1 belongs to the flow of u, no pole at w=0: the dimension does not depend on x_p)
second order in gam: the same sums with O = [c11 dJ + c2 J^2 - b/12] exp(iq phi) in either chirality (poly: Wick contractions done numerically), check: sigma against the table of the fits (cpt.py)
Phase: in the diagonal geometry the spin-2 operators O + Obar, (1,2) + (1,-2) become i(O - Obar), i[(1,2) - (1,-2)]. Their expectation values in a state of weights (9/16,1/16) are not zero, so the two degenerate levels get the imaginary parts +-I (units 2 pi/l):
first order  I = gam sqrt2 4^(-x_p) (1/2-x_p) - 8 sqrt2 4^(-(x_p+1/x_p)) g12;  second order  -2 g gam X - 2 g g12 Z  with the cross sums X (V and O) and Z (V and (1,2)), check: sigma against the tables X^V, Z^V of the fits (hpt/cross12.py);
factor 1+uE/2 from T Tbar;  I = N (|phase|-1/2), phase of q relative to exp(iK/2) in units of pi.   Not included: gam^3, gam g^2, contact terms with b_T, b_W.
 V=(0,2) and O generate the operator (1,2) with a logarithm (contained in the flow of g12); the constant that belongs to it is taken from sigma.  V and (1,2) generate O with the pole 1/(2w) (contained in the flow of gam), which is subtracted."""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import json,glob,numpy as np, mpmath as mp
mp.mp.dps=50
def serV(D,M,exc):
    """coefficients of ((1+s)/(1-s))^D (and of this times [1+2D(1-s)^2/s] for the excited state), n=0..M (excited: from n=-1)"""
    b=[mp.mpf(1),2*D]      # f'(1-s^2)=2D f
    for n in range(1,M+3): b.append((2*D*b[n]+(n-1)*b[n-1])/(n+1))
    if not exc: return b[:M+1]
    g=lambda n:b[n] if n>=0 else mp.mpf(0); return [g(n)+2*D*(g(n+1)-2*g(n)+g(n-1)) for n in range(0,M+1)]
def S(D,exc,M=1600,J=14):
    """2 4^(-2D) sum_{n>=1} a_n b_n/n, finite part: partial sums = S + sum_j c_j M^(2D-2-j)"""
    D=mp.mpf(D); a=serV(D,M+1,exc); b=serV(D,M+1,False); t=mp.mpf(0); ms=[2*int(M*(k+J+2)/(4*J+4)) for k in range(J+1)]; o={}
    for n in range(1,M+2):
        t0=t; t+=a[n]*b[n]/n
        if n-1 in ms: o[n-1]=(t0+t)/2      # mean of two partial sums: removes the leading alternating term (singularity at s=-1)
    A=mp.matrix(J+1,J+1); y=mp.matrix(J+1,1)
    for i,m in enumerate(ms):
        A[i,0]=1; y[i]=o[m]
        for j in range(J): A[i,j+1]=(mp.mpf(m)/M)**(2*D-2-j)
    return float(2*mp.mpf(4)**(-2*D)*mp.lu_solve(A,y)[0])
def S0(D,M=1600,J=14):
    """ground state: |z|^Delta |1-z|^(-2 Delta), sum_{n>=0} [(Delta)_n/n!]^2/(2n+Delta), finite part"""
    D=mp.mpf(D); c=mp.mpf(1); t=1/D; ms=[int(M*(k+J+2)/(2*J+2)) for k in range(J+1)]; o={}
    for n in range(1,M+1):
        c*=(D+n-1)/n; t+=c*c/(2*n+D)
        if n in ms: o[n]=t
    A=mp.matrix(J+1,J+1); y=mp.matrix(J+1,1)
    for i,m in enumerate(ms):
        A[i,0]=1; y[i]=o[m]
        for j in range(J): A[i,j+1]=(mp.mpf(m)/M)**(2*D-2-j)
    return float(mp.lu_solve(A,y)[0])
def pole(h,hb,w): return 2.25*((h-1/24)*(hb-1/24)-1/576)/(w-1)      # T Tbar, contained in the flow of u
def Dtw(w,exc): return -(S(2+w,exc)-S0(2+w))-pole(9/16 if exc else 1/16,1/16,w)
def poly(k1,k2,x,d1,d2,exc):
    """chiral correlator of two exponentials with charges k1 (z=1), k2 (z=s^2), dressed (d=True) with c11 dJ + c2 J^2 - b/12, in the ground state or in alpha_{-1/2}|sigma>, divided by ((1-s)/(1+s))^(k1 k2) (1-s^2)^-4 / s: coefficients of a polynomial in s
    linear fields: J, dJ at the points 1 and 2, L and R: external oscillators alpha_{1/2}, alpha_{-1/2};  c-number parts: contractions with the exponentials"""
    X=mp.mpf(x); a=mp.mpf(3)/(2*(X+1)); c2,b,r2=.5-a*X,2*X+.5-3*a*X,mp.sqrt(2); k={1:k1,2:k2}; c11={i:k[i]*(1-a) for i in k}
    def corr(s):
        u=1-s*s; p=(s+s**3)/(2*u**2); Dp=(s+6*s**3+s**5)/(2*u**3); DDp=(s+23*s**3+23*s**5+s**7)/(2*u**4); rt={1:mp.mpf(1),2:s}      # <J J>, s d/ds of it (once, twice)
        m={('J',1):-k[1]/2+k[2]*s/u,('J',2):-k[2]/2-k[1]*s/u,('dJ',1):3*k[1]/8-k[2]*(s/(2*u)+s/u**2),('dJ',2):3*k[2]/8+k[1]*(s/(2*u)-s**3/u**2),('L',0):r2*(k[1]+k[2]*s),('R',0):-r2*(k[1]+k[2]/s)}
        def con(f,g):
            (t,i),(v,j)=f,g
            if t in 'LR' and v in 'LR': return 1
            if t in 'LR': return con(g,f)
            if v=='L': return (1 if t=='J' else -.5)*rt[i]/r2
            if v=='R': return (1 if t=='J' else -1.5)/(rt[i]*r2)
            if i==j: return mp.mpf(1)/8
            if t==v: return p if t=='J' else p-DDp/4
            return -p-Dp/2 if (i if t=='dJ' else j)==1 else -p+Dp/2
        def wick(F): return m[F[0]]*wick(F[1:])+sum(con(F[0],F[j])*wick(F[1:j]+F[j+1:]) for j in range(1,len(F))) if F else mp.mpf(1)
        op=lambda i,d:[(c11[i],[('dJ',i)]),(c2,[('J',i),('J',i)]),(-b/12,[])] if d else [(1,[])]
        return sum(c*d*wick(([('L',0)] if exc else [])+F+G+([('R',0)] if exc else [])) for c,F in op(1,d1) for d,G in op(2,d2))*u**4*s
    n0=24; w=[mp.expjpi(mp.mpf(2)*i/n0) for i in range(n0)]; v=[corr(t/2) for t in w]; c=[(sum(v[i]*w[-i*j%n0] for i in range(n0))/n0*mp.mpf(2)**j).real for j in range(n0)]; assert max(map(abs,c[18:]))<1e-18; return c[:18]
def series(k1,k2,x,d1,d2,exc,N):
    """coefficients of s^n, n=0..N-1, of the chiral correlator (the power -1 of the excited state does not enter)"""
    co=poly(k1,k2,x,d1,d2,exc); P=[mp.mpf(1)]
    for n in range(N+2): P.append((-2*k1*k2*P[n]+(n+7)*(P[n-1] if n else 0))/(n+1))      # ((1-s)/(1+s))^(k1 k2) (1-s^2)^-4
    return [mp.fsum(c*P[n+1-i] for i,c in enumerate(co) if 0<=n+1-i<len(P)) for n in range(N)]
def finite(AB,nu,log=False,M=700,K=14):
    """sum_{n>=1} sum_pairs a_n b_n/n, finite part: partial sums = finite part + sum_v c_v M^v (+ c ln M);  returns (finite part, c)"""
    t=mp.mpf(0); T=[]
    for n in range(1,M+K+1): t+=sum(a[n]*b[n] for a,b in AB)/n; T.append(t)
    for _ in range(K): T=[(T[i]+T[i+1])/2 for i in range(len(T)-1)]      # removes the alternating part
    f=[lambda m:mp.mpf(1)]+([mp.log] if log else [])+[(lambda m,v=v:(mp.mpf(m)/M)**v) for v in nu]; n=len(f); ms=[int(M*(i+4)/(n+3)) for i in range(n)]
    c=mp.lu_solve(mp.matrix([[g(m) for g in f] for m in ms]),mp.matrix([T[m-1] for m in ms])); return c[0],c[1] if log else mp.mpf(0)
NS=716
def SO(x,exc):
    """O with O: (S with both O of the same chirality, S with O and Obar);  row geometry: sum, diagonal geometry: difference (second - first)"""
    X=mp.mpf(x); q=mp.sqrt(X); c=lambda d1,d2,e:series(q,-q,x,d1,d2,e,NS); nu=[2+2*X-j for j in range(9)]+[2-2*X-j for j in range(9)]
    return [float(2*mp.mpf(4)**(-2*X)*finite([(c(*l,exc),c(*r,False)) for l,r in t],nu)[0]) for t in ([((1,1),(0,0)),((0,0),(1,1))],[((1,0),(0,1)),((0,1),(1,0))])]
def SVO(x,kind,exc,side):
    """V with O in the chirality side (L: the excited one): (finite part, coefficient of the logarithm)"""
    X=mp.mpf(x); q=mp.sqrt(X); k=4*q if kind=='e' else 1/q; A=series(k,q,x,False,side=='L',exc,NS); B=series(k if kind=='e' else -k,q,x,False,side=='R',False,NS)
    r=finite([(A,B)],[8*X-j for j in range(9)]+[-8*X-j for j in range(9)] if kind=='e' else [-j for j in range(1,14)],kind=='m'); return [float(2*mp.mpf(4)**(-(k*k+X))*t) for t in r]
def Z12(x,exc,sg):
    """V=(0,2) with (1,2) (sg=1: larger weight in the chirality L) or (1,-2) (sg=-1)"""
    X=mp.mpf(x); q=mp.sqrt(X); k=1/q; A=series(k,q+sg*k,x,False,False,exc,NS); B=series(-k,q-sg*k,x,False,False,False,NS)
    return float(2*mp.mpf(4)**(-(2/X+X))*finite([(A,B)],[2/X-2-j for j in range(11)]+[-2/X-2-j for j in range(4)])[0])
def phase2(kind,x):
    """X, Z: second order of I is -2 g gam X - 2 g g12 Z"""
    from at7 import XV; x=max(x,.268) if kind=='m' else x; a,b=SVO(x,kind,True,'L'),SVO(x,kind,True,'R')      # x_p<.268 (xi=.6): value at .268, as for sigma in the fits (poles at x_p=1/4)
    if kind=='e': return a[0]-b[0],0.
    s=SVO(x,kind,False,'L'); c0=(s[0]-XV('m',x)[0]/2)/s[1]; return a[0]-b[0]-c0*(a[1]-b[1]), Z12(x,True,1)-Z12(x,True,-1)+math.sqrt(2)*4**-x*(.5-x)*(1+x)*math.sqrt(2)/(8*x*(1-2*x)*(1/x-2))
def first(q):
    """expectation value of (c11 dJ + c2 J^2 - b/12) e^(iq phi) in alpha_{-1/2}|sigma> minus that of the operator without J in this chirality, by matrices of the oscillator r=1/2 (exact, the matrix elements are finite sums) and in closed form; common factor sqrt2 4^(-x_p)"""
    from scipy.linalg import expm
    n=12; a=np.diag(np.sqrt(np.arange(1.,n)),1); ad=a.T; r=math.sqrt(2); V=expm(r*q*ad)@expm(-r*q*a); x=q*q; A=3/(2*(x+1)); c11,c2,b=q*(1-A),.5-A*x,2*x+.5-3*A*x
    J=lambda X:(ad@X+X@a)/r; dJ=lambda X:(-.5*ad@X-1.5*X@a)/r      # normal ordered with V: creation operators left, annihilation operators right
    full=c11*(dJ(V)+3*q/8*V)+c2*(J(J(V))-q*J(V)+(x/4+1/8)*V)-b/12*V; sig=c11*3*q/8+c2*(x/4+1/8)-b/12
    return full[1,1]-V[1,1]*sig, .5-x
if __name__=='__main__':
    import theory as th, at7
    from at7 import *
    from scipy.special import gammaln
    print('second order in g, sigma: this program / theory.Dv (tables of the fits);  excited state (9/16,1/16)')
    for w in (.3,.55,.8,1.13,1.4,1.64): print(f"  w={w}: D_sigma {Dtw(w,False):+.8f} / {th.Dv('s',w):+.8f}   D_5/8 {Dtw(w,True):+.8f}")
    DAT=th.DATA; OD={}
    for f in glob.glob(os.path.join(DAT,'twist/k*.jsonl')):
        for l in open(f): d=json.loads(l); OD.setdefault(d['xi'],{})[d['N']]=d
    print('second order in gam, sigma: this program / theory.Sj (table of the fits), row and diagonal;  excited state, diagonal')
    for x in (.13,.15,.18,.22,.3):
        a,b=SO(x,False); e,f=SO(x,True); print(f"  x_p={x}: {a+b-th.Sj('row','0',x):+.8f} / {th.Sj('row','s',x):+.8f}   {b-a-th.Sj('diag','0',x):+.8f} / {th.Sj('diag','s',x):+.8f}   S_5/8 {f-e-th.Sj('diag','0',x):+.8f}")
    print('cross terms of second order in the splitting of sigma, this program / tables of the fits:  X^V  '+'   '.join(f"{k} x_p={x}: {2*SVO(x,k,False,'L')[0]:+.8f} / {at7.XV(k,x)[0]:+.8f}" for k,x in (('e',.13),('e',.16),('e',.2)))+'   Z^V  '+'   '.join(f"x_p={x}: {Z12(x,False,1)+Z12(x,False,-1):+.8f} / {at7.ZVm(x):+.8f}" for x in (.29,.32,.36)))
    print('coefficient of the logarithm of V O, (9/16,1/16) / (1/16,1/16), against the first order of (1,2), (1,-2):  '+'   '.join(f"x_p={x}: {SVO(x,'m',True,'L')[1]/SVO(x,'m',False,'L')[1]:.6f} / {1-2*(x**.5+x**-.5)**2:.6f}, {SVO(x,'m',True,'R')[1]/SVO(x,'m',False,'L')[1]:.6f} / {1-2*(x**.5-x**-.5)**2:.6f}" for x in (.32,.4)))
    print('first-order coefficient of the phase: matrices / closed form 1/2-x_p:  '+'   '.join(f'{x}: {first(math.sqrt(x))[0]:.10f} / {.5-x:.10f}' for x in (.13,.2,.31)))
    from scipy.interpolate import CubicSpline; X_=np.arange(.115,.4351,.02); Sx=CubicSpline(X_,[(lambda r,x:r[1]-r[0]-th.Sj('diag','0',x))(SO(x,True),x) for x in X_])
    D_=load_diag(); T1=(9/16)**2-9/64+(1/16)**2-1/64+27/1440; W1=-42/128; tt=lambda h:(((8*h-5)*h+39/40)*h-81/2240)/2; TT=tt(9/16)+tt(1/16); R=[]
    print('level at K=pi+-pi/N, x_N = (N/pi)(N f - ln|q|) + 1/12 (f from even N), the two lowest are degenerate;  calculated (after /) with the couplings of the reference fits, no free parameter; phase: first order, first and second order')
    for xi in sorted(OD):
        q=json.load(open(os.path.join(DAT,f'record7/xi_{xi:g}.json')))['ref']; P=q['P']; T0=next(iter(OD[xi].values()))['T']; ns=sizes(D_,xi)[-6:]; y=[fval(D_,xi,D_[(xi,n)],'diag',T0)[0] for n in ns]; f=np.linalg.solve(np.array([[n**-(2.*k) for k in range(6)] for n in ns]),y)[0]
        for N in sorted(OD[xi]):
            d=OD[xi][N]; x=N/np.pi*(N*f-d['lnq'][0])+1/12; v=flow(q['kind'],[*P[:4],P[4]/LREF**2,P[5]/LREF**2,P[6]],[math.log(N*R2/LREF)])[0]; w=16*v[0]-2; xp=v[0] if q['kind']=='e' else 1/(16*v[0]); u=v[3]
            E=5/8-1/12-(3+2*w)*R2*4**-(2+w)*v[1]+(Dtw(w,True)*v[1]**2 if w<1.8 else 0.)-(v[4]*T1+v[5]*W1)+v[4]**2*TT/2-v[2]**2*Sx(xp); e=E+u*(E*E-.25)/4
            I=(R2*4**-xp*(.5-xp)*v[2]-8*R2*4**-(xp+1/xp)*v[6])*(1+u*E/2); ph=[abs((p-d['k']/N+1)%2-1)-.5 for p in d['phase'][:2]]; assert abs(ph[0]-ph[1])<1e-9 and abs(d['lnq'][0]-d['lnq'][1])<1e-7
            X,Z=phase2(q['kind'],xp); R.append(dict(xi=xi,N=N,gam=v[2],g=v[1],x=x,xth=e+1/12,im=N*ph[0],im1=I,im2=I-2*v[1]*(v[2]*X+v[6]*Z)*(1+u*E/2)))
        r=[t for t in R if t['xi']==xi]; print(f"  xi={xi:<4} gam(20)={P[2]:+.3f}  x: "+'   '.join(f"N={t['N']}: {t['x']:.5f}"+f" / {t['xth']:.5f}" for t in r)+'\n                         phase: '+'   '.join(f"N={t['N']}: {t['im']:+.5f} / {t['im1']:+.5f} {t['im2']:+.5f}" for t in r))
    json.dump(R,open(os.path.join(DAT,'record7/twist58.json'),'w'))
