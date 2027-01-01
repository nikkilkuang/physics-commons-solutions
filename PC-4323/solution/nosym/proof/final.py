"""Final inequality of the existence proof, evaluated in ball arithmetic. usage: final.py linear.json supnorms.json residual.json pointwise.json fac out.json   (the ball is |psi_2|<=fac*eta2, |psi_1|<=fac*eta1)"""
import sys,json; from flint import arb,ctx; ctx.prec=100
if not __debug__: raise SystemExit("do not run with python -O or PYTHONOPTIMIZE: the inequalities are enforced by assert")
SPHI,T0=4,8
def A(x): return arb(x)
def up(x): return arb(float(arb(x).upper())*(1+1e-15)+1e-300)
sq=lambda x: arb(x).sqrt()
def resid(R,C):
    """weighted residual (eta2,eta1) from the integrals of resid.json"""
    n,nM=R['n'],R['nM']; D1,D2,p1,p2,b1,q1=[A(v) for v in R['defects']]; lam=A(R['lamP']); zm=A(C['z'][0]); zM=A(C['z'][1]); m=[sq(v)*(1+arb('1e-8')) for v in R['moments_s2k']]; Pm=A(C['P'][1]); m1=A(C['sM']); GY=A(R['glob']['dY']); Gz=A(R['glob']['dz']); q3=sq(3); q2=sq(2)
    # pointwise: |dM| <= (s/lam) D1 , |E dM| <= (s/lam)(D2+(s/lam) D1 GY) , |Y| <= Pm/s, |M| <= m1/s ; moments m[k]=|s^k|_L2
    dphi=p1/zm; Edphi=(p2+Gz*dphi)/zm; phi=A(R['glob']['p'])+dphi; b=A(R['glob']['b'])+b1
    e1=(2*q2*Pm/lam)*D2*m[2]+(2*q2*Pm/lam**2)*GY*D1*m[3]+(1+q3)*(4*m1/lam*D1*m[2]+2/lam**2*D1**2*m[4])+m[2]*(A(1.5)*(2*phi+dphi)*dphi+q3*(2*zM+3*zM**2+A(1.5)*q1)*q1+6*(2*b+b1)*b1)
    e2=A(.5)*(q3*Pm*Edphi*m[1]+q2*(dphi*m1*m[1]+phi*D1/lam*m[3])+m[2]*((2*zM+4*zM**2+2*q1)*q1+4*(2*b+b1)*b1))
    e3=m[2]*2*zM*b1; e4=q2*D1/lam*(b/zm)*m[3]+2*dphi*(b/zm)*m[2]
    v=[(A(x)+A(y))*(1+arb('1e-8'))+z for x,y,z in zip(R['L2_s2'],R['eval'],(e1,e2,e3,e4))]      # 1e-8: rounding of the sums
    sm=A(C['sigh'][0]); eta2=sq(v[0]**2+SPHI**2*v[1]**2)/sm; eta1=A(C['sz3'][1])/T0/sm*sq(v[2]**2+v[3]**2); deg=2*n+2*nM+40
    supr=sq((A(deg)+2)**3/3)*v[0]+(2*q2*Pm/lam)*D2*A(C['s'][1])**2+100*A(C['s'][1])**3*(D1*(GY+m1)+b1+q1+dphi)      # crude bound of sup s^2|Ric-S|
    return up(eta2),up(eta1),up(supr),[float(x.upper()) for x in v],[float(x.upper()) for x in (e1,e2,e3,e4)]
