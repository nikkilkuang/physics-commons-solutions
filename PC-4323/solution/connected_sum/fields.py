"""Ball arithmetic (python-flint) evaluation of the approximate solution of Section 11 and of all functions derived from it.
Points of D=(0,a)x(0,1) are given in one of the two triangles at the corner O=(0,0):  I: x=a xi, Y=xi s ;  II: x=a xi s, Y=xi ;  0<=xi,s<=1.
rho=sqrt(x^2+Y^2)=xi r(s), r=sqrt(a^2+s^2) (I), sqrt(1+a^2 s^2) (II).  xi, s, a may be points or balls, xi or s may be complex (acb)."""
from flint import arb,acb,fmpq,fmpz,ctx
import json,os,hashlib,math
from multiprocessing import get_context
from concurrent.futures import ProcessPoolExecutor
if not __debug__: raise SystemExit('FAILED: the assertions are part of the verification; do not use python -O')
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
def sha(fn): return hashlib.sha256(open(fn,'rb').read()).hexdigest()[:24]
START={f:sha(f) for f in ('ubar.json','fields.py','sup.py','cover.py','sup2.py','residual.py','trial.py','finite.py','tailbound.py')}      # hashes of the data and of all programs that compute results, taken when a program starts
USED={}                                                                                                                                  # files with earlier results (and finite.npz) that the running program has read, with their hashes
class Pool:      # like multiprocessing.Pool (context manager, map), but an exception or the death of a worker process ends the program with an error
    def __init__(s,procs,initializer=None,initargs=()): s.ex=ProcessPoolExecutor(procs,mp_context=get_context('fork'),initializer=initializer,initargs=initargs)
    def __enter__(s): return s
    def __exit__(s,*a): s.ex.shutdown(wait=True,cancel_futures=True)
    def map(s,f,it,chunksize=1): return list(s.ex.map(f,it,chunksize=chunksize))
def need(ok,msg='verification failed'):      # decisive tests
    if not ok: raise SystemExit('FAILED: '+msg)
def fmax(vals):      # maximum of doubles; stops at nan and inf (Python's max ignores nan)
    v=list(vals); need(len(v)>0 and all(math.isfinite(t) for t in v),'non-finite value'); return max(v)
def fup(v): return math.nextafter(float(arb(v).upper()),math.inf)       # double >= v
def fdn(v): return math.nextafter(float(arb(v).lower()),-math.inf)      # double <= v
def allfinite(o): return all(allfinite(t) for t in (o.values() if isinstance(o,dict) else o)) if isinstance(o,(dict,list,tuple)) else (math.isfinite(o) if isinstance(o,float) else True)
def store(fn,prog,**o):      # results are stored with the hashes of the data, of all programs and of the earlier results that were used
    need(allfinite(o),'non-finite value in '+fn); need(all(sha(f)==h for f,h in list(START.items())+list(USED.items())),'a program or a data file was changed during the run'); json.dump(dict(prog=prog,programs_and_data=START,used=USED,**o),open(fn,'w'),indent=1)
def raw(fn):      # content of a file; its hash is remembered
    b=open(fn,'rb').read(); h=hashlib.sha256(b).hexdigest()[:24]; need(USED.setdefault(fn,h)==h,fn+' was changed during the run'); return b
def fetch(fn):
    o=json.loads(raw(fn)); need(allfinite(o),'non-finite value in '+fn); need(o['programs_and_data']==START and all(sha(f)==h for f,h in o['used'].items()),fn+' was not computed with the present programs, data and earlier results'); return o
