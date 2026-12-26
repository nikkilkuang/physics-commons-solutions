#!/usr/bin/env python3
"""Extremal black ring with one finite axis rod (supplement.md, Appendix C.7, Lemma C3 for a degenerate horizon), and the example of Remark 8.
A (sympy, exact)  the equations of C.7 for c_+=1 have the one-parameter solution (C.24); it is the lambda_H->0 limit of the family in Lucietti-Tomlinson sec. 5.6.2 and
                  it is realised, for every 0<N<1, by the extremal Pomeransky-Sen'kov ring lambda=2 sqrt(nu)
B (100 digits)    the relations of C.7 before balance is imposed, on degenerate solutions with rods m_2|zeta|m_2|m_1 and arbitrary spins; and on the balanced family
C (100 digits)    a degenerate ring solution with |det|cc > 1 at the corner with the LARGER redshift factor"""
import sympy as sp, mpmath as mp
bad=0
def chk(name,err,tol=None):
    global bad
    ok=(err==0) if tol is None else abs(err)<tol; bad+=not ok
    print('   %-95s %s'%(name,'ok' if ok else 'FAILED %s'%err)+('' if tol is None else '  %s'%mp.nstr(abs(err),2)))
print('A. exact (mu=1)')
N,s,nu,k,w,q=sp.symbols('N sigma nu k omega q',positive=True)
R2=2/(1-N); a=1/(2*s); d=N*R2/(2*s); e=sp.factor(sp.together(1/N**2-1-1/d-a/d**2))
chk('equation (v) factorises as (N-1)(N+1)(sigma-2)/(2N^2)',sp.simplify(e-(N-1)*(N+1)*(s-2)/(2*N**2)))
a=a.subs(s,2); d=sp.simplify(d.subs(s,2)); O1=1/R2; Nm=a/R2; c2=16*a*a/R2; O2c2=4*Nm+2*d*(1-N); O1c1=2-O2c2; c1=O1c1**2/O1
fam=dict(d=N/(2*(1-N)),O1=(1-N)/2,c2=(1-N)/2,c1=(3-N)**2/(2*(1-N)),O2c2=(1+N)/2)
for n_,x in (('d',d),('O1',O1),('c2',c2),('c1',c1),('O2c2',O2c2)): chk('(C.24) '+{'d':'z_3-zeta','O1':'Omega_1^2','c2':'chi_2^2','c1':'chi_1^2','O2c2':'Omega_2 chi_2'}[n_],sp.simplify(x-fam[n_]))
t=2-w**2; lD=(1-w**2)/(w**2*(t+w**2)); j1=(1+(t-1+2*w**2)*(t-1+w**2))/(w*(t+w**2)**2); w2=t**2*(w**4-(t-2)*(1-w**2))/(w**2*(t-1+w**2)*(t-2+2*w**2)); j2=w2*((t-1+w**2)*(t-2+2*w**2)/(t*(t+w**2)**2))**2
sb={N:1-w**2}      # LT units: omega_i^2=2 mu^2 Omega_i^2, j_i=chi_i/(2 sqrt2 mu^3), lambda_D=d/mu^2, omega_1^2=1-N
chk('limit t=2-omega_1^2 of LT (5.6.2): lambda_D, omega_1^2, j_1^2, j_2^2, omega_2^2',sp.simplify(sp.Matrix([lD-fam['d'].subs(sb),w**2-2*fam['O1'].subs(sb),j1**2-fam['c1'].subs(sb)/8,j2-fam['c2'].subs(sb)/8,w2-2*(fam['O2c2']**2/fam['c2']).subs(sb)])).norm())
# extremal PS ring, nu=q^2, lambda=2q (0<q<1); formulas for M, spins and rod ends as in check_doubly_spinning_ring.py (tested there against the metric)
la=2*q; n2=q**2; root=1-n2; yh=-1/q; mu2=4*k**2*la/(1-la+n2); z2=k**2*(2+la+yh*(la+2*n2))/((1-yh)*(1-n2)); z1=k**2*(2-la+yh*(la-2*n2))/((1+yh)*(1-n2)); z3=k**2
X2=4*(4*k**3*la*q*root/((1-n2)**2*(1-la+n2))); X1=4*(2*k**3*la*(1+la-6*n2+la*n2+n2**2)*root/((1-n2)**2*(1-la+n2)**2)); NN=(1+n2-la)/(1+n2+la)
chk('PS, lambda=2 sqrt(nu): horizon is a point',sp.simplify(z1-z2)); chk('PS: root = sqrt((1+nu)^2-lambda^2)',sp.expand(root**2-(1+n2)**2+la**2))
chk('PS: z_3-zeta = mu^2 N/(2(1-N))',sp.simplify(z3-z2-mu2*fam['d'].subs(N,NN))); chk('PS: chi_1^2 = mu^6 (3-N)^2/(2(1-N))',sp.simplify(X1**2-mu2**3*fam['c1'].subs(N,NN))); chk('PS: chi_2^2 = mu^6 (1-N)/2',sp.simplify(X2**2-mu2**3*fam['c2'].subs(N,NN)))
chk('PS: N=((1-q)/(1+q))^2 runs through (0,1)',sp.simplify(NN-((1-q)/(1+q))**2))
from axis_solver import solve_degenerate
from verify_highprec import Sol, laurent, rank1, adjinv, q as Q
import check_rings
print('B. relations of C.7 on solutions with rods m_2|zeta|m_2|m_1 (100 digits)')
def data(l,chi):
    r=solve_degenerate([],[0],[1.,float(l)],[float(c) for c in chi]); S=Sol(r['x'],[mp.mpf(0),mp.mpf(l)],[mp.mpf(c) for c in chi],r['V'],0); res=S.refine(); return S,res
