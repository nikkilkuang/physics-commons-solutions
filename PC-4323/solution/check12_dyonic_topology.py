"""Section 13 (e != 0, one U(1)): exact checks for Theorem 7.   usage: check12_dyonic_topology.py [a|b|c|d|e]   (default: all)
Equation numbers are those of solution.md, Section 13.
(a) reduction of (1.7)-(1.9), e=1, along K=d_tau without assuming the value of kappa: gam=V^2 eta^2+h, h=E(dX^2+dY^2), eta=dtau+W dY, kap=W_X/E,
    A=al eta-(Gam/2V)*_B d al.  Every component is a combination of F1..F4, Re H, Im H (with Gam V^3 kap in place of k0-3al^2) and of d(Gam V^3 kap+3al^2).
    Symbolic: 30 indeterminate jet coefficients, FLINT polynomials (arithmetic of check7).
(b) K without zeros: divergence form of F2=0, F3=0, the integral identity and the formula for R_B.  Symbolic.
(c) K with zeros (k0=0): the system in the metric q=V gam_B, and the effect of z -> -1/z.  Symbolic.
(d) the identity for D F, F=(1/2)ln( |omega|^2 (1+al^2/V^2) ), in coordinates with omega=dh, gam_B=X^-1(dh^2+T^-2 dk^2), T=Gam V.  Symbolic; with a control.
(e) positive control with the explicit family: F1..F3=0 and the integrated identity (13.3) for K=d_1+d_2; (13.7) for K=d_1 and omega=dphi^2 (then h_11=rho_1=v'_1=0)
    and omega=dx/(xy)+c dphi^2 (all five terms non-zero).  mpmath, 30 digits; every deviation must be < 1e-15.
The exit status is 0 only if all identities hold AND the two negative controls (a wrong coefficient in (a) and in (d)) are detected."""
import sys,time
from fractions import Fraction as Fr
from sympy.polys.fields import field
from sympy import QQ
import check7_one_u1_reduction as c7
from flint import fmpq_mpoly_ctx,Ordering
t0=time.time()
# ---------------------------------------------------------------- (a)
def part_a(mut=Fr(3)):
    NM=[a+str(i) for a in ('V','G','E','a','W') for i in range(6)]
    c7.CT=fmpq_mpoly_ctx.get(NM,Ordering.degrevlex); c7.GN=dict(zip(NM,c7.CT.gens())); c7.B3=[c7.GN['V0'],c7.GN['G0'],c7.GN['E0']]      # positions 0,6,12
    J=c7.J; V,G,E,al,W=[c7.sym(a) for a in ('V','G','E','a','W')]; d=lambda F,k: F.d(k) if k else J.const(0); R3=range(3)
    one,z=J.const(1),J.const(0); om=[one,z,W]; kap=W.d(1)/E
    g=[[V*V*om[i]*om[j]+(E if i==j and i>0 else z) for j in R3] for i in R3]; iV=1/(V*V); iE=1/E; gi=[[iV+W*W*iE,z,-(W*iE)],[z,iE,z],[-(W*iE),z,iE]]
    c=G/(2*V); a=[z,c*d(al,2),-(c*d(al,1))]; A=[al*om[i]+a[i] for i in R3]
    Ga=[[[sum((gi[i][l]*(d(g[l][j],k)+d(g[l][k],j)-d(g[j][k],l)) for l in R3),z)*Fr(1,2) for k in R3] for j in R3] for i in R3]
    Ric=[[sum((d(Ga[i][j][k],i)-d(Ga[i][j][i],k)+sum((Ga[i][i][l]*Ga[l][j][k]-Ga[i][k][l]*Ga[l][j][i] for l in R3),z) for i in R3),z) for k in R3] for j in R3]
    u=sum((gi[i][j]*A[i]*A[j] for i in R3 for j in R3),z); hs=lambda i,j: d(d(G,j),i)-sum((Ga[l][i][j]*d(G,l) for l in R3),z)
    D=[[Ric[i][j]-(hs(i,j)/G-d(G,i)*d(G,j)/(2*G*G)+(1+8*u)/(2*G*G)*g[i][j]-6*A[i]*A[j]/(G*G)) for j in R3] for i in R3]; w=W
    E00=(D[0][0]*iV).v(); E01=D[0][1].v(); E02=(D[0][2]-w*D[0][0]).v(); E11=(D[1][1]*iE).v(); E12=((D[1][2]-w*D[0][1])*iE).v(); E22=((D[2][2]-2*w*D[0][2]+w*w*D[0][0])*iE).v()
    ip=lambda F,H:(d(F,1)*d(H,1)+d(F,2)*d(H,2))*iE; Lap=lambda F:(d(d(F,1),1)+d(d(F,2),2))*iE; gx=lambda F,H: ip(F,H)/(F*H); Ll=lambda F: Lap(F)/F-gx(F,F)
    kk=G*V*V*V*kap; G2=G*G; gg,gv,vv=gx(G,G),gx(G,V),gx(V,V); aa=ip(al,al)
    F1=Ll(G)+gg+gv-(-2/G+2/G2+4*al*al/(G2*V*V))-aa*iV
    F2=Ll(V)+gv+vv-(kk*kk/(2*G2*V*V*V*V)-1/(2*G2)+2*al*al/(G2*V*V))+aa*iV
    F3=Lap(al)+ip(G,al)/G-ip(V,al)/V-(2*al*kk/(G2*V*V)-4*al/G2)
    F4=Ll(E)-gg*Fr(1,2)-2*gv+aa*iV*Fr(1,2)+Fr(3,2)*kk*kk/(G2*V*V*V*V)+Fr(5,2)/G2+14*al*al/(G2*V*V)-2/G
    T=G*V; dq=lambda F,H: d(F,1)*d(H,1)-d(F,2)*d(H,2); ds=lambda F,H: d(F,1)*d(H,2)+d(F,2)*d(H,1)
    HR=(d(d(T,1),1)-d(d(T,2),2)-dq(E,T)*iE-2*dq(G,V)-T*Fr(1,2)*dq(G,G)/G2+Fr(3,2)*G/V*dq(al,al))*iE
    HI=(2*d(d(T,2),1)-ds(E,T)*iE-2*ds(G,V)-T*Fr(1,2)*ds(G,G)/G2+Fr(3,2)*G/V*ds(al,al))*iE
    # d(Gam V^3 kap+3 al^2): first derivatives of kap need only the 2-jet of W
    eX,eY=[(d(kk,k)+2*mut*al*d(al,k)).v() for k in (1,2)]; h=(Fr(1,2)/(G*V)).v()
    f1,f2,f3,f4=[F.v() for F in (F1,F2,F3,F4)]
    r={'(1.9)_00 + F2':E00+f2,'(1.9)_0X - (1/2 Gam V) d_Y(Gam V^3 kap+3al^2)':E01-h*eY,'(1.9)_0Y + (1/2 Gam V) d_X(Gam V^3 kap+3al^2)':E02+h*eX,'(1.9)_XX+YY + F1+F2+F4':E11+E22+f1+f2+f4,
       '(1.9)_XX-YY + Re':E11-E22+(HR/T).v(),'2 (1.9)_XY + Im':2*E12+(HI/T).v(),'(1.8)/Gam - F1':((Lap(G)+ip(V,G)/V-(-2+2/G*(1+2*u)))/G).v()-f1}
    dA=lambda i,j: d(A[j],i)-d(A[i],j); det=V*E; up=[sum((gi[i][j]*A[j] for j in R3),z) for i in R3]; eps=lambda i,j,k: (i-j)*(j-k)*(k-i)//2
    st=lambda i,j: det*sum((eps(k,i,j)*up[k] for k in R3),z); M=[(dA(i,j)-2/G*st(i,j)).v() for i,j in ((0,1),(0,2),(1,2))]
    r['(1.7)_tau X']=M[0]; r['(1.7)_tau Y']=M[1]; r['(1.7)_XY + (E Gam/2V) F3']=M[2]+(E*G/(2*V)).v()*f3
    return r
