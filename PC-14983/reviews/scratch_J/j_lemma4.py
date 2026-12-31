# Independent recomputation of the table in the proof of Lemma 4 from the rules of section 2.2, of the case analysis, of the two symmetries in "Other cases",
# and of the coefficient orders stated in 2.1 (new examples: x^3 in P, x^2 in Q).
import random, itertools
import numpy as np, sympy as sp
random.seed(5)
names=['R_1','R_2','R_3','L_1','L_2','L_3','R_1^q','R_2^q','R_3^q','L_1^q','L_2^q','L_3^q']
def rows(c,l,xi,d=1.0):
    P=np.polynomial.polynomial; L=sum(l)
    G=sum(l[i]*P.polyfromroots([c[j] for j in range(3) if j!=i]) for i in range(3))
    H=2*sum(c[i]*l[i]*P.polyfromroots([c[j] for j in range(3) if j!=i]) for i in range(3))
    S=P.polyfit(c,[xi[i]-d*c[i]*P.polyval(c[i],G) for i in range(3)],2)
    Sq=P.polyadd(S,d*H)
    n_p=P.polyadd(S,d*P.polymulx(G)); n_q=P.polysub(Sq,d*P.polymulx(G))
    r=P.polyroots(n_p); s=P.polyroots(n_q)
    if np.max(abs(np.imag(r)))>1e-9 or np.max(abs(np.imag(s)))>1e-9: return None
    r=np.sort(np.real(r)); s=np.sort(np.real(s)); g=np.sort(np.real(P.polyroots(G)))
    # interlacing of 2.2 (consequence of index -2)
    if not (r[0]<g[0]<r[1]<g[1]<r[2] and s[0]<g[0]<s[1]<g[1]<s[2]): return None
    inout=[]; 
    for pt,roots in (('p',r),('q',s)):
        for sd in 'RL':
            for j in range(3):
                xd=P.polyval(roots[j],G)          # sign of xdot on the direction (d^2 x^2 G)
                inout.append('out' if (xd>0)==(sd=='R') else 'in')
    pos={}
    for i in range(3):
        row=[]
        for pt,roots in (('p',r),('q',s)):
            for sd in 'RL':
                for j in range(3):
                    x=1e-6*(1 if sd=='R' else -1)
                    z=x*(x-d) if pt=='p' else (d+x)*x
                    h=(roots[j]-c[i])*z                # y-c_i z on the parabola y=roots[j]*z, which has the tangent of the separatrix
                    row.append('a' if h>0 else 'b')
        pos[i+1]=row
    return inout,pos
want_io='out in out in out in out in out in out in'.split()
want={1:'a b b b a a a a a b b b'.split(),2:'a b b b a a b b a a a b'.split()}
cnt={1:0,2:0}
for t in range(20000):
    c=np.sort([random.uniform(-2,2) for _ in range(3)]); l=[random.uniform(.3,4) for _ in range(3)]
    if min(np.diff(c))<.1: continue
    xi=[random.uniform(-3,3) for _ in range(3)]
    R=rows(c,l,xi)
    if R is None: continue
    io,pos=R; assert io==want_io
    for i in (1,2):
        if xi[i-1]>1e-3: assert pos[i]==want[i],(i,pos[i]); cnt[i]+=1
print('table of Lemma 4 confirmed on random (c,l,xi): rows xi_1>0:',cnt[1],' xi_2>0:',cnt[2])
# columns of the markdown table in the text
txt=open('reviews/v7/solution_v7.md',encoding='utf-8').read().split('\n')
k=next(n for n,s in enumerate(txt) if s.startswith('| | R_1 |'))
cells=lambda s:[u.strip() for u in s.strip().strip('|').split('|')]
hd=[u.strip() for u in txt[k].split('|')][2:-1]; assert hd==names,hd
r28=[u.strip() for u in txt[k+2].split('|')][2:-1]; r1=[u.strip() for u in txt[k+3].split('|')][1:-1]; r2=[u.strip() for u in txt[k+4].split('|')][1:-1]
assert r28==want_io and r1[1:]==['(%s)'%u for u in want[1]] and r2[1:]==['(%s)'%u for u in want[2]] and r1[0]=='ξ_1>0' and r2[0]=='ξ_2>0'
print('the markdown table in solution_v7.md agrees with it')
# case analysis by enumeration, from the table only
io=dict(zip(names,want_io)); ccwp=['R_3','R_2','R_1','L_3','L_2','L_1']; ccwq=['R_1^q','R_2^q','R_3^q','L_1^q','L_2^q','L_3^q']
tot=0; surv=0
for i in (1,2):
    pos=dict(zip(names,want[i]))
    for a in range(6):
        for b in range(6):
            for rev in (0,1):
                tp=[ccwp[(a+k)%6] for k in range(3)]; tq=[ccwq[(b+(k if not rev else -k))%6] for k in range(3)]
                if any(io[u]==io[v] for u,v in zip(tp,tq)): continue
                tot+=1
                bad=False
                for u,v in zip(tp,tq):
                    s,e=(u,v) if io[u]=='out' else (v,u)
                    if pos[s]=='a' and pos[e]=='b': bad=True
                surv+=not bad
