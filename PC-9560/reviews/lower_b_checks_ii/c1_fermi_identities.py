"""c1: exact (rational arithmetic) check of every identity used for (4.13) and (4.14).
Metric g = dd^2 + gamma_AB(x,d) dx^A dx^B with random polynomial gamma (degree 3, rational coefficients).  Curvature is computed from
the Christoffel symbols of the full 3-metric; nothing from the text is used.  Conventions: A = second fundamental form of {d = const}
with respect to +d_d, A_AB = (1/2) d_d gamma_AB, H = tr A;  R(X,Y)Z = [D_X,D_Y]Z - D_[X,Y]Z, Ric(Y,Z) = tr(X -> R(X,Y)Z) (> 0 on spheres).
 (G)  |A|^2 = H^2 - 2K_gamma + R - 2Ric(n,n)
 (C)  div A° = (1/2) dH + Ric(n,.)^T
 (Ri) d_d A_AB = A_AC A^C_B - Rm(e_A,n,n,e_B),   d_d H = -|A|^2 - Ric(n,n)
 (M)  W H[v] = -Lap_{gamma_d} v + H_d + [A_d(Dv,Dv) + Hess_{gamma_d}v(Dv,Dv)]/W^2,  W^2 = 1+|dv|^2 , for N = grad(d-v)/|.|, H = div N
      at an arbitrary point of the graph (d = v(x)), and also for translated graphs at points (x,d) with d different from v(x).
"""
import sympy as sp, random, sys
from sympy import Rational as Q
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 7)
x1,x2,d=sp.symbols('x1 x2 d'); X=[x1,x2,d]
def rnd(deg,scale):
    e=0
    for i in range(deg+1):
        for j in range(deg+1-i):
            for k in range(deg+1-i-j):
                e+=Q(random.randint(-9,9),scale)*x1**i*x2**j*d**k
    return e
ok=True
def chk(name,val):
    global ok
    val=sp.sympify(val); good=(val==0); ok&=good
    print(f'  {name:58s} residual = {val}   {"ok" if good else "FAIL"}')
