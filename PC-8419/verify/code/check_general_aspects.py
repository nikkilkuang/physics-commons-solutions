#!/usr/bin/env python3
"""General axisymmetric Bondi system: evolution equations of the aspects N(v,x), m(v,x) at conformal infinity.
E=Ric+3g.  When the main equations hold, E_vx=z^2(..), E_vv=z^2(..) (check_axisym_bianchi.py), so only the z^2 coefficients
matter.  Exact power series in z; coefficients = polynomials in: aj=d_x^j beta (j>=1), pij=d_v^i d_x^j b1 with
b1=beta_v+U0 beta_x+(U0'-tau U0)/2 (so beta_v=b1-U0 a1-(U1-T U0)/2), Uj=d_x^j U0(x), Kj=d_x^j KK, KK=-c''/c, T=tau=c'/c,
f_ij=d_v^i d_x^j f for f=N,m,q0,q1,q2 (q=q0+q1 z+q2 z^2+..), e=e^{2 beta}, ei=e^{-2 beta}.
The evolution equation (A4) at order z^2, i.e. 4 d_v q0 = (...), is used to eliminate q0_10.  Usage: python3 check_general_aspects.py"""
import sympy as sp, time
from sympy.polys.rings import ring
from sympy import QQ
t0=time.time()
v,z,x,y=sp.symbols('v z x y',real=True); X=[v,z,x,y]
chi,F,U,B=[sp.Function(n)(v,z,x) for n in ('chi','F','U','B')]; c=sp.Function('c')(x)
gh=sp.zeros(4)
gh[0,0]=-sp.exp(chi)*F+sp.exp(2*B)*U**2; gh[0,1]=gh[1,0]=-sp.exp(chi); gh[0,2]=gh[2,0]=-sp.exp(2*B)*U
gh[2,2]=sp.exp(2*B); gh[3,3]=sp.exp(-2*B)*c**2
g=gh/z**2; gi=sp.simplify(g.inv())
Ga=[[[sp.expand(sp.simplify(sum(gi[a,d]*(sp.diff(g[d,b],X[f])+sp.diff(g[d,f],X[b])-sp.diff(g[b,f],X[d])) for d in range(4))/2)) for f in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,f):
    e=0
    for a in range(4):
        e+=sp.diff(Ga[a][b][f],X[a])-sp.diff(Ga[a][b][a],X[f])
        for d in range(4): e+=Ga[a][a][d]*Ga[d][b][f]-Ga[a][f][d]*Ga[d][b][a]
    return sp.expand(sp.simplify(e))
E={(0,2):sp.expand(Ric(0,2)+3*g[0,2]),(0,0):sp.expand(Ric(0,0)+3*g[0,0])}
bn=[f'a{j}' for j in range(1,6)]+[f'p{i}{j}' for i in range(3) for j in range(5)]; un=[f'U{j}' for j in range(6)]; kn=[f'K{j}' for j in range(4)]
fn=[f'{f}_{i}{j}' for f in ('N','m','q0','q1','q2') for i in range(2) for j in range(4)]
names=['e','ei','T','BAD']+un+kn+bn+fn;   # BAD marks jets beyond the table (they only enter irrelevant higher orders in z; checked at the end)
Rr=ring(names,QQ); Rg=Rr[0]; G=dict(zip(names,Rr[1:]))
def red(p):
    d={}
    for mon,co in p.terms():
        k=min(mon[0],mon[1]); mon=(mon[0]-k,mon[1]-k)+mon[2:]; d[mon]=d.get(mon,0)+co
    return Rg.from_dict({k:w for k,w in d.items() if w!=0})
def bv(j):                                  # d_x^j beta_v
    if j not in _bv: _bv[j]=red(G['p00']-G['U0']*G['a1']-(G['U1']-G['T']*G['U0'])*QQ(1,2)) if j==0 else D(bv(j-1),'x')
    return _bv[j]
_bv={}
def dgen(n,w):
    try: return dgen0(n,w)
    except KeyError: return G['BAD']
def dgen0(n,w):
    if n=='BAD': return G['BAD']
    if n=='e': return 2*(G['a1'] if w=='x' else bv(0))*G['e']
    if n=='ei': return -2*(G['a1'] if w=='x' else bv(0))*G['ei']
    if n=='T': return -G['K0']-G['T']**2 if w=='x' else None
    if n[0] in 'UK': return G[n[0]+str(int(n[1])+1)] if w=='x' else None
    if '_' in n: f,ij=n.split('_'); return G[f'{f}_{ij[0]}{int(ij[1])+1}' if w=='x' else f'{f}_{int(ij[0])+1}{ij[1]}']
    if n[0]=='a': return G[f'a{int(n[1])+1}'] if w=='x' else bv(int(n[1]))
    return G[f'p{n[1]}{int(n[2])+1}' if w=='x' else f'p{int(n[1])+1}{n[2]}']
def D(p,w):
    out=Rg(0); used={i for mon in p for i,k in enumerate(mon) if k}
    for i in used:
        n=names[i]
        if w=='v' and (n=='T' or n[0] in 'UK'): continue
        out+=p.diff(G[n])*dgen(n,w)
    return red(out)
class S:                                    # truncated Laurent series in z
    def __init__(s,a,lo=0,top=None):
        s.lo=lo; a=list(a); s.top=top if top is not None else lo+len(a); n=s.top-lo; s.a=(a+[Rg(0)]*n)[:n]
    def get(s,j): return s.a[j-s.lo] if s.lo<=j<s.top else Rg(0)
    def __add__(s,o): lo=min(s.lo,o.lo); top=min(s.top,o.top); return S([s.get(j)+o.get(j) for j in range(lo,top)],lo,top)
    def __mul__(s,o):
        if not isinstance(o,S): return S([red(a*o) for a in s.a],s.lo,s.top)
        lo=s.lo+o.lo; top=min(s.top+o.lo,o.top+s.lo); r=[Rg(0)]*(top-lo)
        for i,a in enumerate(s.a):
            if a==0: continue
            for j,b in enumerate(o.a):
                if i+j<len(r) and b!=0: r[i+j]+=a*b
        return S([red(q) for q in r],lo,top)
    def dz(s): return S([a*(s.lo+i) for i,a in enumerate(s.a)],s.lo-1,s.top-1)
    def iz(s):
        assert s.get(-1)==0,'logarithm!'
        return S([(a*QQ(1,s.lo+i+1) if s.lo+i!=-1 else Rg(0)) for i,a in enumerate(s.a)],s.lo+1,s.top+1)
    def d(s,w): return S([D(a,w) for a in s.a],s.lo,s.top)
    def sh(s,k): return S(s.a,s.lo+k,s.top+k)
def expS(s,pref):
    n=s.top; r=S([Rg(1)],0,n); t=S([Rg(1)],0,n)
    for k in range(1,n): t=t*s*QQ(1,k); t=S([t.get(j) for j in range(n)],0,n); r=r+t
    return r*pref
T=G['T']; K0=G['K0']; U0=G['U0']; con=lambda p,top=20: S([p],0,top)
b1=G['p00']
Bt=S([Rg(0),b1,Rg(0),G['q0_00'],G['q1_00'],G['q2_00']],0,6); Bz=Bt.dz(); Bx=Bt.d('x')+con(G['a1'])      # Bt=B-beta
ch=(Bz*Bz).sh(1).iz()*(-1); em=expS(ch+Bt*(-2),G['ei']); ep=expS(Bt*2+ch*(-1),G['e'])
r2=(Bz.d('x')+Bx*Bz*(-2)+Bz*T*2)*(-2)+(ch.d('x').sh(2).dz()).sh(-2)
W=r2.sh(-2).iz(); W=W+S([G['N_00']],0,W.top); Uz=(W*em).sh(2); Us=Uz.iz(); Us=Us+con(U0,Us.top); Ux=Us.d('x'); cx=ch.d('x')
rhs=(Us*T*4+Ux*4).sh(-1)+(Uz.d('x')+Uz*T)*(-1)+(ep*Uz*Uz)*QQ(1,2)+em*(Bx*Bx*4+Bx*cx*(-2)+Bx*T*(-6)+Bx.d('x')*(-2)+cx*cx*QQ(1,2)+cx*T+cx.d('x')+con(-2*K0))
rhs=rhs+expS(ch,Rg(1)).sh(-2)*(-6); F0=(rhs*QQ(1,2)).sh(-2).iz(); F0=F0+S([-2*G['m_00']],0,F0.top); Fs=F0.sh(3)
print('no logarithms: ok;  F = 1 + (',Fs.get(1),') z + (',Fs.get(2),') z^2 + (',Fs.get(3),') z^3 + ...')
fields={B:Bt,chi:ch,U:Us,F:Fs}
def jet(i,j):                               # d_v^i d_x^j beta
    if i==0: return G[f'a{j}']
    p=bv(j)
    for _ in range(i-1): p=D(p,'v')
    return p
# (A4) at order z^2:  4 q0_v = z^2-coefficient of the right side
FB=(Fs+con(Rg(1),Fs.top)+S([Rg(0)],0,Fs.top)) if Fs.get(0)==0 else Fs
r4=(FB*Bz).sh(-2).dz().sh(2)+((Bx*Us).sh(-1)*(-2)+Bx*Uz+Bz.d('x')*Us*2+Bz*Us*T+Bz*Ux)*(-1)+(Ux+Us*(-T)).sh(-1)+(Uz.d('x')+Uz*(-T))*QQ(-1,2)+ep*Uz*Uz*QQ(1,4)+em*(cx*cx*QQ(1,4)+cx*T*QQ(-1,2)+cx.d('x')*QQ(1,2))
assert r4.get(-1)==red(-2*bv(0)) and r4.get(0)==0 and r4.get(1)==0
q0v=r4.get(2)*QQ(1,4)
def coeffs(e,want):
    tot={}; cache={}
    for term in sp.Add.make_args(e):
        t=S([Rg(1)],0,40)
        for f in sp.Mul.make_args(term):
            if f.is_Rational: t=t*QQ(f.p,f.q); continue
            if isinstance(f,sp.exp):
                if f not in cache:
                    A=sp.Rational(sp.diff(f.args[0],chi)); C=int(sp.diff(f.args[0],B)); pref=G['e']**(C//2) if C>=0 else G['ei']**(-C//2)
                    cache[f]=expS(ch*QQ(A.p,A.q)+Bt*QQ(C),pref)
                t=t*cache[f]; continue
            bb,pp=f.as_base_exp()
            if bb==z: t=t.sh(int(pp)); continue
            if bb==c: continue                                             # every term is homogeneous of degree 0 in c
            if isinstance(bb,sp.Derivative) and bb.expr==c: t=t*({1:T,2:-K0}[bb.derivative_count]**int(pp)); continue
            if bb not in cache:
                if isinstance(bb,sp.Derivative):
                    s=fields[bb.expr]; nv=nx=nz=0
                    for w,k in bb.variable_count:
                        for _ in range(int(k)):
                            s=s.dz() if w==z else s.d('v' if w==v else 'x'); nz+=(w==z); nv+=(w==v); nx+=(w==x)
                    if bb.expr==B and nz==0: s=s+con(jet(nv,nx),s.top)
                    cache[bb]=s
                else: cache[bb]=fields[bb]
            for _ in range(int(pp)): t=t*cache[bb]
        for j in want:
            assert j<t.top; tot[j]=tot.get(j,Rg(0))+t.get(j)
    return {j:red(p) for j,p in tot.items() if red(p)!=0}
def job(k):
    r=coeffs(E[k],range(-6,3)); assert list(r)==[2],list(r)
    return {mon:co for mon,co in r[2].terms()}
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex: r02,r00=[Rg.from_dict(d) for d in ex.map(job,[(0,2),(0,0)])]
    sub=lambda p,n,w: red(p.compose(G[n],w))
    r02=sub(r02,'q0_10',q0v); Nv=red(r02*2+G['N_10']); g_=lambda n:G[n]
    print(f'E_vx, E_vv = O(z^2) exactly at order z^2: ok ({time.time()-t0:.0f}s)\nN_v =',Nv)
    r00=sub(sub(r00,'q0_10',q0v),'N_10',Nv); mv=red(r00*QQ(-1,2)+G['m_10']); print('m_v =',mv)
    assert all(p.diff(G['BAD'])==0 for p in (Nv,mv)),'jet table too small'
    occ=lambda p:[names[i] for i in sorted({i for mon in p for i,k in enumerate(mon) if k})]
    print('N_v depends on',occ(Nv)); print('m_v depends on',occ(mv))
    lin=lambda p,ns:{n:p.diff(G[n]) for n in ns if p.diff(G[n])!=0}; un_=[n for n in names if '_' in n]
    LN,Lm=lin(Nv,un_),lin(mv,un_); print('unknowns in N_v (linear, coefficients):',LN); print('unknowns in m_v (linear, coefficients):',Lm)
    rest=lambda p,L: red(p-sum((G[n]*w for n,w in L.items()),Rg(0)))
    print('local part of N_v:',rest(Nv,LN)); print('local part of m_v:',rest(mv,Lm), f'({time.time()-t0:.0f}s)')
    # --- comparison with the formulas (6.6)-(6.7) and L_N, l_2, l_4 of Section 6.5 exactly as printed in the text
    s=lambda n:G[n]; T,U0,U1,U2,K,K1,K2=map(s,('T','U0','U1','U2','K0','K1','K2')); a1,a2,a3,a4=map(s,('a1','a2','a3','a4')); b,bx,bxx,bxxx=map(s,('p00','p01','p02','p03')); d0,d1,d2=map(s,('p10','p11','p12')); ei=G['ei']; h=QQ(1,2)
    LN_t=b*d1-3*bx*d0+b**2*(U2+T*U1-(T**2+K)*U0)+U0*(b*bxx-T*b*bx-3*bx**2)+6*(T-a1)*b**3+9*b**2*bx+ei*b*(6*T**2*a1+12*T*a1**2-6*T*a2+10*K*a1-2*K1-8*a1**3+12*a1*a2-2*a3)
    N_t=-2*G['m_01']-U0*G['N_01']-(2*U1+T*U0)*G['N_00']-6*(G['q0_01']+2*(T-a1)*G['q0_00'])+LN_t
    l2=(d2*h+(T*QQ(3,2)-2*a1)*d1-(K+3*T*a1-2*a1**2+a2)*d0
        +U0*(bxxx*h+(T*QQ(7,4)-2*a1)*bxx+(T**2*QQ(1,4)-4*T*a1-K*QQ(3,2)+2*a1**2-a2)*bx+(-T**3-T**2*a1*h-T*K*QQ(3,2)+T*a1**2-T*a2*h+K*a1)*b)
        +U1*(bxx*QQ(5,4)+(T*QQ(11,4)-3*a1)*bx+(T**2-T*a1*QQ(5,2)-K*h+a1**2-a2*h)*b)+U2*(bx+(T-a1)*b)
        -2*b**2*(T**2+T*a1+K-a1**2+a2)+b*(T*bx*QQ(1,4)-a1*bx*h+bxx*QQ(1,4))-bx**2*QQ(1,4))
    l4=(-T**3*a1*QQ(3,4)-3*T**2*a1**2+T**2*a2*QQ(3,4)-T*K*a1*QQ(1,4)-T*K1*QQ(1,4)-7*T*a1**3+T*a1*a2*QQ(15,2)-T*a3-K*a1**2*QQ(13,2)+2*K*a2+K1*a1*QQ(9,4)-K2*QQ(1,4)
        +4*a1**4-9*a1**2*a2+a1*a3*QQ(5,2)+a2**2*QQ(3,2)-a4*QQ(1,4))
    m_t=-U0*G['m_01']-(U1+T*U0)*G['m_00']*QQ(3,2)-3*b*G['q0_00']-ei*(G['N_01']+(T-2*a1)*G['N_00'])*QQ(1,4)+(d0+U0*bx+(U1+T*U0)*b*h)**2+b**4*QQ(3,2)+ei*l2+ei**2*l4
    print('formulas (6.6), (6.7) and Section 6.5 as printed in the text: residuals', red(Nv-N_t), red(mv-m_t)); assert red(Nv-N_t)==0 and red(mv-m_t)==0
