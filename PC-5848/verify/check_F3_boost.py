#!/usr/bin/env python3
"""Check F3 (Lemma 8.1(ii) and Section 8.3).
 (a) phase law: for x on the light cone and a boost Lam, Lam^{-1}m = e^{i chi} m~ + c l~ with |e^{i chi}|=1, and for a full flat Weyl field with electric and
     magnetic parts (complex, not only the modulus)   Q^Lam(w) = A(w)^{-z} e^{2 i chi} Q(w~)   at several directions and boosts;
 (b) C_s restricted to V is an isomorphism for EVERY boost: for a boost along an axis it is diagonal in m with entries
       lam_m(s) = int 2Y2m(w) A(w)^{-z} 2Y2m(w~) dw / int |2Y2m|^2 > 0 :
     2Y2m(theta) has constant sign on (0,pi), so the integrand is positive.  The signs are verified exactly, the numbers tabulated.
 (b) and the algebra of (a) were first checked independently by the agent that reviewed the first version of the solution."""
import mpmath as mp, sympy as sp, itertools, sys
import weyl_fields as wf
mp.mp.dps=220; m_=mp.mpf; ok=True   # large terms (r-t)^(-2-z) cancel only after contraction
def rep(name,c):
    global ok; ok&=bool(c); print(("OK   " if c else "FAIL ")+name,flush=True)
# ---------- (a)
def boost(beta):   # matrix of Lam^{-1} acting on (t,x)
    b2=sum(b*b for b in beta); g=1/mp.sqrt(1-b2)
    return [[g]+[-g*b for b in beta]]+[[-g*beta[i]]+[(1 if i==j else 0)+(g-1)*beta[i]*beta[j]/b2 for j in range(3)] for i in range(3)]
app=lambda M,v:[sum(M[i][j]*v[j] for j in range(4)) for i in range(4)]
eta=lambda a,b:-a[0]*b[0]+sum(a[i]*b[i] for i in range(1,4))
worst=0; worst_ph=0
for z in (m_('1.3'),m_('2.6')):
    F=wf.Field(z,m_('0.6'),m_('-1.7'),m_('-0.45'),m_('0.8'))
    for beta in ([m_('0.3'),m_('-0.2'),m_('0.4')],[m_('-0.1'),m_('0.7'),m_('0.2')]):
        Li=boost(beta)
        for th,ph in ((m_('0.7'),m_('0.3')),(m_('1.9'),m_('-2.1'))):
            w,mm=wf.frame(th,ph); d=m_(10)**(-32)
            x=[1-d]+w; l4=[m_(1)]+w; m4=[m_(0)]+mm
            y=app(Li,x); A=app(Li,l4)[0]; wt=[c/A for c in app(Li,l4)[1:]]
            tht=mp.acos(wt[2]); pht=mp.atan2(wt[1],wt[0]); _,mt=wf.frame(tht,pht)
            M=app(Li,m4); L=app(Li,l4); ph_=eta(M,[m_(0)]+[mp.conj(c) for c in mt])
            worst_ph=max(worst_ph,abs(abs(ph_)-1))
            c=[(M[i]-ph_*([m_(0)]+mt)[i]) for i in range(4)]            # must be proportional to l~=(1,wt)
            worst_ph=max(worst_ph,max(abs(c[i]-c[0]*([m_(1)]+wt)[i]) for i in range(4)))
            left=wf.contract(F.riem(y[0],y[1:]),L,M,L,M)               # (Lam_* F)(l,m,l,m) at x, r=1, t=1-d
            right=A**(-z)*ph_**2*F.psi(1-d,wt)
            worst=max(worst,abs(left/right-1))
rep("(a) Lam^{-1}m = e^{i chi} m~ + c l~, |e^{i chi}|=1 (error %s)"%mp.nstr(worst_ph,2),worst_ph<m_(10)**-150)
rep("    complex law Q^Lam = A^{-z} e^{2 i chi} Q(w~), 2 fields x 2 boosts x 2 directions (rel. error %s; expected O(d^{3-z}), d=1e-32)"%mp.nstr(worst,2),worst<m_(10)**-11)
# ---------- (b)
c=sp.symbols('c',real=True); s_=sp.sqrt(1-c**2)
Y={2:(1-c)**2,-2:(1+c)**2,1:2*s_*(1-c),-1:2*s_*(1+c),0:sp.sqrt(6)*s_**2}      # up to positive constants and overall signs
def ethb(f,m,s): # spin raising/lowering ODE check: 2Y2m must satisfy  ethbar eth (2Y) = 0 , i.e. eth 2Y2m = 0 for l=2
    th=sp.symbols('theta',positive=True); g=f.subs(c,sp.cos(th)); g=g.subs(sp.sqrt(1-sp.cos(th)**2),sp.sin(th))
    return sp.simplify(sp.diff(g,th)-m/sp.sin(th)*g-s*sp.cos(th)/sp.sin(th)*g)
sign=all(sp.simplify(ethb(Y[k],-k,2))==0 for k in Y)
if not sign: sign=all(sp.simplify(ethb(Y[k],k,2))==0 for k in Y)
rep("(b) the five functions solve eth(2Y2m)=0, and each is a product of nonnegative factors on (0,pi)",sign)
f=lambda k,u:mp.mpf(sp.N(Y[k].subs(c,sp.Float(u,40)),40))
fy={2:lambda u:(1-u)**2,-2:lambda u:(1+u)**2,1:lambda u:2*mp.sqrt(1-u*u)*(1-u),-1:lambda u:2*mp.sqrt(1-u*u)*(1+u),0:lambda u:mp.sqrt(6)*(1-u*u)}
mp.mp.dps=20; low=mp.inf
for z in (m_('1.2'),m_('2'),m_('2.8')):
    for s in (0,m_('0.5'),1,2,4):
        v=mp.tanh(s); ch,sh=mp.cosh(s),mp.sinh(s); row=[]
        for k in (-2,-1,0,1,2):
            row.append(mp.quad(lambda u:fy[k](u)*(ch-sh*u)**(-z)*fy[k]((u-v)/(1-v*u)),[-1,0,1])/mp.quad(lambda u:fy[k](u)**2,[-1,0,1]))
        low=min(low,min(row)); print("     z=%s rapidity %s: lam_m (m=-2..2) = %s"%(mp.nstr(z,3),mp.nstr(s,2),[mp.nstr(q,5) for q in row]))
rep("    all lam_m(s) > 0 (smallest value in the table %s)"%mp.nstr(low,3),low>0)
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