# ---------------------------------------------------------------- (b)
def part_b():
    K,V,G,al,k0,vv,pv,pp,aa=field('V,G,al,k0,vv,pv,pp,aa',QQ); X=k0-3*al**2; H=QQ(1,2); out={}
    # Lap v, Lap phi, Lap al on B from F2=F1=F3=0; vv=|dv|^2, pv=<dphi,dv>, pp=|dphi|^2, aa=|d al|^2; pa,va enter only the first-order part of F3
    Lv=-(pv+vv)+X**2/(2*G**2*V**4)-1/(2*G**2)+2*al**2/(G**2*V**2)-aa/V**2; Lp=-(pp+pv)-2/G+2/G**2+4*al**2/(G**2*V**2)+aa/V**2
    RB=-pp/2-2*pv+aa/(2*V**2)+3*X**2/(2*G**2*V**4)+QQ(5,2)/G**2+14*al**2/(G**2*V**2)-2/G
    out['(13.4) R_B - [Lap(phi+v)+|dphi|^2/2+|dv|^2+|dal|^2/2V^2+X^2/(Gam^2V^4)+1/Gam^2+8al^2/(Gam^2V^2)]']=RB-(Lp+Lv+pp/2+vv+aa/(2*V**2)+X**2/(G**2*V**4)+1/G**2+8*al**2/(G**2*V**2))
    # div_H(Gam grad v)=Gam(Lap v+<dv,dphi+dv>)
    out['(13.1)']=G*(Lv+pv+vv)-((X**2/(2*V**4)-H+2*al**2/V**2)/G-G*aa/V**2)
    # div_H(Gam V^-2 grad al)=Gam V^-2 (Lap al+<dphi-dv,dal>), F3=0
    S3=2*al*X/(G**2*V**2)-4*al/G**2; I2=G/V**2*S3; out['(13.2)']=I2-(2*al*X/V**4-4*al/V**2)/G
    # integral identity (13.3): k0 X/(Gam V^4) - [ (1/2)Gam|dal|^2/V^2+(1+2al^2/V^2)/Gam ] = 2*(13.1)rhs+(3/2)*( al*(13.2)rhs+Gam|dal|^2/V^2 )
    A1=(X**2/(2*V**4)-H+2*al**2/V**2)/G-G*aa/V**2; A2=al*I2+G*aa/V**2
    out['(13.3) k0 X/(Gam V^4)-[(1/2)Gam|dal|^2/V^2+(1+2al^2/V^2)/Gam] - 2 div(Gam grad v)-(3/2)div(al Gam V^-2 grad al)']=k0*X/(G*V**4)-(G*aa/(2*V**2)+(1+2*al**2/V**2)/G)-2*A1-QQ(3,2)*A2
    return out
