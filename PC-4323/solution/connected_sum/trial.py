"""Trial functions, test functions and the matrices of the finite part at the Gauss nodes (double precision, with the matrix of absolute sums for the a-priori rounding error bound).
All one-variable tables and all coefficient fields are computed in ball arithmetic at the exact nodes and rounded once to double."""
import fields as FF, numpy as np, json
from fields import *
U=2.**-53
def dbl(v,what=''):      # nearest double; relative error <= 2^-52 guaranteed
    if isinstance(v,(int,fmpq)): v=arb(v)
    m=float(v.mid()); assert v.is_finite() and (v.rad()==0 or v.rad()<=abs(v.mid())*arb(2)**(-54)),'precision '+what+' '+str(v); return m
def scale(j): return float(1/(1+2*j)**1.5)       # exact dyadic numbers
def fam1(kind,n,t,Lg):   # n functions of the family at the point t (arb): values, first, second derivatives ; scaled
    f=comb(kind,n,Lg.at(t,2)); return [[f[d][j]*arb(scale(j)) for j in range(n)] for d in (0,1,2)]
class Spec:
    """index sets.  T: N_i T_j ; P: N_i N_j ; D: N_i D_j with (deg/a)^2+deg^2<Rt^2 ; QT: rho eta Y P_2i P_2j ; QP,QL: rho eta (P_2iP_2j - value at O), (i,j)!=(0,0)"""
    def __init__(s,a,Rt,mq,R):
        dx=lambda i:0 if i==0 else 2*i+2; dy={'N':lambda j:0 if j==0 else 2*j+2,'T':lambda j:2*j+3,'D':lambda j:2*j+2}; ix=lambda r,k:[(i,j) for i in range(60) for j in range(60) if (dx(i)/a)**2+dy[k](j)**2<r*r]
        s.I=dict(T=ix(Rt[0],'T'),P=ix(Rt[1],'N'),D=ix(Rt[2],'D')); q=[(i,j) for i in range(mq) for j in range(mq) if i+j<mq]; s.I.update(QT=q,QP=q[1:],QL=q[1:]); s.names=['T','P','D','QT','QP','QL']; s.mq=mq; s.Rt=Rt; s.R=R
        k=0; s.sl={}
        for n in s.names: s.sl[n]=slice(k,k+len(s.I[n])); k+=len(s.I[n])
        s.dim=k; s.ni=max(i for n in 'TPD' for i,j in s.I[n])+1; s.nj=max(j for n in 'TPD' for i,j in s.I[n])+1
        # test functions: P_i(x/a) P_j^(1,1)(Y), i even, j odd (component 1) or even (components 2,3), i(i+1)/a^2+j(j+3)<R^2 ; checked in exact arithmetic
        s.test=[]
        for c,r in enumerate(R): s.test+=[(c,i,j) for i in range(0,80,2) for j in range(1-min(c,1),80,2) if i*(i+1)/a**2+j*(j+3)<r*r]
        s.nt=len(s.test); s.tail=[min(fmpq(i*(i+1))/A2+j*(j+3) for i in range(0,90,2) for j in range(1-min(c,1),90,2) if (c,i,j) not in set(s.test)) for c in range(3)] if (A2:=fmpq(*FF.load('ubar.json')['a0_frac'])**2) else None
    def deg(s): return max(2*s.ni+2,2*s.nj+3,2*s.mq+2,max(max(i,j)+1 for c,i,j in s.test))
G=None
def _init(n1,n2,BET):
    global G; d=FF.load('ubar.json'); G=dict(S=FF.sol(d),n1=n1,n2=n2,BET=BET)
def node(n,k):    # k-th Gauss node and weight on [0,1]
    x,w=arb.legendre_p_root(n,k,weight=True); return (1+x)/2,w/2
CK=['TT','TP','PT','PP','LT','LP']
def _fields(arg):
    """coefficient fields at the nodes (tri; xi_i, s_j for all j)"""
    tri,i=arg; S=G['S']; xi,wx=node(G['n1'],i); pre=S.pre(tri,xi); out=[]
    for j in range(G['n2']):
        s,ws=node(G['n2'],j); R=S.derived(S(tri,xi,s,pre=pre,lap=False),lap=False); B,c=FF.coeffs(R); z=FF.zrho(S,R,B,c); v,vx,vY,l=FF.rhohat(R); Y=R['Y']; y=R['y']; om=(1-Y)*(1+Y); e=R['ee']; C=R['C']; lap=R['et']/R['rho']+l; a=S.a
        r=[(ws*wx*a*xi*om).sqrt()]+[B[k][0]/a for k in CK]+[B[k][1] for k in CK]+[c[k] for k in CK]+[C*e,e,-S.e0*z[0],-S.e0*z[1],-S.e0*z[2]]
        r+=[lap-2*vY/y,2*vx/a,2*vY-2*v/y,v/(a*a),v]                      # P1(v q): q, q_u, q_Y, q_uu, q_YY
        r+=[lap-2*Y/om*vY,2*vY-2*Y/om*v]+[lap,2*vY]                       # P2(v q): q, q_Y ;  Lap(v q): q, q_Y
        r+=[B[k][0]*vx+B[k][1]*vY+c[k]*v for k in CK]                      # B.grad v + c v
        chi=(-G['BET']*R['rho']**2).exp(); r+=[S.e0*z[0]+C*e*(1-chi),S.e0*z[1]+e*(1-chi),S.e0*z[2]+e*(1-chi)]     # target of h_r
        out.append([dbl(t,'fields') for t in r])
    return out
