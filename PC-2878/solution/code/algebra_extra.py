"""Exact checks, second part (imported by algebra.py): the Hamiltonian (1.1) from the usual barycentric one, the tide formulas (5.9), (5.10), (1.4)-(1.6),
the neck function of Lemma 5, the equation (7.1), the closing condition (7.2), the action formula (7.3) and the frame of section 9."""
import sympy as sp
from sympy import I, Rational as Q
def run(rep):
    chk=lambda name,e: rep(name,sp.simplify(sp.together(sp.expand(e)))==0)
    # ---------------------------------------------------------------- (1.1).  Barycentric rotating frame (angular velocity +1): primary of mass mu at Q=c, the other one (mass c=1-mu) at Q=-mu.
    # Then q=Q-c has the primary at 0 and the other one at -1.  Pb=P+i c is a translation of the momentum, q=z^2, P=w/(2 conj z).
    x,y,w1,w2,E=sp.symbols('x y w1 w2 E',real=True); c,ka=sp.symbols('c kappa',positive=True); mu=ka**3                    # kappa=mu^(1/3); c stays free, c=1-mu is used once
    z=x+I*y; w=w1+I*w2; q=sp.expand(z**2); r2=x**2+y**2; Rc=(w1*x-w2*y,w1*y+w2*x)                                           # w/(2 conj z)=w z/(2|z|^2)
    P1,P2=Rc[0]/(2*r2),Rc[1]/(2*r2); q1,q2=x**2-y**2,2*x*y; D1=sp.Symbol('D1',positive=True)                                # D1=|1+q|
    Pb1,Pb2=P1,P2+c; Q1,Q2=q1+c,q2
    Hbar=(Pb1**2+Pb2**2)/2-(Q1*Pb2-Q2*Pb1)-mu/r2-c/D1                                                                       # usual Hamiltonian; |q|=|z|^2=r2
    K=4*r2*(Hbar-E)/ka**3                                                                                                    # regularised and scaled: Khat
    Zx,Zy,W1,W2=sp.symbols('Zx Zy W1 W2',real=True); sub={x:sp.sqrt(ka)*Zx,y:sp.sqrt(ka)*Zy,w1:ka**Q(3,2)*W1,w2:ka**Q(3,2)*W2}
    R=Zx**2+Zy**2; qre=ka*(Zx**2-Zy**2); h=(1-qre-1/D1)/ka**2; Gam=(-2*E-(c**2+2*c))/ka**2
    Kh=(W1**2+W2**2)/2+2*Gam*R-4-2*R*(Zx*W2-Zy*W1)+4*c*R*h
    chk('(1.1) from the barycentric Hamiltonian, C=-2H',K.subs(sub)-Kh)
    dz1,dz2=sp.symbols('dz1 dz2',real=True); chk('P.dq=w.dz',P1*(2*x*dz1-2*y*dz2)+P2*(2*y*dz1+2*x*dz2)-(w1*dz1+w2*dz2))
    # ---------------------------------------------------------------- tide, with Delta=1+2rC+r^2=d^2 (d>0), i.e. C=(d^2-1-r^2)/(2r), S^2=1-C^2: all identities become rational in r,d
    r,d,C,S=sp.symbols('r d C S',positive=True); Cd=(d**2-1-r**2)/(2*r); T=1/sp.sqrt(1+2*r*C+r**2)-1+r*C                    # kappa^2 T, T=-h
    ex=lambda e: sp.simplify(sp.together(e.subs(C,Cd)))                                                                     # d/dphi C=-S: -T_phi=S T_C
    Pi=(2*C+r)*(d**2+d+1)/((d+1)*d**3); Tr=sp.diff(T,r); TC=sp.diff(T,C); rTr=r*sp.diff(r*Tr,r); S2=1-C**2
    chk('Pi=(1-Delta^{-3/2})/r',ex(Pi-(1-1/d**3)/r))
    chk('(5.9) a',ex(T/r**2-(3*C**2-2*r*C**3-(1-r*C)**2)/(d*(1+(1-r*C)*d)))); chk('(5.9) b',ex(Tr/r-(C*Pi-1/d**3)))
    chk('(5.9) e',ex(TC/r**2-Pi)); chk('(5.9) Q2',ex(rTr/r**2-(C*Pi+(1-3*S2/d**2)/d**3)))
    chk('(5.9) E2',ex(r*sp.diff(TC,r)/r**2-(Pi+3*(C+r)/d**5)))
    chk('(5.10) a',ex(T/r**2-(1/d-1+r*C)/r**2)); chk('(5.10) b',ex(Tr/r-(C-(C+r)/d**3)/r)); chk('(5.10) e',ex(TC/r**2-(1-1/d**3)/r))
    chk('kappa^2 T(phi=pi)=r^2/(1-r)',sp.simplify((1/(1-r)-1-r)-r**2/(1-r)))
    chk('-R q_R=1/R+2R^2+c(R d_R)^2 T  (Lemma 5)',(lambda Rr,hf: -Rr*sp.diff(1/Rr-Rr**2+c*Rr*sp.diff(hf(Rr),Rr),Rr)-(1/Rr+2*Rr**2-c*Rr*sp.diff(Rr*sp.diff(hf(Rr),Rr),Rr)))(sp.Symbol('Rr',positive=True),sp.Function('h')))
    De=sp.Symbol('D',positive=True); N=1-2*De+De**2+2*De**3-De**4; g=(3-3*De+De**2)/N; X=(1+De+De**2)/N                      # X=1/R_L^3; Gamma_L=2(1/R_L+R_L^2/2+c R_L^2/(1-d_1))
    chk('(1.5) c/(1-d_1)=D^2 g and (1.4)',X-1-De**3*g*(1+De)/De**2)
    # ---------------------------------------------------------------- (7.1): b'-i nu b=P G, with u=k P b, u'=N/Omega; k=1/p, P=p^3, R=rho p^2
    rho,p=sp.symbols('rho p',positive=True); b1,b2,a,bb,e=sp.symbols('b1 b2 a b e',real=True); P=p**3; l=1/(1+2*rho*P); b=b1+I*b2; n=b1**2+b2**2; k=1/p; Ra=rho*p**2; nu=2/(1+8*P)
    u=k*P*b; Nn=I*k*u/2-u**2/4+Ra*k**2*P**2*n/(2*(k+2*Ra))-2*Ra**2*(bb+l*a+I*e); Om=(k+2*Ra-k*P*b2)/4
    G=(-I*nu/4*b*(2*(rho-4)-b2)-b**2/4+rho*P*l*n/2-2*rho**2*(bb+l*a+I*e))/((1+2*rho*P-P*b2)/4)
    chk('(7.1) equation',Nn/(k*P*Om)-I*nu*b-P*G)
    M=1-P*b2+l*P**2*n/2+4*P**2*rho**2*l*a; asol=sp.solve(rho*M-4,a)[0]                                                        # a eliminated by the level equation (5.4)
    chk('(7.1) rho-4',(rho-4-4*P*(b2-l*P*n/2-4*P*rho**2*l*a)/M).subs(a,asol))
    al,i1,i2,PP=sp.symbols('alpha I1 I2 PP',real=True); eta=8*sp.pi*PP/(1+8*PP)
    chk('(7.2) nu pi/2=pi-eta',2/(1+8*PP)*sp.pi/2-(sp.pi-eta))
    et=sp.Symbol('eta',real=True); chk('(7.2) Re b(pi/2)=-P f',sp.re(sp.expand((-sp.cos(et)+I*sp.sin(et))*(I*al+PP*(i1+I*i2)),complex=True))+(al*sp.sin(et)+PP*(i1*sp.cos(et)+i2*sp.sin(et))))
    # (7.3): density of k T_B/(8 pi)-1 per ds/(2 pi):  (k/4)[R(k-u2)-R u1'/2+(2/k^2)u1'-4/k]
    d1=sp.Symbol('d1',real=True); dens=k/4*(4/k-Ra*k**2*P**2*n/(2*(k+2*Ra))-4*Ra*Ra**2*a/(k+2*Ra)-Ra*k*P*d1/2+2/k**2*k*P*d1-4/k)
    chk('(7.3)',dens+P**2*(rho*l*n/8+rho**3*l*a+(rho-4)/P*d1/8))
    # ---------------------------------------------------------------- section 9
    zz,ww,eps=sp.symbols('Z w epsilon'); uu=lambda Z,w: w/Z+I/p; dJ=sp.diff(uu(zz*(1+I*eps),ww*(1-I*eps)),eps).subs(eps,0); us=sp.Symbol('u')
    chk('section 9: du(J p)=-2k-2iu',dJ.subs(ww,zz*(us-I/p))+2/p+2*I*us)
    v=sp.symbols('v1:5',real=True); m=sp.symbols('m1:5',real=True)                                                           # p=(Z,w) as real 4-vector (Zx,Zy,wx,wy)
    II=lambda a:(a[2],a[3],-a[0],-a[1]); JJ=lambda a:(-a[1],a[0],a[3],-a[2]); dot=lambda a,b:sum(i*j for i,j in zip(a,b))
    chk('section 9: lambda_p(v)=<I p,v>/2',(dot(m[2:],v[:2])-dot(m[:2],v[2:]))/2-dot(II(m),v)/2)
    chk('section 9: p, Jp, IJp are in ker lambda_p',sum(sp.expand(dot(II(m),t))**2 for t in (m,JJ(m),II(JJ(m))))); chk('section 9: IJ=-JI',sum((i+j)**2 for i,j in zip(II(JJ(m)),JJ(II(m)))))
if __name__=='__main__':
    res=[]
    def rep(name,z): res.append(bool(z)); print(('OK   ' if z else 'FAIL ')+name,flush=True)
    run(rep); print('ALL OK' if all(res) else 'SOME CHECK FAILED')