# ---------------------------------------------------------------- jets in two coordinates as rational functions
def jets(names,extra=()):
    nm=[]
    for n in names: nm+=[n]+[n+s for s in ('1','2','11','12','22')]
    K,*S=field(nm+list(extra),QQ); s=dict(zip(nm+list(extra),S)); ch=[[],[]]
    for n in names:
        for k,(a,b,c) in enumerate((('1','11','12'),('2','12','22'))): ch[k]+=[(n,n+a),(n+'1',n+b),(n+'2',n+c)]
    def D(f,k):
        f=K(f); r=K(0)
        for x,dx in ch[k-1]:
            y=f.diff(s[x])
            if y!=0: r=r+y*s[dx]
        return r
    return K,s,D
def eqs(K,s,D,e1,e2,V,G,al,k0):
    """F1..F4 and the two trace-free components for gam_B=e1 dx^2+e2 dy^2 (diagonal), general; returns also ip, lap, hess (in coordinates)."""
    ip=lambda F,H: D(F,1)*D(H,1)/e1+D(F,2)*D(H,2)/e2
    def hess(F):
        F1,F2=D(F,1),D(F,2)
        return D(F1,1)-D(e1,1)/(2*e1)*F1+D(e1,2)/(2*e2)*F2, D(F1,2)-D(e1,2)/(2*e1)*F1-D(e2,1)/(2*e2)*F2, D(F2,2)+D(e2,1)/(2*e1)*F1-D(e2,2)/(2*e2)*F2
    lap=lambda F: hess(F)[0]/e1+hess(F)[2]/e2
    # scalar curvature via Christoffel symbols
    g=[e1,e2]
    def G_(i,j,k): # Gamma^i_{jk}, indices 0,1
        t=K(0)
        if i==j: t=t+D(g[i],k+1)
        if i==k: t=t+D(g[i],j+1)
        if j==k: t=t-D(g[j],i+1)
        return t/(2*g[i])
    R=range(2); Ric=lambda j,k: sum((D(G_(i,j,k),i+1)-D(G_(i,j,i),k+1)+sum((G_(i,i,l)*G_(l,j,k)-G_(i,k,l)*G_(l,j,i) for l in R),K(0)) for i in R),K(0))
    RB=Ric(0,0)/e1+Ric(1,1)/e2
    X=k0-3*al**2; pp,pv,vv,aa=ip(G,G)/G**2,ip(G,V)/(G*V),ip(V,V)/V**2,ip(al,al); L=lambda F: lap(F)/F-ip(F,F)/F**2
    F1=L(G)+pp+pv+2/G-2/G**2-4*al**2/(G**2*V**2)-aa/V**2
    F2=L(V)+pv+vv-X**2/(2*G**2*V**4)+1/(2*G**2)-2*al**2/(G**2*V**2)+aa/V**2
    F3=lap(al)+ip(G,al)/G-ip(V,al)/V-2*al*X/(G**2*V**2)+4*al/G**2
    F4=-RB-pp/2-2*pv+aa/(2*V**2)+3*X**2/(2*G**2*V**4)+QQ(5,2)/G**2+14*al**2/(G**2*V**2)-2/G
    T=G*V; h=hess(T); df=lambda F: (D(F,1),D(F,2)); g_,v_,a_=df(G),df(V),df(al)
    M=lambda i,j,Tij: Tij-(g_[i]*v_[j]+v_[i]*g_[j])-T*g_[i]*g_[j]/(2*G**2)+QQ(3,2)*G/V*a_[i]*a_[j]
    HR=M(0,0,h[0])/e1-M(1,1,h[2])/e2; HI=M(0,1,h[1])
    return dict(F1=F1,F2=F2,F3=F3,F4=F4,HR=HR,HI=HI),ip,lap,hess,RB