NAMES=['W']+['Bx'+k for k in CK]+['BY'+k for k in CK]+['c'+k for k in CK]+['Ce','e','z0','z1','z2','p1','p1x','p1Y','vaa','v','p2','p2Y','l0','l0Y']+['g'+k for k in CK]+['h0','h1','h2']
def _tab(arg):
    """tables of the one-variable functions at a list of points given as (n1,i) or products xi_i s_j"""
    ctx.prec=512        # the three-term recurrence in ball arithmetic loses about 1.3 bits per degree
    try: return _tab_(arg)
    finally: ctx.prec=128
def _tab_(arg):
    kind,i,sp=arg; ni,nj,mq,dg,js=sp; xi,_=node(G['n1'],i); Lg=FF.Leg(dg); pts=[xi] if kind=='xi' else [xi*node(G['n2'],j)[0] for j in range(G['n2'])]; o={k:[] for k in ('X','X0','T','N','D','T2','N2','dN','dD','px','dpx','ypY','jac','leg')}
    z=arb(0); L0=Lg.at(z,0); n0=max(ni,nj); N0=[v*arb(scale(j)) for j,v in enumerate(comb('N',n0,L0)[0])]; D0=[v*arb(scale(j)) for j,v in enumerate(comb('D',n0,L0)[0])]       # all differences f(t)-f(0) are formed in ball arithmetic and rounded once
    f=lambda M:[[dbl(v) for v in r] for r in M]
    for t in pts:
        L=Lg.at(t,2); sc=lambda F:[[F[d][j]*arb(scale(j)) for j in range(len(F[d]))] for d in (0,1,2)]; y=1-t; om=(1-t)*(1+t); X=sc(comb('N',ni,L)); T=sc(comb('T',nj,L)); N=sc(comb('N',nj,L)); D=sc(comb('D',nj,L))
        o['X'].append(f(X)); o['X0'].append(f([[X[0][k]-N0[k] for k in range(ni)]])[0]); o['T'].append(f(T)); o['N'].append(f(N)); o['D'].append(f(D)); o['T2'].append([dbl(T[2][k]-2*T[1][k]/y) for k in range(nj)]); o['N2'].append([dbl(N[2][k]-2*t/om*N[1][k]) for k in range(nj)]); o['dN'].append([dbl(N[0][k]-N0[k]) for k in range(nj)]); o['dD'].append([dbl(D[0][k]-D0[k]) for k in range(nj)])
        p=[[L[d][2*k] for k in range(mq)] for d in (0,1,2)]; o['px'].append(f(p)); o['dpx'].append([dbl(p[0][k]-L0[0][2*k]) for k in range(mq)]); o['ypY'].append(f([[t*v for v in p[0]],[u+t*v for u,v in zip(p[0],p[1])],[2*u+t*v for u,v in zip(p[1],p[2])]]))
        o['jac'].append([dbl(fmpq(2,j+2)*L[1][j+1]) for j in range(js+1)]); o['leg'].append([dbl(v) for v in L[0][:js+1]])
    return {k:np.array(v) for k,v in o.items() if v}