def linear(G,t,r,eta,lam2):
    """x-bound eps, block bounds for the inverse: returns function F=(F2,F1)-> (W,B,EW,EB)"""
    E=[[A(v) for v in row] for row in G['E']]; kt=G['kt']; k=[A(kt['Ew']),A(kt['w']),A(kt['b'])]; dd=sum(k[i]*(E[i][0]+E[i][2]) for i in range(3)); d0=sum(k[i]*(E[i][1]+E[i][3]) for i in range(3)); M,M1,nu=G['M'],G['M1'],A(G['nu']); La=A((M+1)*(M+3))+nu; sg=A(G['sigma'])+d0
    def rhs(x): c=sg*x+dd; a=La*c/2; return (1/La+La*c*c/4) if a<1 else c
    x=1/sq(La)
    for it in range(200): x=up(sq(rhs(x))*(1+arb(1e-9)))
    assert rhs(x)<=x*x; lt=lam2+nu; al=1-lt*x*x; assert al>0,('not contracting',al)
    K=G['K']; k2=[A(K[a+'<-f2']) for a in ('Ew','w','Eb','b')]; k1=[A(K[a+'<-f1']) for a in ('Ew','w','Eb','b')]; m1=sq(A(M1*(M1+2))); kk=[k2,k1]; De=A(G['Delta'])      # the bounds in linear.json contain the rounding errors of the matrices
    D=[[sum((m1*E[0][j]+E[1][j])*kk[b][j] for j in range(4))+De for b in range(2)],[sum(E[2][j]*kk[b][j] for j in range(4))+De for b in range(2)]]      # rows: output 2,1
    det=(1-D[0][0])*(1-D[1][1])-D[0][1]*D[1][0]; assert det>0 and D[0][0]<1 and D[1][1]<1; Di=[[(1-D[1][1])/det-1,D[0][1]/det],[D[1][0]/det,(1-D[0][0])/det-1]]; k0=[[kk[b][j]+sum(kk[c][j]*Di[c][b] for c in range(2)) for j in range(4)] for b in range(2)]; d=G['d']; dm=[[A(d['rows2<-f2']),A(d['rows2<-f1'])],[A(d['rows1<-f2']),A(d['rows1<-f1'])]]
    def solve(F):
        u0=[sum(k0[b][j]*F[b] for b in range(2)) for j in range(4)]; Fc=[F[c]+sum(Di[c][b]*F[b] for b in range(2)) for c in range(2)]; G2=F[0]+sum(dm[0][c]*Fc[c] for c in range(2))+sum(E[1][j]*u0[j] for j in range(4)); G1=F[1]+sum(dm[1][c]*Fc[c] for c in range(2))+sum(E[2][j]*u0[j] for j in range(4)); e0=sum(E[0][j]*u0[j] for j in range(4)); be=t*(G2*x+e0); ga=r*(1+1/eta)*G1**2; X=(be+sq(be**2+4*al*ga))/(2*al); y=x*X
        return [up(v) for v in (u0[1]+y,u0[3]+y,u0[0]+X,u0[2]+X)]
    return solve,dict(eps_inv=float((1/x).lower()),lam2eps2=float((lt*x*x).upper()),delta_d=float(dd.upper()),delta_0=float(d0.upper()),alpha=float(al.lower()),k0=[[float(v.upper()) for v in row] for row in k0])
