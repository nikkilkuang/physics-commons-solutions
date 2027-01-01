# independent derivation of Sec. 4 from the blackfold action, and check of 4.3 sign conventions
import sympy as sp, numpy as np
x,W,Tt,mu,ch=sp.symbols('x W T mu chi',positive=True); P=sp.pi
# Kerr string per unit length: mass mu, a=chi mu, r_+=mu(1+s): T_loc=s/(4 pi mu(1+s)), Om_loc=chi/(2 mu (1+s)), entropy 2 pi mu^2(1+s), J=chi mu^2
s=sp.sqrt(1-ch**2); Tl=s/(4*P*mu*(1+s)); Ol=ch/(2*mu*(1+s)); sl=2*P*mu**2*(1+s); jl=ch*mu**2
print('Kerr string: G_loc=mu-T s-Om j =',sp.simplify(mu-Tl*sl-Ol*jl),'  first law:',[sp.simplify(sp.diff(mu,v)-Tl*sp.diff(sl,v)-Ol*sp.diff(jl,v)) for v in (mu,ch)])
# tension: P=-mu/2 = -G_loc (perfect fluid relation P = -(free energy density)), so F=2 pi D |K| ... with mu=|K| f(T,Om2)
# D^2=x(1+x), N=1+x-W x
sol=sp.solve(sp.numer(sp.together(sp.diff(sp.log(x*(1+x)*(1+x-W*x)),x))),W); print('W=Om^2:',[sp.factor(t) for t in sol])
W0=(1+x)*(1+3*x)/(x*(2+3*x)); N=sp.simplify(1+x-W0*x); print('N=|K|^2:',sp.factor(N),' W-1:',sp.factor(sp.together(W0-1)))
D=sp.sqrt(x*(1+x)); ut=1/sp.sqrt(N); O=sp.sqrt(W0)
# stress tensor in (t,phi): T^{ab}=mu u u - mu/2 (h^{ab}+u u); charges Q=-int T^t_b xi^b sqrt(-h)  (M: xi=d_t, J: +T^t_phi)
hinv=sp.diag(-1/(1+x),1/x); h=sp.diag(-(1+x),x); u=sp.Matrix([ut,O*ut]); Tup=mu*u*u.T-mu/2*(hinv+u*u.T)
Tm=Tup*h; M=sp.simplify(-Tm[0,0]*2*P*D); J=sp.simplify(Tm[0,1]*2*P*D); 
R=sp.sqrt(x)
print('M/(3 pi mu R (1+x)^{3/2}) =',sp.simplify(M/(3*P*mu*R*(1+x)**sp.Rational(3,2))),'  J/(pi mu x sqrt((1+3x)(2+3x))) =',sp.simplify(J/(P*mu*x*sp.sqrt((1+3*x)*(2+3*x)))))
S=sp.simplify(2*P*D*ut*sl); J2=sp.simplify(2*P*D*ut*jl); print('S:',S,' J2:',J2,' T:',sp.simplify(sp.sqrt(N)*Tl),' Om2:',sp.simplify(sp.sqrt(N)*Ol))
# 4.3: L=d_t+d_phi
f=lambda e: sp.lambdify(x,e,'numpy')
for xv in (1e-4,1.0,1e4):
    Nn=(1+xv)/(2+3*xv); Dn=np.sqrt(xv*(1+xv)); On=np.sqrt((1+xv)*(1+3*xv)/(xv*(2+3*xv))); utn=1/np.sqrt(Nn); un=np.array([utn,On*utn])
    hn=np.diag([-(1+xv),xv]); L=np.array([1.,1.]); 
    zt=On*xv/(Dn*np.sqrt(Nn)); zphi=(1+xv)/xv*zt/On   # z.u=0 => -(1+x) z^t u^t + x z^phi u^phi=0
    z=np.array([zt,zphi]); print('x=%g  z.z=%.6f z.u=%.1e'%(xv,z@hn@z,z@hn@un), ' l_u=-L.u=%.6f  l_z:=L.z=%.6f'%(-(L@hn@un),L@hn@z),end='  ')
    # delta/(2 pi D mu) directly
    dl=-(L@hn@(np.outer(un,un)-.5*(np.linalg.inv(hn)+np.outer(un,un)))[0]); A=-(L@hn@un)*utn; B=.5*(L@hn@z)*zt
    print('delta/(2piDmu)=%.6f ; rho lu ut - |P| lz zt = %.6f ; with |lz|: %.6f'%(dl,A-B,A-abs(B)))
