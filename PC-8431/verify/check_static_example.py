#!/usr/bin/env python3
"""Hand-checkable example (supplement.md, remark 6): static solution with rods m_2 | m_1 | H | m_2 | m_1, nodes z_1<z_2<z_3<z_4 (S^3 horizon, one extra
finite axis rod on each side).  With z_ab=z_a-z_b the closed forms are
   mu^2=z_32,  c_-^2=z_31 z_21/z_41^2,  c_+^2=z_42 z_43/z_41^2,  kappa^-2=2 z_31 z_42 z_32/z_41^2,  R_-^2=2 z_21 z_32/z_42,  R_+^2=2 z_43 z_32/z_31.
1. closed forms versus the static Weyl metric itself (cone factors by integrating the equations for nu along a path, 30 digits)
2. closed forms versus the general axis solution (solver + 100 digits)
3. (a),(b) are equivalent to z_21 z_43 <= z_42 z_31 and z_31 z_42 <= z_41^2 (sympy), which hold because the nodes are ordered
4. remark 8: static rings with rods m_2 | m_1 | H | m_1 | m_2 | m_1, nodes z_1<...<z_5: c_+^2=z_41^2 z_52 z_43/(z_51^2 z_53 z_42), delta_+=c_4 N_5=z_54/z_51, and (d) at the
   corner z_1 is c_+<=1-delta_+, with (left side/right side)^2=1-z_54 z_32/(z_53 z_42); N_1<=N_4 <=> z_21<=z_43.  Exact (corner relation (2.6), sympy) and on the Weyl metric"""
import mpmath as mp, sympy as sp
from axis_solver import solve
from verify_highprec import Sol, laurent, adjinv, mul, q, outer
bad=0; worst=mp.mpf(0)
def chk(name,err,tol):
    global bad,worst
    err=abs(err); worst=max(worst,err)
    if err>tol: bad+=1; print('   FAILED',name,mp.nstr(err,3))
def closed(z):
    d=lambda a,b:z[a-1]-z[b-1]
    return dict(mu2=d(3,2),cm2=d(3,1)*d(2,1)/d(4,1)**2,cp2=d(4,2)*d(4,3)/d(4,1)**2,ik2=2*d(3,1)*d(4,2)*d(3,2)/d(4,1)**2,RL2=2*d(2,1)*d(3,2)/d(4,2),RR2=2*d(4,3)*d(3,2)/d(3,1))
def weyl(z,E=None,want=None):
    """cone factors and kappa from the static Weyl metric  -e^{2U0}dt^2+e^{2U1}dphi1^2+e^{2U2}dphi2^2+e^{2nu}(drho^2+dz^2):
       nu_rho=-1/(2 rho)+(rho/2) sum(U_rho^2-U_z^2), nu_z=rho sum U_rho U_z ; flat space at infinity: e^{2nu} -> 1/(2 sqrt(rho^2+z^2))"""
    mp.mp.dps=30
    mu=lambda i,r,x:mp.sqrt(r*r+(x-z[i])**2)-(x-z[i]) if x<=z[i] else r*r/(mp.sqrt(r*r+(x-z[i])**2)+(x-z[i]))
    # exponents of (rho, mu_1..mu_4) in e^{2U}
    four=E is None; E=E or {0:(0,(0,1,-1,0)),1:(0,(1,-1,0,1)),2:(2,(-1,0,1,-1))}; want=want or (('cm2',1,1),('cp2',3,2),('ik2',2,0)); n=len(z)
    e2U=lambda a,r,x:r**E[a][0]*mp.fprod(mu(i,r,x)**E[a][1][i] for i in range(n))
    def grad(a,r,x):                                      # d log mu_i: rho/(R mu), -1/R
        R=[mp.sqrt(r*r+(x-t)**2) for t in z]; return ((mp.mpf(E[a][0])/r+sum(E[a][1][i]*r/(R[i]*mu(i,r,x)) for i in range(n)))/2, sum(-E[a][1][i]/R[i] for i in range(n))/2)
    nur=lambda r,x:-1/(2*r)+r/2*sum(g[0]**2-g[1]**2 for g in (grad(a,r,x) for a in range(3)))
    nuz=lambda r,x:r*sum(g[0]*g[1] for g in (grad(a,r,x) for a in range(3)))
    L=z[-1]-z[0]; Rb=mp.mpf(10)**11*L; mid=lambda j:(z[j-1]+z[j])/2
    def nu(r0,x0):                                        # along rho from infinity: subtract the flat behaviour
        f=lambda s:(nur(mp.e**s,x0)*mp.e**s+mp.mpf(1)/2)
        pts=[mp.log(r0)]+[mp.log(L)+t for t in (-9,-6,-4,-2,-1,0,1,2,4,7,12,18)]+[mp.log(Rb)]; pts=[t for t in pts if t>=pts[0]]
        return -mp.log(2*Rb)/2-(mp.quad(f,pts)-(mp.log(Rb)-mp.log(r0))/2)
    r0=mp.mpf(10)**(-11)*L; out={}
    for name,j,a in want: x=mid(j); out[name]=r0**2*mp.e**(2*nu(r0,x))/e2U(a,r0,x)
    if not four: return out
    r=r0; out['RL2']=e2U(2,mp.mpf(10)**(-20)*L,z[1]+mp.mpf(10)**(-14)*L); out['RR2']=e2U(1,mp.mpf(10)**(-20)*L,z[2]-mp.mpf(10)**(-14)*L)
    return out
