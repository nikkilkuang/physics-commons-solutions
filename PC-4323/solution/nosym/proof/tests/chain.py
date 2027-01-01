"""Independent evaluation of the formulas of Sections 15.5-15.8 (plain double precision, written from the text, does not use final.py/closeness.py).
Input: the numbers as they are printed in Section 15.9 (rounded in the safe direction). Every result is rounded in the safe direction (3 or 4 digits) BEFORE it is used in the next step,
so that the whole chain can be checked from the printed numbers.   usage: chain.py printed.json   (prints the chain, exit status 0 if all inequalities hold)"""
import sys,json,math
def up(x,n=3):
    if x==0: return 0.
    e=math.floor(math.log10(abs(x))); q=10.**(e-n+1); return float('%.*e'%(n-1,math.ceil(x/q-1e-9)*q))
def dn(x,n=3):
    e=math.floor(math.log10(abs(x))); q=10.**(e-n+1); return float('%.*e'%(n-1,math.floor(x/q+1e-9)*q))
sq=math.sqrt
def smallest(sig,d,La):
    """1/x0 (4 digits, rounded down) for the smallest x0 with max_alpha [alpha(sig x0+d)+(1-alpha^2)/La] <= x0^2"""
    def rhs(x): c=sig*x+d; a=min(1.,La*c/2); return a*c+(1-a*a)/La
    x=1/sq(La)
    for _ in range(400): x=sq(rhs(x))
    i=dn(1/x*(1-1e-10),4); assert rhs(1/i)<=i**-2; return i
