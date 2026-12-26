#!/usr/bin/env python3
"""All theorems on STATIC solutions with many axis rods, in closed form and without the matrix F_0.

A static solution with diagonal metric is a product of the potentials of its rods (Emparan-Reall, hep-th/0110258): with mu_i = sqrt(rho^2+(z-z_i)^2)-(z-z_i) the
components -g_tt, g_11, g_22 are the products, over the rods whose vector is d_t, m_1, m_2, of
    mu_i/mu_{i+1} (finite rod z_i..z_{i+1}),   rho^2/mu_1 (left semi-infinite rod, m_2),   mu_n (right semi-infinite rod, m_1).
So on every rod f_j = lim g(v_j,v_j)/rho^2 is an explicit product of linear functions of z.  Its residues at the ends of the rod and the relation
c_{j-1}^2 |r_{j-1}^+| = c_j^2 |r_j^-| (main text, (2)) give all c_j from c_0 = 1.  The nodes are rational numbers, so everything is exact;
c_n = 1 must come out (asymptotic flatness on the right) and is a test of (2).

Tested: Theorem A/1(c), Theorem B, Theorem 1(a),(b), Theorem 1'(b'),(c'), Theorem 2(d), and monotonicity of -g_tt along the axis.
Neighbouring axis rods have different vectors, so p = 0 or 1 here.   usage: check_static_many_rods.py [number of solutions per number of rods] [seed]"""
import sys,random
from fractions import Fraction as Q
import mpmath as mp
mp.mp.dps=60
NUM=int(sys.argv[1]) if len(sys.argv)>1 else 400; rng=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 1)
rt=lambda q: mp.sqrt(mp.mpf(q.numerator)/q.denominator)
def factor(i,j,z,n,x):
    """potential of rod i on rod j at the point x (nodes z[1..n]); for i=j divided by rho^2.  returns (numerator factors, denominator factors) as lists of linear functions evaluated at x"""
    if i==j:
        if j==0: return [],[2*(z[1]-x)]
        if j==n: return [],[2*(x-z[n])]
        return [],[4*(x-z[j]),(z[j+1]-x)]
    if i<j: return ([2*(x-z[1])],[]) if i==0 else ([x-z[i+1]],[x-z[i]])
    return ([2*(z[n]-x)],[]) if i==n else ([z[i]-x],[z[i+1]-x])
def value(a,j,z,n,rod,x):
    """g_aa on rod j at x (divided by rho^2 if rod j has the vector a)"""
    v=Q(1)
    for i in range(n+1):
        if rod[i]==a:
            u,w=factor(i,j,z,n,x)
            for t in u: v*=t
            for t in w: v/=t
    return v
def residue(j,z,n,rod,end):
    """|residue| of f_j at its left (end=0) or right (end=1) node: the vanishing factor is removed by hand.  A factor (z_{i+1}-x) of another rod with the same vector never vanishes there,
    because two rods with the same vector are not neighbours."""
    x=z[j+end]; v=Q(1)
    for i in range(n+1):
        if rod[i]!=rod[j]: continue
        if i==j: v/= (2 if j in (0,n) else 4*(z[j+1]-z[j]))
        else:
            u,w=factor(i,j,z,n,x)
            for t in u: v*=t
            for t in w: v/=t
    return abs(v)
def solution(rod,z):
    n=len(rod)-1; c2=[Q(1)]
    for j in range(1,n+1): c2.append(c2[-1]*residue(j-1,z,n,rod,1)/residue(j,z,n,rod,0))
    return c2
def randrods(nl,nr):
    """nl finite axis rods on the left of the horizon, nr on the right; vectors alternate m_2,m_1,m_2,... from both sides"""
    return [2-(i%2) for i in range(nl+1)]+['t']+[1+(i%2) for i in range(nr+1)][::-1]
cnt={}; bad=0; top={'A':(0,),'B':(0,),'a':(0,),'b':(0,),"b'":(0,),"c'":(0,),'d':(0,)}; eps=mp.mpf(10)**(-45); minlog=[0]
def test(name,lhs,rhs,strict,info):
    global bad
    r=lhs/rhs; cnt[name]=cnt.get(name,0)+1
    if r>top[name][0]: top[name]=(r,info)
    if r>1+eps or (strict and r>1-eps): bad+=1; print('VIOLATED',name,mp.nstr(r,20),info)