def axis(l):
    """the same quantities from the general axis solution (2.10)"""
    mp.mp.dps=100
    r=solve([0],[0],[float(a) for a in l],[0.,0.])
    if r is None: return None
    s=Sol(r['x'],l,[0,0],r['V'],1); chk('symmetry of F_0',s.refine(),1e-90); chk('static',max(abs(t) for t in s.Om),1e-60)
    e1=[mp.mpf(0),mp.mpf(1),mp.mpf(0)]; e2=[mp.mpf(0),mp.mpf(0),mp.mpf(1)]; dt=[mp.mpf(1),mp.mpf(0),mp.mpf(0)]; vec=[e2,e1,dt,e2,e1]
    def F(j,k):
        if j==0: return s.F0(k)
        P=adjinv(s.left(j-1,k)*(-mp.eye(3)+outer([(2*(k-s.z[j-1])+1)*a for a in vec[j]],vec[j]))); return P*s.F0(k)*P.T
    rs=lambda j,i:laurent(lambda k:q(F(j,k),vec[j],vec[j]),s.z[i],min(l)/50,(-1,))[-1]
    c1=abs(rs(0,0)/rs(1,0)); ik=c1*abs(rs(1,1)/rs(2,1)); cp=ik*abs(rs(2,2)/rs(3,2)); c4=cp*abs(rs(3,3)/rs(4,3)); chk('closure c_4=1',c4-1,1e-60)
    m22=lambda x:(lambda M:-M[2,2])(F(2,x)); m11=lambda x:-F(2,x)[1,1]; eps=mp.mpf(10)**(-60)
    return dict(cm2=c1,ik2=ik,cp2=cp,RL2=m22(s.z[1]+eps),RR2=m11(s.z[2]-eps))
print('l_1,l_H,l_3            | c_-       c_+       | R_-       R_+       | R_-R_+/(2mu^2) | 2mu^2 c_-c_+/(R_-R_+) | c_-c_+')
from multiprocessing import Pool
def job(l):                                               # one configuration per process
    global bad,worst
    bad=0; worst=mp.mpf(0); mp.mp.dps=100; l=[mp.mpf(a) for a in l]; z=[mp.mpf(0)]
    for a in l: z.append(z[-1]+a)
    c=closed(z); w=weyl(z); mp.mp.dps=100; a=axis(l)
    for key in w: chk('Weyl metric '+key,w[key]/c[key]-1,1e-9)
    if a is None: print('   solver failed',l); return l,c,bad+1,worst
    for key in a: chk('axis solution '+key,a[key]/c[key]-1,1e-55)
    return l,c,bad,worst
with Pool(5) as pool: results=pool.map(job,(('1','1','1'),('.3','2','.7'),('5','.1','3'),('.01','1','.02'),('2','.5','40')))
for l,c,b_,w_ in results:
    bad+=b_; worst=max(worst,w_)
    s=mp.sqrt; print('%-22s | %s | %s | %s | %s | %s'%(','.join(mp.nstr(t,3) for t in l),' '.join('%-9s'%mp.nstr(s(c[t]),6) for t in('cm2','cp2')),' '.join('%-9s'%mp.nstr(s(c[t]),6) for t in('RL2','RR2')),'%-14s'%mp.nstr(s(c['RL2']*c['RR2'])/(2*c['mu2']),6),'%-21s'%mp.nstr(2*c['mu2']*s(c['cm2']*c['cp2']/(c['RL2']*c['RR2'])),6),mp.nstr(s(c['cm2']*c['cp2']),6)))