print('case analysis from the table: %d configurations (both matchings of the order), %d survive'%(tot,surv)); assert surv==0
# particular statements in the two cases
o_above=lambda i,pt:[n for n in names if io[n]=='out' and dict(zip(names,want[i]))[n]=='a' and (('^q' in n)==(pt=='q'))]
i_above=lambda i,pt:[n for n in names if io[n]=='in' and dict(zip(names,want[i]))[n]=='a' and (('^q' in n)==(pt=='q'))]
print('xi_1>0: out/above at p',o_above(1,'p'),'-> in/above at q',i_above(1,'q'),'; out/above at q',o_above(1,'q'),'-> in/above at p',i_above(1,'p'))
print('xi_2>0: out/above at p',o_above(2,'p'),'-> in/above at q',i_above(2,'q'),'; out/above at q',o_above(2,'q'),'-> in/above at p',i_above(2,'p'))
# symmetries of "Other cases" for n_p,n_q (exact)
c1,c2,c3,l1,l2,l3,s0,s1,s2,d,c,x,y=sp.symbols('c1 c2 c3 l1 l2 l3 s0 s1 s2 d c x y'); C=(c1,c2,c3); Ls=(l1,l2,l3)
def GH(C,Ls): 
    return (sum(Ls[i]*sp.prod([c-C[j] for j in range(3) if j!=i]) for i in range(3)), 2*sum(C[i]*Ls[i]*sp.prod([c-C[j] for j in range(3) if j!=i]) for i in range(3)))
G,H=GH(C,Ls); S=s2+s1*c+s0*c**2; z=x*(x-d)
npol=lambda G,H,S:(sp.expand(S+d*c*G),sp.expand(S+d*H-d*c*G))
P=sp.expand(sum(sp.Poly(sp.expand(G),c).coeff_monomial(c**k)*y**k*z**(2-k) for k in range(3)))
Q=sp.expand(sum(sp.Poly(sp.expand(S+x*H),c).coeff_monomial(c**k)*y**k*z**(2-k) for k in range(3)))
def data(P,Q):     # recover G,S from a field of the same form (coefficients depending affinely on x): value at x=0 and x=d
    out=[]
    for x0,sg in ((0,-1),(d,1)):
        PP=sp.expand(P.subs(x,x+x0)); QQ=sp.expand(Q.subs(x,x+x0))
        q=[sp.Poly(e,x,y) for e in (PP,QQ)]
        out.append([sp.expand(sp.cancel(sum(p.coeff_monomial(x**(2-k)*y**k)*(sg*d*c)**k for k in range(3))/d**2)) for p in q])
    (Gp,Sp),(Gq,Sq)=out
    return Gp,Gq,sp.expand(Sp+d*c*Gp),sp.expand(Sq-d*c*Gq)
Gp,Gq,n_p,n_q=data(P,Q); assert sp.expand(Gp-G)==0==sp.expand(Gq-G) and sp.expand(n_p-npol(G,H,S)[0])==0 and sp.expand(n_q-npol(G,H,S)[1])==0
a=data(sp.expand(P.subs(x,d-x)),sp.expand(-Q.subs(x,d-x)))
assert sp.expand(a[2]+n_q)==0 and sp.expand(a[3]+n_p)==0 and sp.expand(a[0]-G)==0
b=data(sp.expand(P.subs(y,-y)),sp.expand(-Q.subs(y,-y)))
assert sp.expand(b[2]+n_p.subs(c,-c))==0 and sp.expand(b[3]+n_q.subs(c,-c))==0
# hdot_i under the two symmetries
hd=lambda P,Q,ci:sp.expand((Q-ci*(2*x-d)*P).subs(y,ci*z))
for i in range(3):
    assert sp.expand(hd(sp.expand(P.subs(x,d-x)),sp.expand(-Q.subs(x,d-x)),C[i])+hd(P,Q,C[i]).subs(x,d-x))==0
    assert sp.expand(hd(sp.expand(P.subs(y,-y)),sp.expand(-Q.subs(y,-y)),-C[i])+hd(P,Q,C[i]))==0
print('symmetries of Lemma 4: (x,t)->(d-x,-t): (n_p,n_q)->(-n_q,-n_p), hdot changes sign; y->-y: n(c)->-n(-c), hdot changes sign: confirmed exactly')
# 2.1: coefficients of the monomials of degree <=2 of (2.2)
A=lambda nm,k:sp.symbols(' '.join('%s%d'%(nm,j) for j in range(k)))
ser=lambda nm:sum(co*x**j for j,co in enumerate(A(nm,5)))
B1=sum(sp.Symbol('B1_%d%d'%(i,j))*x**i*y**j for i in range(3) for j in range(2)); B2=sum(sp.Symbol('B2_%d%d'%(i,j))*x**i*y**j for i in range(3) for j in range(2))
Pt=sp.Poly(sp.expand(z**2*ser('a')+z*y*ser('b')+y**2*B1),x,y); Qt=sp.Poly(sp.expand(z**2*ser('A')+z*y*ser('B')+y**2*B2),x,y)
S2,S1,S0=sp.Symbol('A0'),sp.Symbol('B0'),sp.Symbol('B2_00'); t=sp.Symbol('t')
print('x^3 in P:',Pt.coeff_monomial(x**3),'   x^2 in Q:',Qt.coeff_monomial(x**2))
for pol,off,mons in ((Pt,1,[(i,j) for i in range(4) for j in range(2) if i+2*j<=3]),(Qt,2,[(i,j) for i in range(5) for j in range(3) if i+2*j<=4])):
    for i,j in mons:
        w=3-(i+2*j-off); co=pol.coeff_monomial(x**i*y**j)
        v=sp.expand(co.subs({d:t*d,S2:t*S2,S1:t*S1,S0:t*S0},simultaneous=True)); low=min([sp.Poly(v,t).monoms()[-1][0]]) if v!=0 else None
        assert low is None or low>=w,(i,j,w,co)
print('2.1: every coefficient of degree 3-w is O((d+|s|)^w): confirmed for all 15 monomials')