def build(sp,n1,n2,BET,procs=12,w=(1.,1.,.5)):
    """returns dict with A (rows w_i W (L t)_i), Abar, X (rows w1 W P1T, w2 W P2 phi, w3 W Lap Lam, mean), Xbar, G (test functions), h (target), W"""
    js=max(max(i,j) for c,i,j in sp.test); par=(sp.ni,sp.nj,sp.mq,sp.deg(),js)
    with Pool(procs,initializer=_init,initargs=(n1,n2,BET)) as pool:
        F=[np.array(pool.map(_fields,[(tri,i) for i in range(n1)])).reshape(n1*n2,-1) for tri in (1,2)]; tx=pool.map(_tab,[('xi',i,par) for i in range(n1)]); ty=pool.map(_tab,[('pr',i,par) for i in range(n1)])
    TX={k:np.repeat(np.concatenate([t[k] for t in tx]),n2,axis=0) for k in tx[0]}; TP={k:np.concatenate([t[k] for t in ty]) for k in ty[0]}
    ctx.prec=512; L0=FF.Leg(sp.deg()); z=arb(0); o=arb(1); n0=max(sp.ni,sp.nj); sc=lambda v:[dbl(t*arb(scale(j))) for j,t in enumerate(v)]; N0=np.array(sc(comb('N',n0,L0.at(z,0))[0])); D0=np.array(sc(comb('D',n0,L0.at(z,0))[0])); T1=np.array(sc(comb('T',n0,L0.at(o,0))[0])); p0=np.array([dbl(L0.at(z,0)[0][2*k]) for k in range(sp.mq)]); ctx.prec=128
    e0=None; N=n1*n2; Nt=2*N; A=np.zeros((3*Nt,sp.dim)); Ab=np.zeros_like(A); X=np.zeros((3*Nt+1,sp.dim)); Xb=np.zeros_like(X); G_=np.zeros((3*Nt,sp.nt)); h=np.zeros(3*Nt); Wv=np.zeros(Nt); ia2=dbl(1/arb(fmpq(*FF.load('ubar.json')['a0_frac']))**2)
    for tri in (1,2):
        f=dict(zip(NAMES,F[tri-1].T)); x,Y=(TX,TP) if tri==1 else (TP,TX); W=f['W']; off=(tri-1)*N; Wv[off:off+N]=W
        def add(M,Mb,row,name,cf,XA,YA,wr):     # M[row,cols] += w_row W cf XA[:,I] YA[:,J]
            I=[i for i,j in sp.I[name]]; J=[j for i,j in sp.I[name]]; c=(wr*W*cf)[:,None]*(XA[:,I]*YA[:,J]); r=slice(row*Nt+off,row*Nt+off+N); M[r,sp.sl[name]]+=c; Mb[r,sp.sl[name]]+=abs(c)
        one=np.ones(N); eq='TPL'; con=lambda v:np.broadcast_to(v,(N,len(v))); X0c=con(N0[:sp.ni]); 
        Xt,Xd,Xdd=[x['X'][:,k,:] for k in (0,1,2)]; T,Td=Y['T'][:,0,:],Y['T'][:,1,:]; Nn,Nd=Y['N'][:,0,:],Y['N'][:,1,:]; Dn,Ddd=Y['D'][:,0,:],Y['D'][:,2,:]
        for r in range(3):
            q=eq[r]; wr=w[r]; ec=f['Ce'] if r==0 else f['e']; zr=f['z%d'%r]
            for nm,FY,FYd,cl in (('T',T,Td,'T'),('P',Nn,Nd,'P')):
                add(A,Ab,r,nm,f['Bx'+q+cl],Xd,FY,wr); add(A,Ab,r,nm,f['BY'+q+cl],Xt,FYd,wr); add(A,Ab,r,nm,f['c'+q+cl],Xt,FY,wr)
            add(A,Ab,r,'T',2*ec,x['X0'],con(T1[:sp.nj]),wr); add(A,Ab,r,'T',2*zr,X0c,con(T1[:sp.nj]),wr)
            add(A,Ab,r,'P',-3*ec,x['X0'],Nn,wr); add(A,Ab,r,'P',-3*ec,X0c,Y['dN'],wr); add(A,Ab,r,'P',-3*zr,X0c,con(N0[:sp.nj]),wr)
            add(A,Ab,r,'D',ec,x['X0'],Dn,wr); add(A,Ab,r,'D',ec,X0c,Y['dD'],wr); add(A,Ab,r,'D',zr,X0c,con(D0[:sp.nj]),wr)
            # rho eta q
            px,pxx,pxxx=[x['px'][:,k,:] for k in (0,1,2)]; yp,ypd,ypdd=[Y['ypY'][:,k,:] for k in (0,1,2)]; pY,pYd,pYdd=[Y['px'][:,k,:] for k in (0,1,2)]; Q0=con(p0)
            bx,bY=f['Bx'+q+'T'],f['BY'+q+'T']; add(A,Ab,r,'QT',f['g'+q+'T'],px,yp,wr); add(A,Ab,r,'QT',bx*f['v'],pxx,yp,wr); add(A,Ab,r,'QT',bY*f['v'],px,ypd,wr)
            bx,bY=f['Bx'+q+'P'],f['BY'+q+'P']
            for cf,nm in ((f['g'+q+'P'],'QP'),(-3*ec*f['v'],'QP'),(ec*f['v'],'QL')): add(A,Ab,r,nm,cf,x['dpx'],pY,wr); add(A,Ab,r,nm,cf,Q0,Y['dpx'],wr)
            add(A,Ab,r,'QP',bx*f['v'],pxx,pY,wr); add(A,Ab,r,'QP',bY*f['v'],px,pYd,wr)
        for M,Mb in ((A,Ab),(X,Xb)):   # principal parts
            add(M,Mb,0,'T',ia2*one,Xdd,T,w[0]); add(M,Mb,0,'T',one,Xt,Y['T2'],w[0]); add(M,Mb,1,'P',ia2*one,Xdd,Nn,w[1]); add(M,Mb,1,'P',one,Xt,Y['N2'],w[1]); add(M,Mb,2,'D',ia2*one,Xdd,Dn,w[2]); add(M,Mb,2,'D',one,Xt,Ddd,w[2]); add(M,Mb,2,'T',2*ia2*one,Xdd,con(T1[:sp.nj]),w[2])
            add(M,Mb,0,'QT',f['p1'],px,yp,w[0]); add(M,Mb,0,'QT',f['p1x'],pxx,yp,w[0]); add(M,Mb,0,'QT',f['p1Y'],px,ypd,w[0]); add(M,Mb,0,'QT',f['vaa'],pxxx,yp,w[0]); add(M,Mb,0,'QT',f['v'],px,ypdd,w[0])
            for nm,r,c0,cY in (('QP',1,f['p2'],f['p2Y']),('QL',2,f['l0'],f['l0Y'])):
                add(M,Mb,r,nm,c0,x['dpx'],pY,w[r]); add(M,Mb,r,nm,c0,Q0,Y['dpx'],w[r]); add(M,Mb,r,nm,f['p1x'],pxx,pY,w[r]); add(M,Mb,r,nm,cY,px,pYd,w[r]); add(M,Mb,r,nm,f['vaa'],pxxx,pY,w[r]); add(M,Mb,r,nm,f['v'],px,pYdd,w[r])
        # mean of phi_r : last row of X
        mu=dbl((arb(fmpq(*FF.load('ubar.json')['a0_frac']))*fmpq(2,3)).sqrt()); I=[i for i,j in sp.I['P']]; J=[j for i,j in sp.I['P']]; v=(W*W)@(Xt[:,I]*Nn[:,J])/mu*w[1]; X[-1,sp.sl['P']]+=v; Xb[-1,sp.sl['P']]+=(W*W)@abs(Xt[:,I]*Nn[:,J])/mu*w[1]
        I=[i for i,j in sp.I['QP']]; J=[j for i,j in sp.I['QP']]; dY=Y['dpx']; q=x['dpx'][:,I]*pY[:,J]+p0[I]*dY[:,J]; X[-1,sp.sl['QP']]+=(W*W*f['v'])@q/mu*w[1]; Xb[-1,sp.sl['QP']]+=(W*W*f['v'])@(abs(x['dpx'][:,I]*pY[:,J])+abs(p0[I]*dY[:,J]))/mu*w[1]
        a0=arb(fmpq(*FF.load('ubar.json')['a0_frac'])); nrm=np.array([dbl((arb(fmpq((2*i+1)*(2*j+3)*(j+2),4*(j+1)))/a0).sqrt()) for c,i,j in sp.test]); ii=[i for c,i,j in sp.test]; jj=[j for c,i,j in sp.test]; g=W[:,None]*(x['leg'][:,ii]*Y['jac'][:,jj])*nrm
        for c in range(3):
            sel=[k for k,t in enumerate(sp.test) if t[0]==c]; G_[c*Nt+off:c*Nt+off+N,sel]=g[:,sel]; h[c*Nt+off:c*Nt+off+N]=w[c]*W*f['h%d'%c]
    return dict(A=A,Ab=Ab,X=X,Xb=Xb,G=G_,h=h,W=Wv)
def dO(sp):      # delta_O of the trial functions (double)
    ctx.prec=512; L0=FF.Leg(sp.deg()); z=arb(0); o=arb(1); n0=max(sp.ni,sp.nj); sc=lambda v:[dbl(t*arb(scale(j))) for j,t in enumerate(v)]; N0=sc(comb('N',n0,L0.at(z,0))[0]); D0=sc(comb('D',n0,L0.at(z,0))[0]); T1=sc(comb('T',n0,L0.at(o,0))[0]); v=np.zeros(sp.dim); v[sp.sl['T']]=[2*N0[i]*T1[j] for i,j in sp.I['T']]; v[sp.sl['P']]=[-3*N0[i]*N0[j] for i,j in sp.I['P']]; v[sp.sl['D']]=[N0[i]*D0[j] for i,j in sp.I['D']]; ctx.prec=128; return v