WEIGHTS,R0_,BET_=[1,1,.5],[7,10],8          # weights of the norms, cut-off radius, exponent of chi=exp(-BET rho^2)
ctx.prec=128
def mid(t): return acb(arb(t.real.mid()),arb(t.imag.mid())) if isinstance(t,acb) else arb(t.mid())
def rad(t): return (abs(t-mid(t))).upper() if isinstance(t,acb) else arb(t.rad())
def ab(t): return arb(abs(t).upper())            # upper bound of |t| as an exact number
half=arb(1)/2
def pack(v): m,e=v.mid().man_exp(); return int(m),int(e),float(v.rad().upper())*(1+1e-14)      # exact transfer between processes
def unpack(p): return arb(p[0])*arb(2)**p[1]+arb(0,1)*arb(p[2])
class Leg:
    """P_n and derivatives; enclosure on a ball by a Taylor expansion at the centre; |P_n^(d)| <= P_n^(d)(zs) on the ellipse |t-1|+|t+1|<=2 zs"""
    def __init__(s,N,zs=1):
        s.N=N; s.zs=arb(zs); s.tab={}
    def at(s,t,d):
        N=s.N; T=[[t*0+1,t]+[None]*(N-1)]; 
        for k in range(1,N): T[0][k+1]=((2*k+1)*t*T[0][k]-k*T[0][k-1])/(k+1)
        for q in range(1,d+1):
            P=[t*0,t*0+(1 if q==1 else 0)]+[None]*(N-1)
            for k in range(1,N): P[k+1]=P[k-1]+(2*k+1)*T[q-1][k]
            T.append(P)
        return T
    def bound(s,n):          # P_k^(d)(1+n/400), upper bounds
        if n not in s.tab: s.tab[n]=[[arb(v.upper()) for v in r] for r in s.at(1+arb(n)/400,4)]
        return s.tab[n]
    def __call__(s,t):
        c=mid(t); r=rad(t)
        if r==0 or r<arb(2)**(-100):
            return s.at(t,2)
        z=abs(t).upper() if isinstance(t,arb) else (abs(t-1)+abs(t+1)).upper()/2           # the ball lies in the ellipse |t-1|+|t+1|<=2z
        assert z<=s.zs , 'outside of the ellipse'
        n=max(0,int(float((z-1).upper())*400)+1) if z>1 else 0; B=s.bound(n)
        T=s.at(c,3); h=t-c; r2=r*r/2; one=arb(0,1); z=(acb(one,one) if isinstance(t,acb) else one); out=[]
        for d in (0,1,2): out.append([T[d][k]+T[d+1][k]*h+z*(B[d+2][k]*r2).upper() for k in range(s.N+1)])
        return out
def overy(kind,m,t,P):   # N_j'/(1-t), T_j'/(1-t) : N_j'=-(4j+3)/(2j(2j+1)) (1-t^2)P''_{2j+1},  T_j'=-(4j+5)/((2j+1)(2j+2)) (1-t^2)P''_{2j+2}
    o=1+t; D=P[2]
    return [t*0]+[-D[2*j+1]*o*fmpq(4*j+3,2*j*(2*j+1)) for j in range(1,m)] if kind=='N' else [-D[2*j+2]*o*fmpq(4*j+5,(2*j+1)*(2*j+2)) for j in range(m)]
def comb(kind,m,P):   # families N_j, T_j, D_j (j<m) from a table [P,P',P'']
    out=[]
    for A in P:
        if kind=='N': out.append([A[0]]+[A[2*j+2]-A[2*j]*fmpq((2*j+2)*(2*j+3),(2*j)*(2*j+1)) for j in range(1,m)])
        elif kind=='T': out.append([A[2*j+3]-A[2*j+1]*fmpq((2*j+3)*(2*j+4),(2*j+1)*(2*j+2)) for j in range(m)])
        else: out.append([A[2*j+2]-A[2*j] for j in range(m)])
    return out
def dot(u,v):
    r=u[0]*v[0]
    for p,q in zip(u[1:],v[1:]): r+=p*q
    return r
