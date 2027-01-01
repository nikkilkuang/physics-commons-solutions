"""Own derivation of the ring potential around Kerr-AdS5 from the Gibbons-Perry-Pope (Kerr-Schild-like, non-rotating at infinity) form, a different metric form from the project's check:
 ds2 = -W(1+r^2)dt^2 + (2m/U)(W dt - sum a_i mu_i^2 dphi_i/Xi_i)^2 + sum (r^2+a_i^2)/Xi_i (mu_i^2 dphi_i^2 + dmu_i^2) + U dr^2/(V-2m) - (1/(W(1+r^2)))(sum (r^2+a_i^2)/Xi_i mu_i dmu_i)^2,
 W=sum mu_i^2/Xi_i, U=sum mu_i^2/(r^2+a_i^2) prod(r^2+a_j^2), V=(1+r^2)prod(r^2+a_j^2)/r^2.
Checks: Ricci tensor numerically = -4 g; det h and |K|^2 formulas of Sec. 5.1; charges by Komar-type comparison via the horizon first law done in r3_01."""
import sympy as sp, mpmath as mp
mp.mp.dps=50
def metric(r,th,a,b,m,X=mp):
    s,c=X.sin(th),X.cos(th); Xa,Xb=1-a*a,1-b*b; W=s*s/Xa+c*c/Xb; U=(r*r+b*b)*s*s+(r*r+a*a)*c*c; V=(1+r*r)*(r*r+a*a)*(r*r+b*b)/(r*r)
    e=(W,-a*s*s/Xa,-b*c*c/Xb); g=[[2*m/U*e[i]*e[j] for j in range(3)] for i in range(3)]; g[0][0]-=W*(1+r*r); g[1][1]+=(r*r+a*a)*s*s/Xa; g[2][2]+=(r*r+b*b)*c*c/Xb
    grr=U/(V-2*m); gthth=(r*r+a*a)/Xa*c*c+(r*r+b*b)/Xb*s*s-((r*r+a*a)/Xa*s*c-(r*r+b*b)/Xb*c*s)**2/(W*(1+r*r)); return g,grr,gthth
def G(R,TH,par):
    g,grr,gt=metric(R,TH,*par); M=mp.zeros(5,5)
    for i in range(3):
        for j in range(3): M[i,j]=g[i][j]
    M[3,3]=grr; M[4,4]=gt; return M
def ricci(R,TH,par,h=mp.mpf(10)**-10):
    co=[(1,mp.mpf(4)/5),(2,-mp.mpf(1)/5),(3,mp.mpf(4)/105),(4,-mp.mpf(1)/280)]
    def d(f,i,R,TH): 
        s=None
        for k,w in co:
            t=(f(R+k*h*(i==3),TH+k*h*(i==4))-f(R-k*h*(i==3),TH-k*h*(i==4)))*w; s=t if s is None else s+t
        return s/h
    def Gam(R,TH):
        gi=G(R,TH,par)**-1; dg={i:d(lambda x,y:G(x,y,par),i,R,TH) for i in (3,4)}; o=mp.zeros(25,5)
        for A in range(5):
            for B in range(5):
                for C in range(5):
                    s=mp.mpf(0)
                    for D in range(5): s+=gi[A,D]*((dg[B][D,C] if B>2 else 0)+(dg[C][D,B] if C>2 else 0)-(dg[D][B,C] if D>2 else 0))
                    o[5*A+B,C]=s/2
        return o
    Ga=Gam(R,TH); dG={i:d(Gam,i,R,TH) for i in (3,4)}; Ric=mp.zeros(5,5)
    for B in range(5):
        for C in range(5):
            s=mp.mpf(0)
            for A in range(5):
                if A>2: s+=dG[A][5*A+B,C]
                if C>2: s-=dG[C][5*A+B,A]
                for D in range(5): s+=Ga[5*A+A,D]*Ga[5*D+B,C]-Ga[5*A+C,D]*Ga[5*D+B,A]
            Ric[B,C]=s
    return Ric,G(R,TH,par)
par=(mp.mpf('0.37'),mp.mpf('-0.62'),mp.mpf('1.9')); Ric,g=ricci(mp.mpf('1.9'),mp.mpf('0.7'),par); print('max|R_ab+4g_ab| =',mp.nstr(max(abs(Ric[i,j]+4*g[i,j]) for i in range(5) for j in range(5)),4))
x,xp,a,b,m,O=sp.symbols('x x_p a b m O',real=True)
g,_,_=metric(sp.sqrt(x),sp.pi/2,a,b,m,sp); Xa=1-a**2
det=sp.simplify(g[0][1]**2-g[0][0]*g[1][1]); mm=(xp+a**2)*(xp+b**2)*(1+xp)/(2*xp); q=x+1+a**2+xp-b**2*(xp+a**2)*(1+xp)/(xp*(x+b**2))
print('-det h formula:',sp.simplify(det.subs(m,mm)-(x-xp)*q/Xa**2)); K2=-(g[0][0]+2*O*g[0][1]+O**2*g[1][1])
print('|K|^2 formula:',sp.simplify(K2-(1+(1-O**2)*(x+a**2)/Xa-2*m*(1-a*O)**2/(Xa**2*(x+b**2)))))
T0=xp*(1+xp)*(2*xp+a**2+b**2)-(xp+a**2)*(xp+b**2); print('q(x+)*x+*(x++b^2) - T-condition:',sp.simplify(sp.expand(q.subs(x,xp)*xp*(xp+b**2)-T0)))
wd=-g[0][1]/g[1][1]; print('omega_d(x+)=Omega_c1:',sp.simplify(wd.subs(m,mm).subs(x,xp)-a*(1+xp)/(xp+a**2)))
print('1/omega_d - a =',sp.factor(sp.simplify(1/wd-a)))
