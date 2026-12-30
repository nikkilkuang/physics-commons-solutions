# (4.5)+(4.6)+App.A for NON-INTEGER / random L, M, Lambda : axisymmetric Y solving Y''=-cot Y'-L Y. Radial functions random polynomials in r,1/r. high precision evaluation
import sympy as sp, random, time, sys
from lin import lin_einstein
t0=time.time(); random.seed(int(sys.argv[1]))
ta,r,th,ph=sp.symbols('tau r theta phi',positive=True)
rq=lambda a,b,d: sp.Rational(random.randint(a,b),d)
M=rq(3,15,10); La=rq(-9,9,7); L=rq(5,90,7)
if sys.argv[2]=='S': M=sp.Integer(1); La=sp.Integer(0)
f=1-2*M/r-La*r**2/3; fp=sp.diff(f,r)
Yf=sp.Function('Y')(th); s,c=sp.sin(th),sp.cos(th); Yt=sp.diff(Yf,th); Ytt=sp.diff(Yf,th,2)
def rf(): return sum(rq(-9,9,3)*r**(-j) for j in range(0,3))+rq(1,9,5)*r+rq(1,9,11)*r**2
A,B,I,J,G,P,Q=[rf() for _ in range(7)]
X=[ta,r,th,ph]; g=sp.diag(f,1/f,r**2,r**2*s**2)
v=[0,s*Yt]; vthph=sp.diff(v[1],th)-2*(c/s)*v[1]
def tens(A,B,I,J,G,P,Q,two=2):
    k=sp.zeros(4,4)
    k[0,0]=two*A*Yf*f; k[1,1]=B*Yf/f; k[1,2]=k[2,1]=I*Yt; k[1,3]=k[3,1]=P*s*Yt
    k[2,2]=r**2*(J*Yf+G*Ytt); k[3,3]=r**2*(J*Yf*s**2+G*s*c*Yt); k[2,3]=k[3,2]=r**2*Q*vthph
    return k
k=tens(A,B,I,J,G,P,Q)
_,_,_,_,dE=lin_einstein(g,k,X)
D=lambda e,n=1: sp.diff(e,r,n)
h=sp.Rational(1,2)
Ap,Bp,Ip,Jp,Gp=[D(u) for u in (A,B,I,J,G)]; App,Jpp,Gpp=D(A,2),D(J,2),D(G,2)
Ett=f*Jpp+(3*f/r+fp/2)*Jp-(L-2)/(2*r**2)*J-f/r*Bp-(f/r**2+fp/r+L/(2*r**2))*B+L*(f/r**2*Ip+(f/r+fp/2)*I/r**2-f/2*Gpp-(3*f/(2*r)+fp/4)*Gp)
Err=2*f/r*Ap-L/r**2*A+(f/r+fp/2)*Jp-(L-2)/(2*r**2)*J-(f/r**2+fp/r)*B+L*((f/r+fp/2)*I/r**2-(f/(2*r)+fp/4)*Gp)
Erth=-Ap+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-I/r**2-Jp/2+Gp/2
EO=f*App+(f/r+3*fp/2)*Ap-L/r**2*A-(f/(2*r)+fp/4)*Bp-(f/r**2+fp/r+(L-2)/(2*r**2))*B+f/2*Jpp+(f/r+fp/2)*Jp+L*(f/r**2*Ip+fp/r**2*I-f/2*Gpp-(f/r+fp/2)*Gp)
Etf=(-A-B/2+f*Ip+fp*I)/r**2-f/2*Gpp-(f/r+fp/2)*Gp
Ph=P-r**2*D(Q); Ers=(L-2)/(2*r**2)*Ph; Etfs=D(f*Ph)/(2*r**2)
exp=tens(Ett*h,Err,Erth,EO,Etf,Ers,Etfs)
d2=-c/s*Yt-L*Yf; cur=d2; ders={2:d2}
for o in range(3,6):
    cur=sp.diff(cur,th).subs(sp.diff(Yf,th,2),d2); ders[o]=cur
def ev(e,pt):
    for o in range(5,1,-1): e=e.subs(sp.diff(Yf,th,o),ders[o])
    e=e.subs(Yt,pt['Y1']).subs(Yf,pt['Y0'])
    return sp.N(e.subs({r:pt['r'],th:pt['th']}),40)
mx=0;ref=0
for i in range(4):
    for j in range(i,4):
        d=(dE[i,j]+La*k[i,j]-exp[i,j]).doit()
        for t in range(2):
            pt=dict(r=rq(21,40,9),th=rq(3,28,10),Y0=rq(-9,9,4)+sp.Rational(1,3),Y1=rq(-9,9,5)+sp.Rational(1,7))
            mx=max(mx,abs(ev(d,pt))); ref=max(ref,abs(ev(exp[i,j],pt)))
print('seed',sys.argv[1],'M,La,L=',M,La,L,'max defect %.2e'%mx,'typical size %.2e'%ref)
# gauge
a,b,p=[rf() for _ in range(3)]
xi=[0,a*Yf,b*Yt,p*r**2*s*Yt]; gi=g.inv()
Gam=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[m])+sp.diff(g[l,m],X[j])-sp.diff(g[j,m],X[l])) for l in range(4))/2 for m in range(4)] for j in range(4)] for i in range(4)]
Lie=sp.Matrix(4,4,lambda i,j: sp.diff(xi[j],X[i])+sp.diff(xi[i],X[j])-2*sum(Gam[l][i][j]*xi[l] for l in range(4)))
kk=tens(fp*a/2,2*f*D(a)+fp*a,a+D(b)-2*b/r,2*f/r*a,2*b/r**2,r**2*D(p),p)
mx=0
for i in range(4):
    for j in range(i,4):
        pt=dict(r=rq(21,40,9),th=rq(3,28,10),Y0=rq(-9,9,4)+sp.Rational(1,3),Y1=rq(-9,9,5)+sp.Rational(1,7))
        mx=max(mx,abs(ev((Lie-kk)[i,j].doit(),pt)))
print('   gauge (4.5) max defect %.2e'%mx,' time %.1f'%(time.time()-t0))