# ---------------------------------------------------------------- (c)
def part_c():
    K,s,D=jets(['V','G','E','a']); V,G,E,al=s['V'],s['G'],s['E'],s['a']; Q,ip,lap,hess,RB=eqs(K,s,D,E,E,V,G,al,K(0)); T=G*V; out={}
    pot=(9*al**4/V**3+3*V+12*al**2/V)/4; dV=(-27*al**4/V**4+3-12*al**2/V**2)/4; da=(36*al**3/V**3+24*al/V)/4
    qi=lambda F,H: ip(F,H)/V; qlap=lambda F: lap(F)/V                                                    # metric q=V gam_B
    out['(13.5) Lap_q r^2+2-2 pot/r^2 = Gam(F1+F2)']=qlap(T)+2-2*pot/T-G*(Q['F1']+Q['F2'])
    # Hess_q F = Hess_B F - (dv dF+dF dv)/2 + <dv,dF> gam_B/2 : trace-free parts;  2r Hess r = Hess T - dT dT/(2T)
    dv=(D(V,1)/V,D(V,2)/V); dT=(D(T,1),D(T,2)); h=hess(T); tf=[h[0]-dv[0]*dT[0]-dT[0]**2/(2*T),h[1]-(dv[0]*dT[1]+dv[1]*dT[0])/2-dT[0]*dT[1]/(2*T),h[2]-dv[1]*dT[1]-dT[1]**2/(2*T)]
    hz=lambda i,j: (D(al,i)*D(al,j)+D(V,i)*D(V,j))/V**2
    out['(13.5) Hess r, trace-free, 11-22']=(tf[0]-tf[2]+QQ(3,2)*T*(hz(1,1)-hz(2,2)))/E-Q['HR']; out['(13.5) Hess r, trace-free, 12']=tf[1]+QQ(3,2)*T*hz(1,2)-Q['HI']
    # K_q=(1/2V)(R_B-Lap v);  Lap_q r/r=Lap_q T/(2T)-|dT|^2_q/(4T^2)
    Lv=lap(V)/V-ip(V,V)/V**2; Kq=(RB-Lv)/(2*V); rr=qlap(T)/(2*T)-qi(T,T)/(4*T**2); dz2=(qi(al,al)+qi(V,V))/V**2
    out['(13.5) K_q-[Lap r/r+(3/4)|dz|^2+pot/r^4] = -(F1+2F2+F4)/(2V)']=Kq-(rr+QQ(3,4)*dz2+pot/T**2)+(Q['F1']+2*Q['F2']+Q['F4'])/(2*V)
    qv=lambda F: qlap(F)/F-qi(F,F)/F**2
    out['(13.6) Lap v+2<drho,dv>+|dal|^2/V^2+(2/3)V pot_V/r^4 = F2/V']=qv(V)+qi(T,V)/(T*V)+qi(al,al)/V**2+QQ(2,3)*V*dV/T**2-Q['F2']/V
    out['(13.6) V^2 div(V^-2 dal)+2<drho,dal>+(2/3)V^2 pot_al/r^4 = F3/V']=qlap(al)-2*qi(V,al)/V+qi(T,al)/T+QQ(2,3)*V**2*da/T**2-Q['F3']/V
    # inversion z'=-1/z: V'=V/N, al'=-al/N, N=V^2+al^2
    N=V**2+al**2; Vp=V/N; ap=-al/N; pp_=QQ(3,4)*(1/Vp+3*ap**2/Vp**3); out['(ii) pot = (3/4)(1/V\'+3al\'^2/V\'^3)']=pot-pp_
    out['(ii) h is invariant, 11']=(D(ap,1)**2+D(Vp,1)**2)/Vp**2-hz(1,1); out['(ii) h is invariant, 12']=(D(ap,1)*D(ap,2)+D(Vp,1)*D(Vp,2))/Vp**2-hz(1,2)
    lhs=qv(Vp)+qi(T,Vp)/(T*Vp)+qi(ap,ap)/Vp**2-QQ(1,2)*(1/Vp+9*ap**2/Vp**3)/T**2
    # lhs must be a combination of F2, F3 : v'=v-ln N ; coefficient by differentiation: d v' = (1-2V^2/N) dv - (2al/N) dal
    out['(13.9) Lap v\'+2<drho,dv\'>+|dal\'|^2/V\'^2-(1/2)(1/V\'+9al\'^2/V\'^3)/r^4 = (1-2V^2/N)F2/V-(2al/N)F3/V']=lhs-((1-2*V**2/N)*Q['F2']-2*al/N*Q['F3'])/V
    return out