def rel(S):
    d=S.z[2]-S.z[1]; F=S.F0; G=lambda k:adjinv(F(k)); r=d/20; X1,X2=S.chi; O1,O2=S.Om; mu2=(O1*X1+O2*X2)/2; z=S.z[1]
    A=lambda f,z0,o:laurent(f,z0,r,(o,))[o]
    a=A(lambda k:F(k)[0,0],z,-2); b=A(lambda k:G(k)[0,0],z,-2); Nm=A(lambda k:F(k)[2,2],z,-2); s2=-A(lambda k:F(k)[2,2],S.z[2],-1); t2=A(lambda k:G(k)[1,1],S.z[2],-1); th2=A(lambda k:G(k)[0,0],S.z[2],-1)
    e2=[mp.mpf(0),mp.mpf(0),mp.mpf(1)]; e1=[mp.mpf(0),mp.mpf(1),mp.mpf(0)]
    P2=adjinv(S.left(1,1)) if False else None
    Mi=lambda k:adjinv(S.left(1,k)*(-mp.eye(3)+mp.matrix([[0,0,0],[0,0,0],[0,0,2*(k-z)+1]])));  f2=lambda k:Q(Mi(k)*F(k)*Mi(k).T,e2,e2); Np=A(f2,z,-2)
    f3=lambda k:G(k)[1,1]; r2=A(f2,S.z[2],-1); r3=A(f3,S.z[2],-1); c=mp.sqrt(abs(r3/r2))     # F_n^-1=C F_0 C, so f_n=F_n(m_1,m_1)=(C F_0^-1 C)_11 = F_0^-1(dphi^1,dphi^1)
    aa=A(lambda k:F(k)[0,0],S.z[2],0); Nl=1/mp.sqrt(aa); R2=b/Nm; sg=O1**2*R2+1; al2=(mu2*O1)**2/th2
    E={'R_-=R_+':R2*Np/a-1,'c_+/c_- = b/a':c-b/a,'2s^2=c_+N, 2t^2=c_+/N (Lemma B3)':abs(2*s2-c*Nl)+abs(2*t2-c/Nl),'(ii) R^2(1-c_+N)=2mu^2c_+':R2*(1-c*Nl)-2*mu2*c,'(iii) (a+b)(1+Om_1^2R^2)=mu^4':(a+b)*sg-mu2**2,
       '(8.3) that^2 d=mu^4-a-b':th2*d-mu2**2+a+b,'(iv) alpha(tau)^2=d(Om_1^2+1/R^2)=N/(2c_+)':abs(al2-d*sg/R2)+abs(al2-Nl/(2*c)),'(v) N^-2=1+mu^2/d+a/d^2':1/Nl**2-1-mu2/d-a/d**2,'(vi) chi_2^2=16ab/R^2':X2**2-16*a*b/R2,'(vii) Om_2chi_2=4N_-+2d(1-2s^2)':O2*X2-4*Nm-2*d*(1-2*s2)}
    return E,c,Nl,mu2,d
if __name__=='__main__':
    tot={}
    for l,chi in (('.7',('.9','.3')),('.5',('1.2','.4')),('1.4',('-.6','.8')),('.2',('2.5','-1.1')),('3',('.4','-.35'))):
        S,res=data(l,chi); E,c,Nl,mu2,d=rel(S); print('   d=%s chi=%s: c_+=%s N=%s residual %s'%(l,chi,mp.nstr(c,8),mp.nstr(Nl,8),mp.nstr(res,2)))
        for n_,x in E.items(): tot[n_]=max(tot.get(n_,mp.mpf(0)),abs(x))
    for n_,x in tot.items(): chk(n_,x,mp.mpf(10)**-60)
    for Nv in ('.1','.45','.8'):                                              # balanced family (C.24), mu=1
        n_=mp.mpf(Nv); d=n_/(2*(1-n_)); X=(mp.sqrt((3-n_)**2/(2*(1-n_))),mp.sqrt((1-n_)/2)); r=solve_degenerate([],[0],[1.,float(d)],[float(x) for x in X]); S=Sol(r['x'],[mp.mpf(0),d],list(X),r['V'],0); S.refine(); E,c,Nl,mu2,_=rel(S)
        chk('balanced family N=%s: c_+=1, redshift factor N, mu=1, Omega_i of (C.24)'%Nv,max(abs(c-1),abs(Nl-n_),abs(mu2-1),abs(S.Om[0]**2-(1-n_)/2),abs(S.Om[1]*X[1]-(1+n_)/2)),mp.mpf(10)**-60)
    print('C. rods left [1], right [1], degenerate, lengths .172,.584, chi=(-5.151,5.139)')
    r=solve_degenerate([1],[1],[.172,1.,.584],[-5.151,5.139]); S=Sol(r['x'],[.172,0.,.584],[-5.151,5.139],r['V'],1); res=S.refine(); e,out=check_rings.check(S,True)
    print('   residual',mp.nstr(res,2),{k:{a:mp.nstr(b,10) for a,b in v.items()} for k,v in out.items()}); chk('all checks of check_rings.py',max(abs(x) for x in e.values()),mp.mpf(10)**-50)
    big=max(out.values(),key=lambda v:v['N']); small=min(out.values(),key=lambda v:v['N']); chk('corner with larger N: |det|cc>1; corner with smaller N: <= bound',0 if big['D']>1 and small['D']<=small['bound'] else 1,mp.mpf(1)/2)
    print('failed:',bad)