a,b,c=sp.symbols('a b c',positive=True); z=[sp.Integer(0),a,a+b,a+b+c]; C=closed(z); d=lambda i,j:z[i-1]-z[j-1]
i1=sp.simplify(C['RL2']*C['RR2']/(4*C['mu2']**2)-d(2,1)*d(4,3)/(d(4,2)*d(3,1)))==0
i2=sp.simplify(4*C['mu2']**2*C['cm2']*C['cp2']/(C['RL2']*C['RR2'])-(d(3,1)*d(4,2)/d(4,1)**2)**2)==0
pos=lambda e:all(t>0 for t in sp.Poly(sp.expand(e),a,b,c).coeffs())
i3=pos(d(4,2)*d(3,1)-d(2,1)*d(4,3)); i4=pos(d(4,1)**2-d(3,1)*d(4,2)); i5=sp.expand(d(4,1)**2-4*d(3,1)*d(4,3)-(d(3,1)-d(4,3))**2)==0 and sp.expand(d(4,1)**2-4*d(2,1)*d(4,2)-(d(2,1)-d(4,2))**2)==0   # => c_-c_+ <= 1/4
print('sympy: (a) <=> z21 z43<=z42 z31',i1,'| (b) <=> z31 z42<=z41^2',i2,'| both differences have only positive coefficients in l_1,l_H,l_3',i3 and i4,'| even c_-c_+<=1/4:',i5)
bad+=(not (i1 and i2 and i3 and i4 and i5))
# 4. rings of remark 8
def ring_exact():
    z=sp.symbols('z1:6'); x=sp.symbols('x'); d=lambda i,j:z[i-1]-z[j-1]; rods='21t121'
    E={'t':(0,(0,1,-1,0,0)),'1':(0,(1,-1,1,-1,1)),'2':(2,(-1,0,0,1,-1))}                       # -g_tt, g_11, g_22 as products of rho and mu_i; on the axis mu_i=2(z_i-x) or rho^2/(2(x-z_i))
    ax=lambda a,j:(E[a][0]+2*sum(E[a][1][:j]),sp.prod([(2*(z[i]-x))**E[a][1][i] if i>=j else (2*(x-z[i]))**-E[a][1][i] for i in range(5)]))      # (power of rho, coefficient) on rod j
    f=[ax(rods[j],j) for j in range(6)]; ok=all(t[0]==2 for t in f); res=lambda j,i:sp.cancel(sp.cancel(f[j][1]*(x-z[i])).subs(x,z[i])); c2=[sp.Integer(1)]
    for j in range(1,6): c2.append(sp.factor(-c2[-1]*res(j-1,j-1)/res(j,j-1)))                # (2.6)
    N2=lambda i,j:sp.cancel(ax('t',j)[1]).subs(x,z[i-1]); zero=lambda e:sp.cancel(sp.together(e))==0
    ok&=zero(c2[5]-1) and zero(c2[3]-d(4,1)**2*d(5,2)*d(4,3)/(d(5,1)**2*d(5,3)*d(4,2))) and zero(c2[4]*N2(5,5)-(d(5,4)/d(5,1))**2)
    ok&=zero(c2[3]*(d(5,1)/d(4,1))**2-1+d(5,4)*d(3,2)/(d(5,3)*d(4,2))) and zero(N2(4,4)-N2(1,0)-d(3,2)*(d(4,3)-d(2,1))/(d(3,1)*d(4,2))); return ok
i6=ring_exact(); bad+=not i6; print('static rings of remark 8: exact',i6)
E5={0:(0,(0,1,-1,0,0)),1:(0,(1,-1,1,-1,1)),2:(2,(-1,0,0,1,-1))}
def ringjob(l):
    mp.mp.dps=30; z=[mp.mpf(0)]
    for a in l: z.append(z[-1]+mp.mpf(a))
    d=lambda i,j:z[i-1]-z[j-1]; w=weyl(z,E5,(('cp2',3,1),('c42',4,2))); cp=d(4,1)/d(5,1)*mp.sqrt(d(5,2)*d(4,3)/(d(5,3)*d(4,2))); N5=mp.sqrt(d(5,3)/d(5,2)); return l,cp,d(4,1)/d(5,1),abs(w['cp2']/cp**2-1),abs(w['c42']*N5**2/(d(5,4)/d(5,1))**2-1)
with Pool(4) as pool: R=pool.map(ringjob,(('1','1','1','1'),('.5','.01','1','2'),('.2','1e-6','.3','.5'),('1','.3','2','.1')))
for l,cp,bd,e1,e2 in R:
    worst=max(worst,e1,e2); bad+=(e1>1e-9)+(e2>1e-9)+(cp>bd); print('   rods %-18s left side of (d) %-9s right side %-9s ratio %s'%(','.join(l),mp.nstr(cp,6),mp.nstr(bd,6),mp.nstr(cp/bd,9)))
print('failures',bad,' worst residual',mp.nstr(worst,3))