class Sol:
    """coefficients: A,B,C (m x m), A',B',C' ({(i,j)}, i+j<mq) as arb; C'_00 and C_00 are replaced by the values required by the relations at O."""
    def __init__(s,a,m,mq,cA,cB,cC,zs=1):
        s.a,s.m,s.mq=a,m,mq; s.ij=[(i,j) for i in range(mq) for j in range(mq) if i+j<mq]; k=m*m; cut=lambda c:([c[i*m:(i+1)*m] for i in range(m)],dict(zip(s.ij,c[k:])))
        s.A,s.Aq=cut(cA); s.B,s.Bq=cut(cB); s.C,s.Cq=cut(cC); s.zs=zs; s.leg=Leg(2*m+2,zs); s.N01=1+1/(2*a*a)
        z=arb(0); o=arb(1); L0=Leg(2*m+2); s.t0=L0.at(z,0); s.t1=L0.at(o,0); f=lambda kd,t:comb(kd,m,t)[0]; X0=f('N',s.t0); s.T1,s.N1=f('T',s.t1),f('N',s.t1); N0,D0=X0,f('D',s.t0)
        val=lambda M,u,v:dot([dot(M[i],v) for i in range(m)],u); s.sb=s.Bq[(0,0)]; s.Cq[(0,0)]=s.sb; assert (-s.sb).real>0 if isinstance(s.sb,acb) else s.sb<0
        s.phiO=val(s.B,X0,N0); s.phiA=val(s.B,X0,s.N1); s.sigA=val(s.A,X0,s.T1); s.C[0][0]=arb(0); lam=(-s.sb/2).log()-s.N01.log()/2-1-2*s.phiA-2*s.sigA+3*s.phiO   # Lam0(O)
        s.C[0][0]=(lam-val(s.C,X0,D0))/D0[0]
        s.At,s.Bt,s.Ct=[[[M[i][j] for i in range(m)] for j in range(m)] for M in (s.A,s.B,s.C)]
        s.a1=[dot(s.A[i],s.T1) for i in range(m)]; s.b1=[dot(s.B[i],s.N1) for i in range(m)]        # traces at Y=1 : coefficients in N_i(x/a)
        s.e0=-s.sb                                                                                          # e0 = lim rho*ee
    def geom(s,tri,xi,sv):
        a=s.a
        if tri==1: r=(a*a+sv*sv).sqrt(); return a*xi,xi,xi*sv,xi*r,a/r,sv/r
        r=(1+a*a*sv*sv).sqrt(); return a*xi*sv,xi*sv,xi,xi*r,a*sv/r,1/r        # x, x/a, Y, rho, x/rho, Y/rho
    def tabX(s,t): P=s.leg(t); return comb('N',s.m,P),[t**(2*k) for k in range(s.mq+1)]
    def tabY(s,t): P=s.leg(t); return [comb(k,s.m,P)+[overy(k,s.m,t,P) if k!='D' else None] for k in 'TND'],[t**(2*k) for k in range(s.mq+1)]
    def pre(s,tri,xi):       # contraction in the variable that depends on xi only
        m=s.m; a=s.a
        if tri==1:
            X,px=s.tabX(xi); col=lambda Mt,d:[dot(Mt[j],X[d]) for j in range(m)]; return ('X',X,px,{k:[col(M,0),[v/a for v in col(M,1)],[v/(a*a) for v in col(M,2)]] for k,M in (('A',s.At),('B',s.Bt),('C',s.Ct))})
        Z,py=s.tabY(xi); row=lambda M,z:[dot(M[i],z) for i in range(m)]; return ('Y',Z,py,{k:[row(M,Z[q][d]) for d in ((0,3,2) if k!='C' else (0,1,2))] for q,(k,M) in enumerate((('A',s.A),('B',s.B),('C',s.C)))})
    def __call__(s,tri,xi,sv,pre=None,lap=True):
        """dictionary of values: [f, f_x, f_Y/y, Lap f] for sigma~ (A), phi (B), [f,f_x,f_Y,Lap f] for Lam0 (C), and the traces at Y=1"""
        a=s.a; x,xa,Y,rho,cx,cY=s.geom(tri,xi,sv); pre=pre or s.pre(tri,xi); out={}
        if tri==1:
            _,X,px,V=pre; Z,py=s.tabY(Y)
            for q,k in enumerate('ABC'): v=V[k]; z=Z[q]; out[k]=[dot(v[0],z[0]),dot(v[1],z[0]),dot(v[0],z[3] if k!='C' else z[1]),(dot(v[2],z[0])+dot(v[0],z[2])) if lap else None]
        else:
            _,Z,py,V=pre; X,px=s.tabX(xa)
            for k in 'ABC': v=V[k]; out[k]=[dot(X[0],v[0]),dot(X[1],v[0])/a,dot(X[0],v[1]),(dot(X[2],v[0])/(a*a)+dot(X[0],v[2])) if lap else None]
        # singular parts rho*eta*q(x,Y), eta=(1-x^2/a^2)^2(1-Y^2)^2 ; q=sum c_ij (x/a)^2i Y^2j [*Y for sigma]
        ax,ay=1-px[1],1-py[1]; et=ax*ax*ay*ay; ex=-4*xa/a*ax*ay*ay; eY=-4*Y*ay*ax*ax; Le=(-4*ax+8*px[1])/(a*a)*ay*ay+(-4*ay+8*py[1])*ax*ax
        voy=rho*ax*ax*ay*(1+Y); vYy=(1+Y)*ax*ax*(cY*ay-4*Y*rho)       # rho eta/y , (rho eta)_Y/y
        for k,c in (('A',s.Aq),('B',s.Bq),('C',s.Cq)):
            q=qx=qy=qxx=qyy=xa*0
            for (i,j),v in c.items():
                u=px[i]*v; q+=u*py[j]
                if i: w=v*py[j]; qx+=2*i*xa*px[i-1]*w; qxx+=2*i*(2*i-1)*px[i-1]*w
                if j: qy+=2*j*Y*py[j-1]*u; qyy+=2*j*(2*j-1)*py[j-1]*u
            qx/=a; qxx/=a*a
            if k=='A': qyy=2*qy+Y*qyy; qy=q+Y*qy; q=q*Y; qx=qx*Y; qxx=qxx*Y
            g=et*q; gx=ex*q+et*qx; gY=eY*q+et*qy; f=out[k]; f[0]+=rho*g; f[1]+=cx*g+rho*gx; f[2]+=cY*g+rho*gY if k=='C' else vYy*q+voy*qy
            if lap: f[3]+=g/rho+2*(cx*gx+cY*gY)+rho*(Le*q+2*(ex*qx+eY*qy)+et*(qxx+qyy))
        n=X[0]; out['tr']=[dot(s.a1,n),dot(s.a1,X[1])/a,dot(s.a1,X[2])/(a*a) if lap else None,dot(s.b1,n),dot(s.b1,X[1])/a,dot(s.b1,X[2])/(a*a) if lap else None]
        out['g']=(x,xa,Y,rho,cx,cY,et,ex,eY,Le,voy,vYy); return out
    def derived(s,o,lap=True):
        """regular form of all quantities; see (11.1), (11.9) and Section 11.7(a)"""
        a=s.a; x,xa,Y,rho,cx,cY,et,ex,eY,Le,voy,vYy=o['g']; S,P,D,tr=o['A'],o['B'],o['C'],o['tr']; y=1-Y; oY=1/(1+Y); C=Y*(3-Y*Y)/2; CY=3*(1-Y*Y)/2
        srx,sYy=S[1],S[2]-oY/2; srY=y*sYy; pYy=P[2]; pY=y*pYy; E=(Y/2+S[0]).exp()*oY; E2=E*E; q2=y*y*E2; den=1+q2; k=(1-q2)/den; w=E2/den; w4=4*w/den      # V^2=y^2 w4, (1-kappa)=2 y^2 w
        V2s=(w4*y*y*srx,w4*y*(y*srY-1)); g2=srx*srx+srY*srY; t2=w4*(y*y*srx*srx+(y*srY-1)**2); px=P[1]
        # Lam=-1/2 ln[N(x,Y)/N(x,1)]+2phi(x,1)+2sigma~(x,1)+1+Lam0,  N=rho^2 h, h=1-(x^2-Y^2)/(2a^2)
        h=1-(x*x-Y*Y)/(2*a*a); f1=(x*x+1)*(1-(x*x-1)/(2*a*a)); ee_rho=2*(f1/h).sqrt()*(2*tr[3]+2*tr[0]+1+D[0]-3*P[0]).exp(); ee=ee_rho/rho                    # ee=2exp(Lam-3phi)
        R=dict(x=x,Y=Y,y=y,rho=rho,cx=cx,cY=cY,C=C,CY=CY,k=k,w=w,w4=w4,E2=E2,V2s=V2s,t2=t2,gp=(px,pY),gs=(srx,srY),ee=ee,ee_rho=ee_rho,et=et,ex=ex,eY=eY,Le=Le,phi=P[0],voy=voy,vYy=vYy,chk=(den,h,f1,f1/h,1+Y,s.sb*(-1),s.N01))       # chk: must have positive real part (no zeros, principal branches)
        if lap:
            hx,hY=-x/(a*a),Y/(a*a); f1x=2*x*(1-(x*x-1)/(2*a*a))-(x*x+1)*x/(a*a); f1xx=2*(1-(x*x-1)/(2*a*a))-4*x*x/(a*a)-(x*x+1)/(a*a); LL=(hx*hx+hY*hY)/(2*h*h)+(f1xx/f1-(f1x/f1)**2)/2+2*tr[5]+2*tr[2]+D[3]
            G1=oY*oY+S[3]+px*srx+pY*srY+k*g2-2*w-pYy-2*k*sYy; G2=P[3]+px*px+pY*pY+k*(srx*px+srY*pY)-k*pYy+ee-t2; G3=LL+3*(px*px+pY*pY)/2-3*t2/2+ee; R.update(G=(G1+C*G2,G2,G3))
        return R