def nonlinear(C,F,eta2,eta1,u,verbose=True):
    """bounds of |Q_2|,|Q_1| for |f_2|<=F[0],|f_1|<=F[1] and u=(W,B,EW,EB)"""
    W,B,EW,EB=u; q=lambda k: A(C[k]); q2,q3,q6=sq(2),sq(3),sq(6); P=A(C['P'][1]); Pmn=A(C['P'][0]); s0,s1=A(C['sigh'][0]),A(C['sigh'][1]); C21=T0*q('ci')*sq(144+16*SPHI**2); J=P*EW+(q6*q('N')+q('kap'))*W; DB=P*EB+(q2*q('N')+q('kap'))*B; Da=DB+q('cd')*B; R=F[0]+q('Z')*W+C21*B; Rp=2*R; K=q('K'); rm=-A(C['ricmin']); si=q('si')
    N2=si*J+sq(si**2*J**2+Rp**2+2*si*J*Rp+(rm+3*K)*J**2+6*K**2*W**2+2*sq(6)*si*K*J*W)
    best=None
    for k in range(400):
        be=1.03**k*.2; mu=1+be*be; c=(math.pi/(4*be)/math.tanh(math.pi*be))**.5; v=c*(2*float(((s1/Pmn)**2).upper())*float((R/s0).upper())+mu*float((s1*W).upper())); best=min(best,(v,be)) if best else (v,be)
    be=A(best[1]); pi=arb.pi(); S=up(sq(pi/(4*be)/(pi*be).tanh())*(2*(s1/Pmn)**2*R/s0+(1+be**2)*s1*W)); Sf=S/SPHI; assert S<arb('1e-3'); o=1/(1-S); e2=(2*Sf).exp(); d4=arb('0.004').exp()-1; c3=A(C['s2z'][1])**2/A(C['z'][0]); c4=A(C['s2z'][1])**2; V2=6*q('v2')+d4*(18*c3+24*c4); T2=q('T2')+d4*(18*c3+32*c4)      # bounds of s^2|18z^3e^{-3x}-24z^4e^{-4x}| and s^2|18z^3e^{-3x}-32z^4e^{-4x}| for |x|<=1e-3
    G4=up(S*(Rp+2*N2+2*si*J)); a42=up(A(2)/3*EB**2+B**2); a4=sq(a42); A2=s1*T0**2/A(C['s2z'][0])**2; cv=arb('1.33'); p,H=q('p'),q('H'); bb=q('b')**2; Af=SPHI
    row1=dict(hess=A(.5)*S*o*N2,curv=4*o*S*K*W,grad=A(2.25)*o**2*G4,gauge=A(1.5)*(Sf*p*J+2*Sf*H*W+2*S*p*J/Af),dfdf=A(1.5)*G4/Af**2,V=(q3/2*Sf*V2+S*(q('dv')+Sf*V2))*W/Af,AA=12*Sf*e2*bb*W/Af+24*Sf*e2*T0*q('ci')*B+6*e2*A2*a42,resid=A(6.5)*S*eta2)
    ro=dict(hessphi=A(.5)*o*S*H*W,hessf=A(.5)*o*S*N2/Af,df=A(1.5)*Sf*p*J/Af,V=A(.25)*Sf*T2*W/Af,AA=2*(2*Sf*e2*bb*W/Af+2*Sf*e2*(2*T0*q('ci')*B+bb*W)+e2*o*(A2*a42+2*S*T0*q('ci')*B+S*bb*W)))
    row3=dict(D2=A(1.6)*S*2*q('gam')/T0*W,Dda=A(1.87)*S*q2*Da,f2A=4*Sf*e2*q('gam')/T0*W/Af,fa=4*Sf*e2*q2_(C)*B,resid=A(1.87)*S*eta1)
    row4=dict(hDa=S*o*Da,hhG=S*o*q('G')/T0*W,dha=cv*sq(s1*G4)*a4,hdhA=A(2.9)*S*q('del')/T0*J,dfa=2*o*sq(s1*G4)*a4/Af,hpa=2*o*S*p*B,hdfA=2*o*S*q('del')/T0*J/Af)
    s=lambda d: sum(d.values()); Q2=sq(s(row1)**2+Af**2*s(ro)**2); Q1=sq(s(row3)**2+s(row4)**2); info=dict(W=W,B=B,EW=EW,EB=EB,J=J,DB=DB,R=R,N2=N2,S=S,G4=G4,a4=a4,V2=V2,T2=T2,A2=A2,Jb=Da)
    if verbose:
        print('  ',{k:'%.2e'%float(v.upper()) for k,v in info.items()})
        for nm,d in (('row 1',row1),('row 2 (x sphi)',{k:v*Af for k,v in ro.items()}),('row 3',row3),('row 4',row4)): print('   %-15s'%nm,{k:'%.1e'%float(v.upper()) for k,v in d.items()})
    return up(Q2),up(Q1),{k:float(v.upper()) for k,v in info.items()}
def q2_(C): return A(C['s2z'][1])
import math
if __name__=='__main__':
    G,C,R,pw=[json.load(open(f)) for f in sys.argv[1:5]]; assert pw['verified'] and (pw['sphi'],pw['t0'])==(SPHI,T0) and pw['mphi']<=1; t,r,eta,lam2=[A(pw[k]) for k in ('t','r','eta','lam2')]; fac=A(sys.argv[5]); eta2,eta1,supr,v,e=resid(R,C); print('weighted residual: eta2 <= %.3e, eta1 <= %.3e ; |s^2 E_i|:'%(float(eta2),float(eta1)),['%.2e'%x for x in v],'part of the auxiliary polynomials',['%.1e'%x for x in e],'; sup s^2|Ric-S| <= %.1e'%float(supr))
    C['K']+=2*float(supr); C['ricmin']-=float(supr); solve,inf=linear(G,t,r,eta,lam2+r*supr); print('linear part:',inf); ok=False
    F=[up(fac*eta2),up(fac*eta1)]; u=solve(F); Q2,Q1,info=nonlinear(C,F,eta2,eta1,u); need=(eta2+Q2,eta1+Q1); ok=bool(need[0]<=F[0]) and bool(need[1]<=F[1]); print('need %.4e <= %.4e and %.4e <= %.4e :'%(float(need[0].upper()),float(F[0].lower()),float(need[1].upper()),float(F[1].lower())),ok)
    json.dump(dict(eta2=float(eta2),eta1=float(eta1),residual=v,supRic=float(supr),need2=float(need[0].upper()),need1=float(need[1].upper()),P2=float(F[0]),P1=float(F[1]),ok=ok,**inf,**info),open(sys.argv[6],'w'),indent=1)