# ---------------------------------------------------------------- (d)
def part_d(control=False):
    """coordinates (h,k): omega=dh closed, div(T omega)=0 <=> T *_B dh = dk ;  gam_B=(dh^2+dk^2/T^2)/X, X=|omega|^2 (for gam_B and for gam)."""
    K,s,D=jets(['V','G','X','a']); V,G,X,al=s['V'],s['G'],s['X'],s['a']; T=G*V; e1,e2=1/X,1/(X*T**2); Q,ip,lap,hess,RB=eqs(K,s,D,e1,e2,V,G,al,K(0)); out={}
    out['div(T grad h)']=D(T*(1/e1)*(1/(X*T)),1)                       # sqrt(det)=1/(X T):  (1/sqrt) d_h( sqrt T X ) : T X/(X T)=1
    # orthonormal frame of gam_B: e_1=sqrt(X) d_h, e_2=sqrt(X) T d_k ;  for a function u: <drho,om^><om^,du>=X rho_h u_h, <drho,du>=ip
    N=(V**2+al**2)/V**2                                                 # 1+al^2/V^2 ;  F=(1/2)ln(X N)
    llap=lambda F: lap(F)/F-ip(F,F)/F**2
    d2F=(llap(X)+llap(N))/2; Fh=(D(X,1)/X+D(N,1)/N)/2; Fk=(D(X,2)/X+D(N,2)/N)/2; rh,rk=D(T,1)/(2*T),D(T,2)/(2*T)
    VDF=d2F-2*(X*rh*Fh-X*T**2*rk*Fk)                                    # V*D F = Lap_B F-2(rho_1F_1-rho_2F_2)
    M=V**2+al**2; Vp=V/M; ap=-al/M; vph=D(Vp,1)/Vp
    h11=X*(D(al,1)**2+D(V,1)**2)/V**2
    rhs=QQ(3,2)*h11+6*X*rh**2+2*X*rh*vph+ip(ap,ap)/(2*Vp**2)+(1+al**2/V**2)/(2*G**2)
    if control: rhs=rhs+X*rh**2
    res=VDF-rhs
    # res must be a linear combination of the equations; Lap ln X enters through R_B, Lap v, Lap al through F2,F3, Hess T through HR,F1+F2
    # solve for the coefficients by differentiating with respect to second derivatives
    names=[n+t for n in ('V','G','X','a') for t in ('11','12','22')]
    keys=['F1','F2','F3','F4','HR','HI']; rows=[[Q[k].diff(s[n]) for k in keys] for n in names]; r=[res.diff(s[n]) for n in names]
    # Gaussian elimination over the field
    A=[row+[b] for row,b in zip(rows,r)]; piv=[]; ro=0
    for c in range(len(keys)):
        p=next((i for i in range(ro,len(A)) if A[i][c]!=0),None)
        if p is None: continue
        A[ro],A[p]=A[p],A[ro]; q=A[ro][c]; A[ro]=[x/q for x in A[ro]]
        for i in range(len(A)):
            if i!=ro and A[i][c]!=0: f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[ro])]
        piv.append(c); ro+=1
    cons=all(A[i][-1]==0 for i in range(ro,len(A))); co={keys[c]:A[i][-1] for i,c in enumerate(piv)}
    comb=res-sum((co[k]*Q[k] for k in co),K(0))
    out['(13.7) second derivatives of the residual are those of a combination of the equations']=K(0) if cons else K(1); out['(13.7) V*DF-[(3/2)h_11+6rho_1^2+2rho_1v\'_1+|dal\'|^2/2V\'^2+(1+al^2/V^2)/(2Gam^2)] - combination']=comb
    if not control: print('   coefficients of the combination:',{k:str(v)[:60] for k,v in co.items() if v!=0})
    return out