def coeffs(R):
    """coefficient fields of the linearisation: B[r,q]=(x,Y)-components, c[r,q]; rows T (G1+C G2), P (G2), L (G3); columns T, P"""
    C,CY,k,w,y,Y=R['C'],R['CY'],R['k'],R['w'],R['y'],R['Y']; px,pY=R['gp']; sx,sY=R['gs']; vx,vY=R['V2s']; t2=R['t2']
    ax,aY=k*px-2*vx,k*pY-2*vY; a0=vx*px+vY*pY+2*k*t2; kx,kY=k*sx,k*sY+2*y*w; o=y*((2+Y)/2+2*C*w)          # kappa grad sigma + e_Y/y ; (1-C kappa)/y
    B={'TT':(px+2*kx+C*ax,pY+2*kY+C*aY),'TP':(C*px+y*o*sx-C*C*ax,-2*CY+C*pY+o*(y*sY-1)-C*C*aY),'PT':(ax,aY),'PP':(2*px+kx-C*ax,2*pY+kY-1/(1+Y)-C*aY),'LT':(-3*vx,-3*vY),'LP':(3*px+3*C*vx,3*pY+3*C*vY)}
    dCs=CY*sY-3*(1+Y)/2
    c={'TT':-t2-C*a0,'TP':3*Y-CY*pY-2*k*dCs+C*t2-C*CY*aY+C*C*a0,'PT':-a0,'PP':-CY*aY+C*a0,'LT':-3*k*t2,'LP':3*CY*vY+3*C*k*t2}
    return B,c
