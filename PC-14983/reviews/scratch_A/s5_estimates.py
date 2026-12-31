# (2.2)-(2.7): check the orders of the error terms on generic fields with two points of zero 1-jet,
# including generic higher order terms (degree 4..7) and an O(rho) perturbation of the principal part.
import sympy as sp, random
random.seed(5)
x,y,r,c,dh=sp.symbols('x y r c dh'); s0,s1,s2=sp.symbols('s0:3')
X,Y=sp.symbols('X Y')
def deg(comp,a,b): return a+2*b-(1 if comp==0 else 2)
cs=[sp.Rational(-1),sp.Rational(1,2),sp.Rational(2)]; ls=[sp.Rational(3),sp.Rational(1),sp.Rational(4)]
G=sum(ls[i]*(c-cs[(i+1)%3])*(c-cs[(i+2)%3]) for i in range(3)); G=sp.expand(G)
H=sp.expand(2*sum(cs[i]*ls[i]*(c-cs[(i+1)%3])*(c-cs[(i+2)%3]) for i in range(3)))
L=sum(ls)
rat=lambda: sp.Rational(random.randint(-20,20),10)
# scaled variables x=rX,y=r^2Y, d=r*dh, s=r*sh ; full field in scaled form: sum_{deg m} r^{m-3} coefficient * monomial
# unknown low coefficients solved from the 12 jet conditions + definition of s
hi={}
for comp in (0,1):
    for a in range(10):
        for b in range(6):
            if 4<=deg(comp,a,b)<=7: hi[comp,a,b]=rat()
pr={}
Gc=sp.Poly(G,c).all_coeffs(); Hc=sp.Poly(H,c).all_coeffs()
pr[0,0,2],pr[0,2,1],pr[0,4,0]=Gc; pr[1,1,2],pr[1,3,1],pr[1,5,0]=Hc
pert={k:rat() for k in pr}
low=[(comp,a,b) for comp in (0,1) for a in range(5) for b in range(3) if deg(comp,a,b)<=2]
un={k:sp.Symbol('u_%d_%d_%d'%k) for k in low}
F=[0,0]
for k,v in un.items(): F[k[0]]+=v*X**k[1]*Y**k[2]          # scaled low coefficients
for k in pr: F[k[0]]+=(pr[k]+r*pert[k])*X**k[1]*Y**k[2]
for k,v in hi.items(): F[k[0]]+=r**(deg(*k)-3)*v*X**k[1]*Y**k[2]
eqs=[]
for comp in (0,1):
    for X0 in (0,dh):
        eqs+= [F[comp].subs({X:X0,Y:0}), sp.diff(F[comp],X).subs({X:X0,Y:0}), sp.diff(F[comp],Y).subs({X:X0,Y:0})]
# S(c)=s2+s1c+s0c^2 : s2=a_2(0)=Q_xx(0)/(2d^2), s1=b_2(0)=-Q_xy(0)/d, s0=A_2(0,0)=Q_yy(0)/2
eqs+=[sp.diff(F[1],X,2).subs({X:0,Y:0})-2*dh**2*s2, sp.diff(F[1],X,Y).subs({X:0,Y:0})+dh*s1, sp.diff(F[1],Y,2).subs({X:0,Y:0})-2*s0]
sol=sp.solve(eqs,list(un.values()),dict=True)
print('number of solutions of the 15 linear equations:',len(sol))
sol=sol[0]
Fs=[sp.expand(sp.simplify(f.subs(sol))) for f in F]
Z=X*(X-dh)
# contact functions
ok=True
for i in range(3):
    ci=cs[i]
    hdot=sp.together((Fs[1]-ci*(2*X-dh)*Fs[0]).subs(Y,ci*Z))
    q=sp.cancel(hdot/Z**2)
    q0=sp.expand(q.subs(r,0)) if q.has(r) else q
    Ei=(s2+s1*ci+s0*ci**2)+dh*ci*G.subs(c,ci)
    print('i=%d: hdot_i/z^2 polynomial: %s ; leading part - E_i = %s'%(i+1, sp.denom(sp.together(q)).free_symbols<= {r,dh}, sp.simplify(q0-Ei)))
    print('   next order term exists (coefficient of r^1 not identically 0):', sp.simplify(sp.series(q,r,0,2).removeO()-q0)!=0)
# directions at p and q
xx=sp.symbols('xx')
def quad(Ff,X0):
    out=[]
    for f in Ff:
        out.append([sp.diff(f,X,2).subs({X:X0,Y:0})/2, sp.diff(f,X,Y).subs({X:X0,Y:0}), sp.diff(f,Y,2).subs({X:X0,Y:0})/2])
    return out
qp=quad(Fs,0); qq=quad(Fs,dh)
Gp=sp.cancel((qp[0][0]+qp[0][1]*(-c*dh)+qp[0][2]*(c*dh)**2)/dh**2); Sp=sp.cancel((qp[1][0]+qp[1][1]*(-c*dh)+qp[1][2]*(c*dh)**2)/dh**2)
Gq=sp.cancel((qq[0][0]+qq[0][1]*(c*dh)+qq[0][2]*(c*dh)**2)/dh**2); Sq=sp.cancel((qq[1][0]+qq[1][1]*(c*dh)+qq[1][2]*(c*dh)**2)/dh**2)
S=s2+s1*c+s0*c**2
print('G_p-G at r=0:',sp.simplify(Gp.subs(r,0)-G),'  S_p-S:',sp.simplify(Sp-S))
print('G_q-G at r=0:',sp.simplify(Gq.subs(r,0)-G),'  S_q-S-dH at r=0:',sp.simplify(Sq.subs(r,0)-S-dh*H))
np_=sp.expand(S+dh*c*Gp); nq_=sp.expand(Sq-dh*c*Gq)
for i in range(3):
    Ei=(s2+s1*cs[i]+s0*cs[i]**2)+dh*cs[i]*G.subs(c,cs[i])
    print('n_p(c_%d)-E_%d at r=0:'%(i+1,i+1),sp.simplify(np_.subs({r:0,c:cs[i]})-Ei),' n_q:',sp.simplify(nq_.subs({r:0,c:cs[i]})-Ei))
print('leading coeff n_p (r=0):',sp.Poly(np_.subs(r,0),c).LC(),' n_q:',sp.Poly(nq_.subs(r,0),c).LC(), ' L=',L)
# low coefficients of degree 3-w are O((d+|s|)^w): homogeneity check: replace dh->t dh, s->t s at r=0
t=sp.symbols('t')
for k in low:
    v=sp.expand(sol[un[k]].subs(r,0)); w=3-deg(*k)
    vt=sp.expand(v.subs({dh:t*dh,s0:t*s0,s1:t*s1,s2:t*s2},simultaneous=True))
    assert sp.expand(vt-t**w*v)==0
print('all 15 low coefficients are weighted homogeneous of weight w in (d,s) at leading order: True')