# ---------------------------------------------------------------- (e)
def part_e():
    import mpmath as mp
    mp.mp.dps=30; q=mp.mpf
    def fam(Gp,Gm,E,ka,kb):
        g2=Gp*Gm; e=mp.sqrt(E); s=mp.sqrt(g2-E*E); G=lambda x:Gp*x*x+Gm*(1-x)**2+(4*g2/E-2*E)*x*(1-x)
        l11=lambda x:4*(1-x)*(Gp**3*x**3+3*E*Gp**2*x*x*(1-x)+3*Gp*(3*g2-2*E*E)*x*(1-x)**2+E**3*(1-x)**3)/G(x)**2
        l22=lambda x:4*x*(Gm**3*(1-x)**3+3*E*Gm**2*(1-x)**2*x+3*Gm*(3*g2-2*E*E)*(1-x)*x*x+E**3*x**3)/G(x)**2
        l12=lambda x:12*x*(1-x)*(g2-E*E)*(Gp*x*x+Gm*(1-x)**2-E*x*(1-x))/G(x)**2
        a1=lambda x:2*s*(1-x)*(2*Gp*x-E*(1-x))/(e*G(x)); a2=lambda x:2*s*x*(2*Gm*(1-x)-E*x)/(e*G(x))
        V2=lambda x:ka*ka*l11(x)+2*ka*kb*l12(x)+kb*kb*l22(x); al=lambda x:ka*a1(x)+kb*a2(x); det=lambda x:l11(x)*l22(x)-l12(x)**2
        return G,V2,al,det,(l11,l12,l22)
    out={}
    for Gp,Gm in ((q('1.3'),q('2.1')),(q('0.7'),q('4.5'))):              # E=1 (e=1)
        G,V2,al,det,L=fam(Gp,Gm,q(1),q(1),q(1))
        # B: gam_B=Gam dx^2/(xy)+(det/V^2)dth^2; K=d1+d2: eta=(..), kappa from Gam V^3 kap=k0-3al^2; F3 fixes k0: use F2 at one point, then test everything
        V=lambda x: mp.sqrt(V2(x)); w=lambda x: x*(1-x)/G(x); m=lambda x: mp.sqrt(det(x)/V2(x))          # |d x|^2=w, sqrt det gam_B=m/sqrt(w)
        lap=lambda f,x: mp.sqrt(w(x))/m(x)*mp.diff(lambda t: m(t)*mp.sqrt(w(t))*mp.diff(f,t),x); ip=lambda f,g,x: w(x)*mp.diff(f,x)*mp.diff(g,x)
        lG=lambda t: mp.log(G(t)); lV=lambda t: mp.log(V(t))
        F3=lambda x,k0: lap(al,x)+ip(lG,al,x)-ip(lV,al,x)-2*al(x)*(k0-3*al(x)**2)/(G(x)**2*V2(x))+4*al(x)/G(x)**2
        x0=q('0.3'); k0=mp.findroot(lambda k:F3(x0,k),-4)
        F2=lambda x: lap(lV,x)+ip(lG,lV,x)+ip(lV,lV,x)-(k0-3*al(x)**2)**2/(2*G(x)**2*V2(x)**2)+1/(2*G(x)**2)-2*al(x)**2/(G(x)**2*V2(x))+ip(al,al,x)/V2(x)
        F1=lambda x: lap(lG,x)+ip(lG,lG,x)+ip(lG,lV,x)+2/G(x)-2/G(x)**2-4*al(x)**2/(G(x)**2*V2(x))-ip(al,al,x)/V2(x)
        I=lambda f: mp.quad(f,[0,q('.25'),q('.5'),q('.75'),1])                                                # vol=4 dx dphi1 dphi2, constants dropped
        lhs=k0*I(lambda x:(k0-3*al(x)**2)/(G(x)*V2(x)**2)); rhs=I(lambda x: G(x)*ip(al,al,x)/(2*V2(x))+(1+2*al(x)**2/V2(x))/G(x))
        P7=[q(t)/7 for t in range(1,7)]; tag='(Gam+,Gam-)=(%s,%s)'%(mp.nstr(Gp,3),mp.nstr(Gm,3))
        out['K=d1+d2, %s: k0+4'%tag]=abs(k0+4); out['K=d1+d2, %s: max|F1|'%tag]=max(abs(F1(t)) for t in P7); out['K=d1+d2, %s: max|F2|'%tag]=max(abs(F2(t)) for t in P7); out['K=d1+d2, %s: max|F3|'%tag]=max(abs(F3(t,k0)) for t in P7)
        out['K=d1+d2, %s: integrated (13.3), lhs/rhs-1, rhs=%s'%(tag,mp.nstr(rhs,8))]=abs(lhs/rhs-1)
        # K=d1, omega=dphi2: |omega|^2=gam^{22}=l11/det;  F=(1/2)ln(|om|^2(1+al^2/V^2)); V*DF=Lap_H F+<dphi,dF>-4<drho,om^><om^,dF> with <drho,om^>=0
        G,V2,al,det,L=fam(Gp,Gm,q(1),q(1),q(0)); F=lambda t: mp.log(L[0](t)/det(t)*(1+al(t)**2/V2(t)))/2
        DF=lambda x: mp.diff(lambda t: t*(1-t)*mp.diff(F,t),x)/G(x)                                             # Gam^-1 div_H(Gam grad F)=Gam^-1 d_x(Gam*xy/Gam F_x)
        pred=lambda x: (1+al(x)**2/V2(x))/(2*G(x)**2)
        ap=lambda t: -al(t)/(V2(t)+al(t)**2); Vp=lambda t: mp.sqrt(V2(t))/(V2(t)+al(t)**2)                      # rho_1=0,h_11=0 here:  V*DF=|dal'|^2/(2V'^2)+(1+al^2/V^2)/(2Gam^2)
        ex=lambda x: pred(x)+x*(1-x)/G(x)*mp.diff(ap,x)**2/(2*Vp(x)**2)
        out['K=d1, omega=dphi2, %s: max|V*DF-(13.7)|, min V*DF=%s'%(tag,mp.nstr(min(DF(t) for t in P7),5))]=max(abs(DF(t)-ex(t)) for t in P7)
        # K=d1, omega=dx/(xy)+c dphi2: closed, div(Gam omega)=0 (sqrt(det gam) Gam gam^xx/(xy)=const);  |omega|^2=1/(xy Gam)+c^2 l11/det
        for c in (q('0.8'),q(3)):
            om2=lambda t: 1/(t*(1-t)*G(t))+c*c*L[0](t)/det(t); F=lambda t: mp.log(om2(t)*(1+al(t)**2/V2(t)))/2; rho=lambda t: mp.log(G(t)*mp.sqrt(V2(t)))/2
            u1=lambda f,t: mp.diff(f,t)/(G(t)*mp.sqrt(om2(t)))                                                  # <om^,df>=gam^xx (1/(xy)) f_x/|omega|
            D_=lambda t: mp.diff(lambda z: z*(1-z)*mp.diff(F,z),t)/G(t)-4*u1(rho,t)*u1(F,t)
            nn=lambda f,t: t*(1-t)/G(t)*mp.diff(f,t)**2
            terms=lambda t: [q(3)/2*(u1(al,t)**2+u1(lambda z: mp.sqrt(V2(z)),t)**2)/V2(t),2*u1(rho,t)*u1(lambda z: mp.log(Vp(z)),t),6*u1(rho,t)**2,nn(ap,t)/(2*Vp(t)**2),pred(t)]
            small=min(abs(v) for t in P7 for v in terms(t))
            out['K=d1, omega=dx/(xy)+%s dphi2, %s: max|V*DF-(13.7)|, smallest term %s'%(mp.nstr(c,2),tag,mp.nstr(small,3))]=max(abs(D_(t)-sum(terms(t))) for t in P7) if small>1e-6 else q(1)
    return out
if __name__=='__main__':
    P=sys.argv[1:] or ['a','b','c','d','e']; bad=0
    for p in P:
        r={'a':part_a,'b':part_b,'c':part_c,'d':part_d,'e':part_e}[p]()
        for k,v in r.items():
            if p=='e': ok=(v<1e-15); bad+=not ok; print('(e)',k,': %.1e'%float(v),'' if ok else 'TOO LARGE'); continue
            ok=(v==0); bad+=not ok; print('(%s)'%p,k,':','0' if ok else 'NOT 0')
        ctl={'a':('(a) control 3 -> 14/5',part_a,Fr(14,5)),'d':('(d) control 6 rho_1^2 -> 7 rho_1^2',part_d,True)}.get(p)
        if ctl:
            hit=[k for k,v in ctl[1](ctl[2]).items() if not v==0]; print(ctl[0]+': nonzero:',hit); bad+=not hit
        print('   [%.0fs]'%(time.time()-t0)); sys.stdout.flush()
    print('ALL ZERO, CONTROLS DETECTED' if not bad else 'FAILURES: %d'%bad); sys.exit(1 if bad else 0)