def rhohat(R):          # rho*eta : value, x-, Y-derivative, Laplacian without the term eta/rho
    r,cx,cY=R['rho'],R['cx'],R['cY']; return r*R['et'],cx*R['et']+r*R['ex'],cY*R['et']+r*R['eY'],2*(cx*R['ex']+cY*R['eY'])+r*R['Le']
def zrho(S,R,B,c):      # the bounded function z of (11.12)
    v,vx,vY,l=rhohat(R); d=lambda b:b[0]*vx+b[1]*vY; e0=S.e0; e=R['ee_rho']; q=(R['et']-e/e0)/R['rho']; m=-2*e*R['et']; Y=R['Y']; C=R['C']
    return (d(B['TP'])+c['TP']*v+C*m-C*e/(e0*R['rho']), q+l+d(B['PP'])-2*Y/(1+Y)*R['vYy']+c['PP']*v+m, q+l+d(B['LP'])+c['LP']*v+m)
def load(fn):
    d=json.load(open(fn)); den=arb(2)**80; g=lambda k:[arb(fmpz(int(v)))/den for v in d[k]]; d['a0q'],d['deltaq']=fmpq(*[int(v) for v in d['a0_frac']]),fmpq(*[int(v) for v in d['delta_frac']]); d['c']={k:g(k) for k in ('A','B','C','A1','B1','C1')}; return d
def sol(d,t=None,a=None,zs=1):
    """approximate solution for a=a0+t*delta, coefficients c0+t*c1 ; t (exact, ball or complex ball) or a"""
    c=d['c']; dl=arb(d['deltaq'])
    if t is None: t=arb(0) if a is None else (a-arb(d['a0q']))/dl
    a=arb(d['a0q'])+t*dl; return Sol(a,d['m'],d['mq'],*[[u+t*v for u,v in zip(c[k],c[k+'1'])] for k in 'ABC'],zs=zs)