def chain(p):
    o={}; E=p['eps']; t,r,m,eta,l2,nu=4.5,1.13,.6,.02,494.,20.
    # residual
    v=p['residual']; o['eta2']=up(sq(v[0]**2+16*v[1]**2)/p['hmin'],4); o['eta1']=up(p['sz3']/(8*p['hmin'])*sq(v[2]**2+v[3]**2),4); P2,P1=2*o['eta2'],2*o['eta1']; o['P2'],o['P1']=P2,P1
    # Lemma 15.4 and (15.18); columns j of eps: Ew, w, Eb, b ; rows i: Ew, w, b
    k=[p['kEw'],p['kw'],p['kb']]; dd=sum(k[i]*(E[i][0]+E[i][2]) for i in range(3)); d0=sum(k[i]*(E[i][1]+E[i][3]) for i in range(3)); La=35*37+nu
    o['x0inv']=smallest(p['sigma']+d0,dd,La); x0=1/o['x0inv']; la1=l2+r*p['supRic']; o['lx2']=up((la1+nu)*x0**2,4); assert o['lx2']<1
    # two levels; K[c][j], c=2,1 ; d[c'][c]
    K=p['K']; mu=sq(36*38); D=[[p['Delta']+sum((mu*E[0][j]+E[1][j])*K[c][j] for j in range(4)) for c in range(2)],[p['Delta']+sum(E[2][j]*K[c][j] for j in range(4)) for c in range(2)]]
    D=[[up(x) for x in row] for row in D]; det=(1-D[0][0])*(1-D[1][1])-D[0][1]*D[1][0]; N=[[(1-D[1][1])/det,D[0][1]/det],[D[1][0]/det,(1-D[0][0])/det]]; o['D']=D; o['Nm']=N
    psi=[P2,P1]; Np=[sum(N[a][c]*psi[c] for c in range(2)) for a in range(2)]; u0=[sum(K[a][j]*Np[a] for a in range(2)) for j in range(4)]
    G2=P2+sum(p['d'][0][a]*Np[a] for a in range(2))+sum(E[1][j]*u0[j] for j in range(4)); G1=P1+sum(p['d'][1][a]*Np[a] for a in range(2))+sum(E[2][j]*u0[j] for j in range(4)); G0=sum(E[0][j]*u0[j] for j in range(4))
    al=1-(la1+nu)*x0**2; be=t*(G2*x0+G0); ga=r*(1+1/eta)*G1**2; X=(be+sq(be**2+4*al*ga))/(2*al)
    W=o['W']=up(u0[1]+x0*X); B=o['B']=up(u0[3]+x0*X); W1=o['EW']=up(u0[0]+X); B1=o['EB']=up(u0[2]+X)
    # Section 15.6
    J=o['J']=up(p['Pmax']*W1+(sq(6)*p['N']+p['kap'])*W); Jb=o['Jb']=up(p['Pmax']*B1+(sq(2)*p['N']+p['kap'])*B+p['cd']*B); R=o['R']=up(P2+p['Z']*W+p['C21']*B)
    be=p['beta']; C=sq(math.pi/math.tanh(math.pi*be)/(4*be)); S=o['S']=up(C*(2*p['hmax']**2*R/(p['Pmin']**2*p['hmin'])+(1+be**2)*p['hmax']*W)); assert S<=1e-3
    s,KK=p['si'],p['K_']; a=(2*R)**2+4*s*J*R+(p['rho_']+3*KK)*J**2+6*KK**2*W**2+2*sq(6)*s*KK*J*W; N2=o['N2']=up(s*J+sq(s*s*J*J+a)); G4=o['G4']=up(S*(2*R+2*N2+2*s*J)); a4=o['a4']=up(sq(2/3*B1**2+B**2))
    Sf=S/4; oo=1/(1-S); ep=math.exp(2*Sf); b=p['b2']**2; c=p; V2,T2,A2=p['V2'],p['T2'],p['A2']; e2,e1=o['eta2'],o['eta1']; g=sq(p['hmax']*G4)
    q1=.5*S*oo*N2+4*oo*S*KK*W+9/4*oo**2*G4+1.5*(Sf*c['p']*J+2*Sf*c['H']*W+.5*S*c['p']*J)+3/32*G4+.25*(sq(3)/2*Sf*V2+S*(c['dv']+Sf*V2))*W+6*(.5*Sf*ep*b*W+32*Sf*ep*c['al']*B+ep*A2*a4**2)+6.5*S*e2
    q2=.5*oo*S*c['H']*W+oo*S*N2/8+3/8*Sf*c['p']*J+Sf*T2*W/16+2*(.5*Sf*ep*b*W+2*Sf*ep*(16*c['al']*B+b*W)+oo*ep*(A2*a4**2+16*S*c['al']*B+S*b*W))
    q3=.4*S*c['gam']*W+1.87*sq(2)*S*Jb+Sf*ep*c['gam']*W/8+4*Sf*ep*c['zeta']*B+1.87*S*e1
    q4=oo*S*Jb+oo*S*c['g']*W/8+1.33*g*a4+2.9/8*S*c['del']*J+.5*oo*g*a4+2*oo*S*c['p']*B+oo*S*c['del']*J/16
    q1,q2,q3,q4=[up(x) for x in (q1,q2,q3,q4)]; o.update(q1=q1,q2=q2,q3=q3,q4=q4); o['need2']=up(e2+sq(q1**2+16*q2**2),4); o['need1']=up(e1+sq(q3**2+q4**2),4); o['ok_fix']=o['need2']<=P2 and o['need1']<=P1
    # Lemma 15.9
    for n in ('minus','plus'):
        q=p[n]; i=smallest(q['sigma'],(.01+p['ce'])*q['k'],23*25+20.); o['xBinv_'+n]=i; o['br_'+n]=up(4.5*.01+(75+20)/i**2); o['ok_'+n]=o['br_'+n]<1
    # Lemma 15.10
    rho=(1+S)**1.5; cg=(1+S)**2.5/(1-S)-1; cD=sq(p['Pmax']**2+(sq(2)*p['N']+p['kap'])**2); cC=1.5*oo*g; cf=g/4; ca=sq(p['hmax']*A2)*a4
    k1=.5*(cg*(cD+cC)**2+2*cD*cC+cC**2)+.75*((rho-1)*c['p']**2+rho*(2*c['p']*cf+cf**2))+.5*(Sf*(c['dv']+.5*Sf*V2)*(1+S)*rho+((1+S)*rho-1)*c['v1'])+3*((rho*ep-1)*b+rho*ep*(2*p['b2']*ca+ca**2))
    k2=.5*(1+S)*rho*p['hmax']*p['smax']/p['smin']*(1.33*N2+3*sq(3)*oo**3*G4+.75*c['p']*J+.75*sq(3)*c['H']*W+1.5*oo*(1.33*G4+3*Sf*c['p']*J)); o['kappa1'],o['kappa2']=up(k1),up(k2); o['ksum']=up(o['kappa1']+o['kappa2']); o['ok_k']=o['ksum']<=.01
    # volume of (S^3,gamma)/(2 pi^2): factor exp(3S/4)(1+S)^{3/2} at most
    f=math.exp(.75*S)*((1+S)/(1-S))**1.5; o['vol']=[dn(p['vol'][0]/f,4),up(p['vol'][1]*f,4)]; o['ok_v']=o['vol'][0]>8.1
    o['ok']=all(v for a,v in o.items() if a.startswith('ok')); return o
def best_beta(p):
    """beta (2 digits) that minimises the bound of Lemma 15.5; any positive value is allowed"""
    return min((chain(dict(p,beta=b/20))['S'],b/20) for b in range(4,600))[1]
if __name__=='__main__':
    p=json.load(open(sys.argv[1])); o=chain(p)
    for k,v in o.items(): print(' ',k,'=',v)
    print('ALL INEQUALITIES HOLD FOR THE PRINTED NUMBERS' if o['ok'] else 'FAILED'); sys.exit(0 if o['ok'] else 1)
