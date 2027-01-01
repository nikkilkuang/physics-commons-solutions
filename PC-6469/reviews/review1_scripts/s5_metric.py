# Independent check of Sec. 5.1: use metric (2.1) of 2412.06904 (non-rotating frame), derive induced metric on theta=pi/2,
# check factorisation, monotonicity ingredients, and the Carter equation K_ab^rho T^ab=0 directly by Christoffel symbols.
import sympy as sp, mpmath as mp, random
r,th=sp.symbols('r theta',positive=True); a,b,m,Om,xp,x=sp.symbols('a b m Omega x_p x',positive=True)
Xa,Xb=1-a**2,1-b**2
Dt=1-a**2*sp.cos(th)**2-b**2*sp.sin(th)**2; rho2=r**2+a**2*sp.cos(th)**2+b**2*sp.sin(th)**2
Dr=(r**2+a**2)*(r**2+b**2)*(1+r**2)/r**2-2*m; f=2*m*rho2
# coordinates (t,phi1,phi2,r,theta); omega one-form
w=sp.Matrix([0,a*sp.sin(th)**2/Xa,b*sp.cos(th)**2/Xb,0,0]); e=sp.Matrix([Dt/(Xa*Xb),0,0,0,0])-w
g=sp.zeros(5,5); 
g[0,0]=-Dt*(1+r**2)/(Xa*Xb)          # NOTE: standard Gibbons-Perry-Pope form
g_paper00=-Dt*(1+r**2)*rho2          # as literally printed in (2.1): -Delta_theta (1+r^2) rho^2 dt^2
g=g+f/rho2**2*(e*e.T); g[3,3]+=rho2/Dr; g[4,4]+=rho2/Dt; g[1,1]+=(r**2+a**2)/Xa*sp.sin(th)**2; g[2,2]+=(r**2+b**2)/Xb*sp.cos(th)**2
h=g.subs(th,sp.pi/2)[:2,:2]; h=h.applyfunc(sp.simplify)
print('h =',h)
mp_=(xp+a**2)*(xp+b**2)*(1+xp)/(2*xp)
hx=h.subs(r,sp.sqrt(x))
q=x+1+a**2+xp-b**2*(xp+a**2)*(1+xp)/(xp*(x+b**2))
print('-det h - (x-xp) q/Xa^2 =',sp.simplify(sp.together((-hx.det()-(x-xp)*q/Xa**2).subs(m,mp_))))
v=(Om-a)/Xa; al=1-a*v
N=(al**2-v**2)*x+al**2*(1+a**2)+2*a*al*v-2*m*al**2/(x+b**2)
K=sp.Matrix([1,Om]); print('|K|^2 check:',sp.simplify(sp.together(-(K.T*hx*K)[0]-N)))
print('(alpha^2-v^2)Xi_a:',sp.factor(sp.simplify((al**2-v**2)*Xa)))
wd=sp.simplify((-hx[0,1]/hx[1,1])); print('frame dragging omega_d =',sp.factor(wd)); print(' at horizon minus Omega_c:',sp.simplify(sp.together(wd.subs(m,mp_).subs(x,xp)-a*(1+xp)/(xp+a**2))))
print('q(xp)*xp*(xp+b^2) =',sp.expand(sp.simplify(q.subs(x,xp)*xp*(xp+b**2))))
# --- numerical check of the Carter equation and of Einstein's equation for this form of the metric
mp.mp.dps=40
pars=[(mp.mpf('0.3'),mp.mpf('0.6'),mp.mpf('0.9')),(mp.mpf('-0.95'),mp.mpf('0.4'),mp.mpf('0.5')),(mp.mpf('0.8'),mp.mpf('-0.7'),mp.mpf('0.95'))]
gl=sp.lambdify((r,th,a,b,m),g,'mpmath')
def Gam(R,TH,A,B,M):
    G=lambda RR,TT: mp.matrix(gl(RR,TT,A,B,M)); eps=mp.mpf(10)**-12
    g0=G(R,TH); d={3:(G(R+eps,TH)-G(R-eps,TH))/(2*eps),4:(G(R,TH+eps)-G(R,TH-eps))/(2*eps)}
    return lambda i,j,k: -d[i][j,k]/(2*g0[i,i])      # i=r or theta, j,k in (t,phi1): Gamma^i_jk=-(1/2) g^ii d_i g_jk
for A,B,rp in pars:
    M=(rp**2+A**2)*(rp**2+B**2)*(1+rp**2)/(2*rp**2); 
    for X in (mp.mpf('3.7'),mp.mpf('40')):
        R=mp.sqrt(X); TH=mp.pi/2; 
        # equilibrium Omega from d(D^2 N)/dx=0
        D2=lambda xx: -(gl(mp.sqrt(xx),TH,A,B,M)[0,0]*gl(mp.sqrt(xx),TH,A,B,M)[1,1]-gl(mp.sqrt(xx),TH,A,B,M)[0,1]**2)
        N2=lambda xx,O: -(gl(mp.sqrt(xx),TH,A,B,M)[0,0]+2*O*gl(mp.sqrt(xx),TH,A,B,M)[0,1]+O**2*gl(mp.sqrt(xx),TH,A,B,M)[1,1])
        fun=lambda O: mp.diff(lambda xx: D2(xx)*N2(xx,O),X)
        try: O=mp.findroot(fun,(mp.mpf(1.2),mp.mpf(3)))
        except Exception as ex: print('no root',ex); continue
        G0=mp.matrix(gl(R,TH,A,B,M)); N=N2(X,O)
        if N<0: print('N<0'); continue
        u=[1/mp.sqrt(N),O/mp.sqrt(N)]; # unit velocity
        hh=mp.matrix([[G0[0,0],G0[0,1]],[G0[0,1],G0[1,1]]]); hi=hh**-1
        # T^{ab}= rho u u + P (h^{ab}+u u), rho=1,P=-1/2
        Tab=[[u[i]*u[j]*mp.mpf(1)-mp.mpf(1)/2*(hi[i,j]+u[i]*u[j]) for j in range(2)] for i in range(2)]
        Ga=Gam(R,TH,A,B,M)
        Fr=sum(Tab[i][j]*Ga(3,i,j) for i in range(2) for j in range(2)); Fth=sum(Tab[i][j]*Ga(4,i,j) for i in range(2) for j in range(2))
        nrm=sum(abs(Tab[i][j]*Ga(3,i,j)) for i in range(2) for j in range(2))
        print('a=%s b=%s rp=%s x=%s: Omega_eq=%s  K^r_ab T^ab=%s (scale %s)  K^th T=%s'%(mp.nstr(A,3),mp.nstr(B,3),mp.nstr(rp,3),mp.nstr(X,3),mp.nstr(O,8),mp.nstr(Fr,3),mp.nstr(nrm,3),mp.nstr(Fth,3)))
