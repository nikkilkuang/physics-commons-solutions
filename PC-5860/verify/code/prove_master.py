"""Symbolic PROOFS in the rational function field Q(w,x,n,c) (w=sqrt z) of the linear facts of Section 3 of solution.md,
for p=(1-x^2)(1+q x^2)+c x in place of p0 (c=0 is the case of the text, c!=0 is used in Remark 7.4), V=-2p_xx+p_x^2/p-2 lam B:
 (i)   curvature: r^{2-n}[dR(l,e1,l,e1)-dR(l,e2,l,e2)+2i dR(l,e1,l,e2)] = S1+i S2,  S1=n(n-1)(a-c/2)-G''-(beta'-P')G', S2=n(n-1)h+Theta G'
       modulo the h-equation (used once), G=b+c/2;
 (ii)  y=e^{-2i theta}(S1+i S2)/(n(n-1)) solves H_z y=E n(n+1) y modulo (CI),(CR);
 (iii) (CI),(CR) are propagated by the linear system.          usage: prove_master.py [i|ii|iii]"""
import sys, time
from sympy.polys.fields import field
from sympy import QQ
K,w,x,n,cc=field('w,x,n,c',QQ); q_=lambda a,b=1: K(QQ(a,b)); Z=q_(0); O=q_(1)
z=w**2; lam=3*(1-z)/(3+z); d=z*(1-z)/(3+z); E=z-lam; mu=2*lam/E; j=(3+z)/(3-z)
B=1+z*x**2; p0=(1-x**2)*(1+d*x**2)+cc*x; q=p0/E; P1=p0.diff(x)/(2*p0); be=B.diff(x)/B; th2=2*w/B; ps=2*P1-be
V=-2*p0.diff(x).diff(x)+p0.diff(x)**2/p0-2*lam*B                       # equals V_z for c=0, see lame_exact.py
class L(list):                               # linear forms with coefficients in K
    def __add__(s,o): return L(a+b for a,b in zip(s,o))
    def __sub__(s,o): return L(a-b for a,b in zip(s,o))
    def __neg__(s): return L(-a for a in s)
    def __mul__(s,c): return L(a*c for a in s)
    __rmul__=__mul__
def system():
    ev=lambda k: L(O if i==k else Z for i in range(8)); b,bx,c,cx,h,hx,a,ax=[ev(k) for k in range(8)]
    Th2=q*th2**2; Vh=q*th2*(hx+ps*h)-Th2*(b+2*a); psdd=q*ps.diff(x)+q*P1*ps; W=psdd-q*ps**2+q*P1*ps; sec=lambda rhs,fx: rhs*(1/q)-P1*fx
    axx=sec(-(n**2+2*n)*a-2*q*P1*ax-mu*B*(b+c),ax); bxx=sec(-(n**2+n)*b-q*P1*bx+2*n*a+q*be*ax-2*Vh+mu*B*(b+c),bx)
    cxx=sec(-n**2*c+2*n*b+q*be*bx+3*Vh-mu*B*(b+c),cx); hxx=sec(-(n**2+n)*h-q*P1*hx-W*h+q*th2*(2*bx+3*ax),hx)
    flow=[bx,bxx,cx,cxx,hx,hxx,ax,axx]
    def D(F):
        r=L(f.diff(x) for f in F)
        for f,g in zip(F,flow):
            if f!=0: r=r+f*g
        return r
    CI=bx+q_(1,2)*cx-n*(ax+P1*a-(P1/2)*c-(be/2)*(b+2*a)+(th2/2)*h)
    CR=2*n*(n+1)*a-n*(2*b+c)+mu*B*(b+c)+q*P1*cx+q*be*(bx+2*ax)-Vh
    return D,CI,CR,(a,ax,b,bx,bxx,c,cx,cxx,h,hx),W
def reduce(F,CI,CR):
    """subtract multiples of CI,CR to eliminate ax (index 7) and a (index 6); returns the remainder"""
    e=CR-(CR[7]/CI[7])*CI; F=F-(F[7]/CI[7])*CI; return F-(F[6]/e[6])*e
def ii():
    D,CI,CR,(a,ax,b,bx,bxx,c,cx,cxx,h,hx),W=system(); Gx=bx+q_(1,2)*cx; Gdd=q*(bxx+q_(1,2)*cxx)+q*P1*Gx
    S1=n*(n-1)*(a-q_(1,2)*c)-Gdd-q*(be-P1)*Gx; S2=n*(n-1)*h+q*th2*Gx; t=w/B; tx=t.diff(x); p1=p0.diff(x); nu=E*n*(n+1)
    S1x,S2x=D(S1),D(S2); S1xx,S2xx=D(S1x),D(S2x)
    re=-p0*(S1xx+4*t*S2x+2*tx*S2-4*t**2*S1)-p1*(S1x+2*t*S2)+(V-nu)*S1; im=-p0*(S2xx-4*t*S1x-2*tx*S1-4*t**2*S2)-p1*(S2x-2*t*S1)+(V-nu)*S2
    return all(v==0 for v in reduce(re,CI,CR)) and all(v==0 for v in reduce(im,CI,CR))
def iii():
    D,CI,CR,_,_=system(); return all(v==0 for v in reduce(D(CI),CI,CR)) and all(v==0 for v in reduce(D(CR),CI,CR))