closed=0; mono=0
for tot in list(range(0,9))+[12,16,24]:
    for _ in range(NUM if tot<9 else NUM//4):
        nl=rng.randint(0,tot); nr=tot-nl; rod=randrods(nl,nr); n=tot+2; h=nl+1; s=rng.choice([.3,1,2.5]); l=[Q(max(1,int(10**6*2.718281828**(rng.gauss(0,1)*s))),10**6) for _ in range(n-1)]
        z=[None,Q(0)]
        for a in l: z.append(z[-1]+a)
        c2=solution(rod,z); closed+=(c2[n]==1); bad+=(c2[n]!=1); info=(nl,nr)
        N2=lambda i: value('t',i,z,n,rod,z[i]) if i>h else value('t',i-1,z,n,rod,z[i])                 # -g_tt at the corner z_i of two axis rods
        lN=[N2(i) for i in range(1,h)]; rN=[N2(i) for i in range(h+2,n+1)]; ok=all(a>b for a,b in zip([Q(1)]+lN,lN)) and all(a<b for a,b in zip(rN,rN[1:]+[Q(1)])); mono+=ok; bad+=not ok
        ell=z[h+1]-z[h]; vm,vp=rod[h-1],rod[h+1]; p=int(vm!=vp); cm,cp=rt(c2[h-1]),rt(c2[h+1]); two_mu2=2*rt(ell*ell)                                  # 8M/(3 pi) = 2 mu^2 = 2 (length of the horizon rod)
        Rm=rt(value(3-vm,h-1,z,n,rod,z[h])); Rp=rt(value(3-vp,h+1,z,n,rod,z[h+1])); dm=rt(c2[1]*lN[0]) if nl else mp.mpf(0); dp=rt(c2[n-1]*rN[-1]) if nr else mp.mpf(0)
        if not (0<=dm<1 and 0<=dp<1): bad+=1; print('delta outside [0,1)',info)
        test('b',cm*cp*two_mu2,Rm*Rp,tot>0,info); test("b'",cm*cp*two_mu2,(1-dm)*(1-dp)*Rm*Rp,False,info)
        if p: test('A',cm*cp,mp.mpf(1),tot>0,info); test('a',Rm*Rp,two_mu2,tot>0,info); test("c'",cm*cp,(1-dm)*(1-dp),tot>0,info)
        elif tot>=2:
            L=rt(c2[h-2])*cp if nl else mp.inf; R=cm*rt(c2[h+2]) if nr else mp.inf; test('B',min(L,R),mp.mpf(1),True,info)
        if p==0 and tot>=1:                                                                             # Theorem 2: the corner with the smaller redshift factor
            left=bool(nl) and (not nr or lN[-1]<=rN[0])
            if left: test('d',rt(c2[h-2])*cp,(1-(dm if nl>=2 else 0))*(1-dp),False,info)
            else: test('d',cm*rt(c2[h+2]),(1-dm)*(1-(dp if nr>=2 else 0)),False,info)
tn={'A':'Theorem A    p c_-c_+ <= 1','B':'Theorem B    smaller of the two products < 1','a':'Theorem 1(a) p R_-R_+ <= 2mu^2','b':'Theorem 1(b) 2mu^2 c_-c_+ <= R_-R_+',"b'":"Theorem 1'(b')","c'":"Theorem 1'(c')",'d':'Theorem 2(d)'}
print('static solutions with 0..24 finite axis rods:',sum(NUM if t<9 else NUM//4 for t in list(range(0,9))+[12,16,24]),'| c_n = 1 exactly in',closed,'| -g_tt decreases towards the horizon along the axis in',mono)
for k in tn: print('%-46s tested %5d   largest left/right %s  at (finite rods left, right) = %s'%(tn[k],cnt.get(k,0),mp.nstr(top[k][0],10),top[k][1] if len(top[k])>1 else ''))
print('failures',bad)