for trial in range(3):
    print('trial',trial)
    g11=1+rnd(3,40); g22=1+rnd(3,40); g12=rnd(3,40)
    pt={x1:Q(random.randint(-5,5),10),x2:Q(random.randint(-5,5),10),d:Q(random.randint(0,5),10)}
    G=sp.Matrix([[g11,g12,0],[g12,g22,0],[0,0,1]])
    det=g11*g22-g12**2
    Gi=sp.Matrix([[g22/det,-g12/det,0],[-g12/det,g11/det,0],[0,0,1]])
    Gam=[[[sum(Gi[k,l]*(sp.diff(G[l,i],X[j])+sp.diff(G[l,j],X[i])-sp.diff(G[i,j],X[l])) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
    def ev(e):
        r=sp.sympify(e).subs(pt)
        assert r.is_Rational, r
        return r
    Gv=G.subs(pt); Giv=Gi.subs(pt)
    Gamv=[[[ev(Gam[k][i][j]) for j in range(3)] for i in range(3)] for k in range(3)]
    dGam=[[[[ev(sp.diff(Gam[k][i][j],X[m])) for m in range(3)] for j in range(3)] for i in range(3)] for k in range(3)]
    # R^k_{l ij} = d_i Gam^k_{jl} - d_j Gam^k_{il} + Gam^k_{im}Gam^m_{jl} - Gam^k_{jm}Gam^m_{il}   : R(e_i,e_j)e_l = R^k_{l ij} e_k
    def Rup(k,l,i,j): return dGam[k][j][l][i]-dGam[k][i][l][j]+sum(Gamv[k][i][m]*Gamv[m][j][l]-Gamv[k][j][m]*Gamv[m][i][l] for m in range(3))
    Ric=sp.Matrix(3,3,lambda a,b: sum(Rup(k,b,k,a) for k in range(3)))
    Scal=sum(Giv[a,b]*Ric[a,b] for a in range(3) for b in range(3))
    # surfaces d = const
    ga=G[:2,:2]; gai=Gi[:2,:2]
    A=ga.diff(d)/2; H=sum(gai[a,b]*A[a,b] for a in range(2) for b in range(2))
    Av=A.subs(pt); gav=ga.subs(pt); gaiv=gai.subs(pt); Hv=ev(H)
    A2=(gaiv*Av*gaiv*Av).trace()
    g2=[[[sum(gai[k,l]*(sp.diff(ga[l,i],X[j])+sp.diff(ga[l,j],X[i])-sp.diff(ga[i,j],X[l])) for l in range(2))/2 for j in range(2)] for i in range(2)] for k in range(2)]
    g2v=[[[ev(g2[k][i][j]) for j in range(2)] for i in range(2)] for k in range(2)]
    dg2=[[[[ev(sp.diff(g2[k][i][j],X[m])) for m in range(2)] for j in range(2)] for i in range(2)] for k in range(2)]
    def R2up(k,l,i,j): return dg2[k][j][l][i]-dg2[k][i][l][j]+sum(g2v[k][i][m]*g2v[m][j][l]-g2v[k][j][m]*g2v[m][i][l] for m in range(2))
    Kg=sum(gaiv[a,b]*sum(R2up(k,b,k,a) for k in range(2)) for a in range(2) for b in range(2))/2
    chk('(G) |A|^2-H^2+2K-R+2Ric(n,n)',A2-Hv**2+2*Kg-Scal+2*Ric[2,2])
    # Codazzi for the trace-free part
    A0=A-H*ga/2
    dA0=[[[ev(sp.diff(A0[a,b],X[m])) for m in range(2)] for b in range(2)] for a in range(2)]; A0v=A0.subs(pt)
    def cov(m,a,b): return dA0[a][b][m]-sum(g2v[c][m][a]*A0v[c,b]+g2v[c][m][b]*A0v[a,c] for c in range(2))
    for b in range(2):
        divA=sum(gaiv[m,a]*cov(m,a,b) for m in range(2) for a in range(2))
        chk(f'(C) div A0 - dH/2 - Ric(n,.)  comp {b}',divA-ev(sp.diff(H,X[b]))/2-Ric[2,b])
    # Riccati
    for a in range(2):
        for b in range(a,2):
            lhs=ev(sp.diff(A[a,b],d)); AAv=(Av*gaiv*Av)[a,b]
            Rnn=sum(Gv[b,k]*Rup(k,2,a,2) for k in range(3))   # <R(e_a,n)n,e_b>
            chk(f'(Ri) d_d A_{a}{b}',lhs-AAv+Rnn)
    chk('(Ri) d_d H + |A|^2 + Ric(n,n)',ev(sp.diff(H,d))+A2+Ric[2,2])
    # mean curvature of graphs, computed as a divergence in 3D (coordinates), at (x,d) with arbitrary d: translated graph d = v + const
    v=rnd(3,15).subs(d,0)          # a function of x only
    vA=[sp.diff(v,x1),sp.diff(v,x2)]
    gradv=[sum(gai[a,b]*vA[b] for b in range(2)) for a in range(2)]
    W2=1+sum(gai[a,b]*vA[a]*vA[b] for a in range(2) for b in range(2))
    # W*div(U/W) = div U - U(W^2)/(2W^2),  U = d_d - grad v ; div U = (1/sqrt det) d_i(sqrt det U^i)
    U=[-gradv[0],-gradv[1],sp.Integer(1)]
    divU=sum(sp.diff(U[i],X[i])+U[i]*sp.diff(det,X[i])/(2*det) for i in range(3))
    WH=ev(divU)-sum(ev(U[i])*ev(sp.diff(W2,X[i])) for i in range(3))/(2*ev(W2))
    gv=[ev(e) for e in gradv]; vAv=[ev(e) for e in vA]
    hess=sp.Matrix(2,2,lambda a,b: ev(sp.diff(v,X[a],X[b]))-sum(g2v[c][a][b]*vAv[c] for c in range(2)))
    lap=sum(gaiv[a,b]*hess[a,b] for a in range(2) for b in range(2))
    q=lambda T: sum(T[a,b]*gv[a]*gv[b] for a in range(2) for b in range(2))
    chk('(M) W*H[v] + Lap v - H_d - (A+Hess v)(Dv,Dv)/W^2',WH+lap-Hv-(q(Av)+q(hess))/ev(W2))
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