def i():
    k=2*w/j; X0=j**2*p0/B; Y0x=2*w*j**2*p0/B**2; N=16               # jets a0..a3,b0..b3,c0..c3,h0..h3
    e=lambda f,m=0: L(O if t==4*'abch'.index(f)+m else Z for t in range(N))
    def Dx(F):
        r=[f.diff(x) for f in F]
        for t in range(N):
            if t%4<3: r[t+1]=r[t+1]+F[t]
            else: assert F[t]==0
        return L(r)
    a,b,c,h=[e(f) for f in 'abch']; zero=L([Z]*N); psi1=b+2*a; G0=E*B
    al=((a-psi1*2)*Y0x+Dx(h*X0))*(j*p0/X0**2/(n+1)); R4=range(4)
    # components: (coefficient at r=1, r-power); g background, H perturbation
    g={(0,0):(-G0+X0*k*k,2),(0,1):(-X0*k,1),(1,1):(X0,0),(2,2):(B/E,-2),(3,3):(B/p0,0)}
    H={(0,0):(b*G0+psi1*(X0*k*k)+al*(2*X0*k),n+2),(0,1):(psi1*(-X0*k)-al*X0,n+1),(1,1):(psi1*X0,n),(2,2):((b+c)*(B/E),n-2),(3,3):((b+c)*(B/p0),n)}
    def comp(T,u,v,zz): return T.get((min(u,v),max(u,v)),(zz,0))
    def jets(T,zz,dx):
        v0=[[None]*4 for _ in R4]; v1=[[None]*4 for _ in R4]; v2=[[None]*4 for _ in R4]
        for u in R4:
            for v in R4:
                f,p=comp(T,u,v,zz); p=q_(p) if isinstance(p,int) else p; fx=dx(f); fxx=dx(fx)
                v0[u][v]=f; v1[u][v]=[zz,zz,f*p,fx]; v2[u][v]=[[zz]*4,[zz]*4,[zz,zz,f*(p*(p-1)),fx*p],[zz,zz,fx*p,fxx]]
        return v0,v1,v2
    g0,dg,ddg=jets(g,Z,lambda f:f.diff(x)); H0,dH,ddH=jets(H,zero,Dx)
    det=g0[0][0]*g0[1][1]-g0[0][1]**2; gi=[[Z]*4 for _ in R4]; gi[0][0]=g0[1][1]/det; gi[1][1]=g0[0][0]/det; gi[0][1]=gi[1][0]=-g0[0][1]/det; gi[2][2]=1/g0[2][2]; gi[3][3]=1/g0[3][3]
    half=q_(1,2); Gl=[[[half*(dg[s][u][v]+dg[s][v][u]-dg[u][v][s]) for v in R4] for u in R4] for s in R4]; dGl=[[[(dH[s][u][v]+dH[s][v][u]-dH[u][v][s])*half for v in R4] for u in R4] for s in R4]
    Gu=[[[sum((gi[p][s]*Gl[s][u][v] for s in R4),Z) for v in R4] for u in R4] for p in R4]
    dgi=[[-sum((H0[s][u]*(gi[p][s]*gi[u][v]) for s in R4 for u in R4 if gi[p][s]!=0 and gi[u][v]!=0),zero) for v in R4] for p in R4]
    def dR(a_,b_,c_,d_):
        t=(ddH[a_][d_][b_][c_]+ddH[b_][c_][a_][d_]-ddH[a_][c_][b_][d_]-ddH[b_][d_][a_][c_])*half
        for p in R4:
            t=t+dGl[p][b_][c_]*Gu[p][a_][d_]+dGl[p][a_][d_]*Gu[p][b_][c_]-dGl[p][b_][d_]*Gu[p][a_][c_]-dGl[p][a_][c_]*Gu[p][b_][d_]
            for s in R4:
                m=Gl[p][b_][c_]*Gl[s][a_][d_]-Gl[p][b_][d_]*Gl[s][a_][c_]
                if m!=0: t=t+dgi[p][s]*m
        return t
    l={0:1/E,2:O,1:k/E}; com=lambda m1,m2: sum((dR(u,m1,v,m2)*(l[u]*l[v]) for u in l for v in l),zero)
    p=p0/B; S1=com(3,3)*p-com(1,1)*(1/(j**2*p)); S2=com(3,1)*(q_(2)/j)
    ax,bx,cx,hx=e('a',1),e('b',1),e('c',1),e('h',1); Gx=bx+cx*half; Gxx=e('b',2)+e('c',2)*half; Gdd=Gxx*q+Gx*(q*P1)
    T1=(a-c*half)*(n*(n-1))-Gdd-Gx*(q*(be-P1)); T2=h*(n*(n-1))+Gx*(q*th2); r1=S1-T1; r2=S2-T2
    D,CI,CR,_,W=system(); hE=e('h',2)*q+hx*(2*q*P1)+h*(n**2+n+W)-(bx*2+ax*3)*(q*th2)      # h''+P'h'+(n^2+n+W)h-Theta(2b'+3a')
    f=r2[14]/hE[14]; r2=r2-hE*f
    return all(v==0 for v in r1) and all(v==0 for v in r2)
if __name__=='__main__':
    for name in (sys.argv[1:] or ['i','ii','iii']):
        t=time.time(); print('(%s) holds identically in Q(w,x,n,c): %s  %.0fs'%(name,{'i':i,'ii':ii,'iii':iii}[name](),time.time()-t),flush=True)
