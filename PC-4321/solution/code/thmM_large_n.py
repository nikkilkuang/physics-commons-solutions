#!/usr/bin/env python3
"""Part M, step 3: at g=g_c there is no odd regular mode of order n>=n0 (energy estimate on a complex contour, M.5; ball arithmetic).
usage: python3 thmM_large_n.py [n0] [M]        default 60 1600; M = number of subintervals of 0<=s<=1 before subdivision       (needs thmM_gc.json, thmM_data.json, thmM_matrices.py)
All constants are evaluated at n0; the text (M.5) shows that every term can only decrease for n>n0."""
if not __debug__: raise SystemExit('the assert statements of this program are part of the proof: do not run it with python -O')
import os
os.environ.setdefault('PREC','106')
for v_ in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(v_,'1')
import sys,time,json,math
import numpy as np
import thmM_ball as T, thmM_matrices as W
from thmM_ball import *
W._r=lambda p,q: acb(fmpq(p,q))
NM=W.NAMES; NEW=['D','H0','H2','Hx','b0','b2','w0','w2','a','N']; MAIN=NEW[1:9]; CE=dict(zip(MAIN,[1,1,1,1,1,2,2,2])); I1=acb(0,1); SPEC=('H0','H2','b2'); NT=64
TOL=1e-4                                                  # only for plausibility checks of identities that are proved exactly in thmM_equations.py (pole)
def small(x): return up(x.norm()+x.e)<TOL
def ev(S,y): return S.p(y)+box(S.e*arb(mx([abs(y)/S.A.rho]))**(S.A.N-1))        # value of a series whose rest contains only orders >=N-1 (series may have been divided by y twice)
def divy(S):
    """S/y for a series whose constant term vanishes exactly (thmM_equations.py, pole)"""
    c=S.p.coeffs(); c0=c[0] if c else acb(0); assert c0.contains(acb(0)) and up(abs(c0))<1e-12,c0; return TS(S.A,c[1:],S.e/S.A.rho)
def add(d,k,x): d[k]=d[k]+x if k in d else x
class Piece:
    """all coefficient functions of the estimate on piece i, as Taylor series with rest.  Names as in M.5:
    ('l',i,j): (L1_ij-c_i Q' delta_ij)/Q or L1_ij (c_i>c_j);  ('A',i,j),('C',i,j): L01_ij, L00_ij, divided by Q if c_i<c_j;  ('g',i),('g1',i): g_i, g_i';  ('lD',i)=L1_iD/Q, ('D1',i)=2 L01_iD, ('D0',i)=2 L00_iD-Q' L1_iD/Q;
    ('nu',i)=L00_iN;  ('k1',j)=K1_j/Q, ('k00',j),('k01',j): K00_j,K01_j, divided by Q if c_j=2;  kD0,kD1=K1_D/Q (orders n^0,n^1);  m0=(2K00_D-kD0 Q')/Q, m1=(2K01_D-kD1 Q')/Q;  q=Q+Q'^2/4"""
    def __init__(o,i,p,g,const=None):
        kind,A,K,v,Phi=background(i,p,g,NT); _,X,_,r=T.pieces()[i]; o.kind,o.x0,o.rho=kind,arb(X)/1000,arb(r)/1000; one=acb(1); at0=lambda S: S.p.coeffs()[0]; cst=lambda a: TS(A,[a],arb(0))
        if const is None: F,G,P1,Q1,Ps,mu=[at0(v[k]) for k in ('F','G','Phi1','Q1','Phis','mu')]; const=(4*F*G*P1/Q1,-P1/Q1,P1/Q1,2*mu*Ps/(F*G*Q1),Ps,mu)      # k1,kD,kH,kB: values at the pole
        o.const=const; k1,kD,kH,kB,Ps,mu=const; ix=NM.index; R={}; Ri={}; kBx=TS(A,[kB,-kB] if kind=='p' else [kB*o.x0,kB],arb(0))      # k_B x: this makes `a` odd in x
        for r,t in {'D':[('P',one),('H0',one),('H2',one)],'H0':[('H0',one)],'H2':[('H2',one)],'Hx':[('Hx',one)],'b0':[('B0',one),('Wt',Ps)],'b2':[('B2',one),('W2',Ps)],'w0':[('Wt',one+k1*Ps),('B0',k1)],'w2':[('W2',one+k1*Ps),('B2',k1)],
                    'a':[('aa',one),('P',kD),('H0',kD+kH),('H2',kD+kH),('B2',kBx),('W2',kBx*Ps)],'N':[('N',one)]}.items():                      # new variables in terms of the old ones (R) and inverse (Ri)
            for q,f in t: R.setdefault(ix(q),[]).append((r,f))
        for r,t in {'P':[('D',one),('H0',-one),('H2',-one)],'H0':[('H0',one)],'H2':[('H2',one)],'Hx':[('Hx',one)],'Wt':[('w0',one),('b0',-k1)],'W2':[('w2',one),('b2',-k1)],'B0':[('b0',one+Ps*k1),('w0',-Ps)],'B2':[('b2',one+Ps*k1),('w2',-Ps)],
                    'aa':[('a',one),('D',-kD),('H0',-kH),('H2',-kH),('b2',-kBx)],'N':[('N',one)]}.items(): Ri[ix(r)]=t
        ts=lambda x: x if isinstance(x,TS) else cst(acb(x))
        def tr(d):
            M={}
            for (a_,b_),x in d.items():
                for r,f in R[a_]:
                    for q,h in Ri[b_]: add(M,(r,q),ts(x)*f*h)
            return M
        def trr(d):
            M={}
            for b_,x in d.items():
                for q,h in Ri[b_]: add(M,q,ts(x)*h)
            return M
        Q,Q1,G,F,iG,F1,P1,c=[v[k] for k in ('Q','Q1','G','F','iG','F1','Phi1','c')]; zero=cst(acb(0)); sel=lambda d,j: {k[1:]:x for k,x in d.items() if k[0]==j}; dv=(lambda S: divy(S)*K) if kind=='p' else (lambda S: S*K); s3=lambda a: acb(a)/3
        L1=tr(sel(W.L1(v),0)); l0=W.L0(v); L0=[tr(sel(l0,j)) for j in range(3)]
        for r in NEW:                                      # u=S v, S depends on x only through -k_B x (row aa, column b2): L1 -> L1+2Q R S', L00 -> L00+R L1 S'
            if (r,'a') in L1: add(L0[0],(r,'b2'),L1[r,'a']*(-kB))
        add(L1,('a','b2'),Q*(-2*kB))
        for r in NEW[:9]:                                  # plausibility of the exact identities
            assert all((x:=L0[2].get((r,q))) is None or small(x-(1 if r==q else 0)) for q in NEW[:9]) and small(L0[1][r,r]-(2 if r=='D' else 1)) and (r,'N') not in L1 and ((r,'N') not in L0[1] or small(L0[1][r,'N']))
        assert all((x:=d_.get(('D',q))) is None or small(x) for d_ in [L1]+L0 for q in MAIN)
        S=o.S={}; S.update(Q=Q,Q1=Q1,G=G)
        if kind=='p': S['th']=K.inv(); S['thy']=divy(-Q1-S['th'])                          # theta=Q/(1-x) and d theta/dy, y=1-x
        else: om=TS(A,[acb(1-o.x0),acb(-1)],arb(0)).inv(); S['th']=Q*om; S['thy']=(-Q1-S['th'])*om
        m1=-(Phi*iG)+(Phi*c*(Phi+Ps)*F)*(-2*mu*mu)+(c*(Phi+Ps)*F*c*c*Q*(Phi+2*Ps)*F*G)*(s3(-4)*mu*mu)           # m1=(F Gamma Phi')' by (B4)
        gH=F*G*P1*s3(-8); S['g','H0']=S['g','H2']=gH; S['g','b2']=F*Phi*(-2*mu); S['g1','H0']=S['g1','H2']=m1*s3(-8); S['g1','b2']=(F1*Phi+F*P1)*(-2*mu)
        for r in MAIN:
            for q in MAIN:
                dc=CE[r]-CE[q]; x=L1.get((r,q)); sp=q=='a' and r in SPEC
                if r==q: S['l',r,r]=dv(x-Q1*CE[r])
                elif x is not None: S['l',r,q]=(dv(x)-S['g',r] if sp else dv(x)) if dc<=0 else x
                x=L0[1].get((r,q))
                if x is not None and r!=q: S['A',r,q]=dv(x) if dc<0 else x
                x=L0[0].get((r,q))
                if sp: S['C',r,q]=dv(x-Q1*S['g',r])
                elif x is not None: S['C',r,q]=dv(x) if dc<0 else x
            x=L1.get((r,'D')); S['lD',r]=dv(x) if x is not None else zero; S['D1',r]=L0[1].get((r,'D'),zero)*2; S['D0',r]=L0[0].get((r,'D'),zero)*2-S['lD',r]*Q1; S['nu',r]=L0[0].get((r,'N'),zero)
        c1=W.C1(v); c2=W.C2(v); KK=[]                       # constraint K=Q' C1+Q C2 = (KK0+n KK1)u'+(KK2+n KK3+n^2 KK4)u
        for j in range(5):
            a=trr({k[2]:x*Q1 for k,x in c1.items() if k[0]==j})
            for k,x in trr({k[2]:x*Q for k,x in c2.items() if k[0]==j}).items(): add(a,k,x)
            KK.append(a)
        add(KK[2],'b2',KK[0]['a']*(-kB)); assert 'a' not in KK[1] or small(KK[1]['a'])
        S['q']=Q+Q1*Q1*(acb(1)/4); assert small(KK[2]['N']-G*Q*6) and small(KK[3]['N']-S['q']*2) and all('N' not in KK[k] or small(KK[k]['N']) for k in (0,1,4))
        for q in MAIN:
            assert all(q not in KK[k] or small(KK[k][q]) for k in (1,4)); S['k1',q]=dv(KK[0].get(q,zero))
            for j in (0,1): x=KK[2+j].get(q,zero); S['k0%d'%j,q]=dv(x) if CE[q]==2 else x
        S['kD0'],S['kD1']=dv(KK[0]['D']),dv(KK[1]['D']); S['m0']=dv(KK[2]['D']*2-S['kD0']*Q1); S['m1']=dv(KK[3]['D']*2-S['kD1']*Q1); assert small(dv(KK[4]['D']*2)+2)
    def y(o,x): return (1-x) if o.kind=='p' else x-acb(o.x0)
    def at(o,x): y=o.y(x); return {k:ev(S,y) for k,S in o.S.items()}
    def dist(o,x): return up(abs(o.y(x))/o.rho)
def pol(c,s):
    r=acb(0)
    for a in reversed(c): r=r*s+a
    return r
def geom(h,s):
    """contour 1-X=s^2 H(s): X, H, E=2H+s H', H'"""
    H=pol(h,s); H1=pol([a*k for k,a in enumerate(h)][1:],s); return 1-s*s*H,H,2*H+s*H1,H1
def matrices_at(P,h,s,d):
    """matrices 𝖡,𝖯,𝖠,𝖢 of M.5 (index i: row) on the ball s, and the scalar data"""
    x,H,e,H1=geom(h,s); w=P.at(x); th=w['th']; thy=w['thy']; z=H*th; assert z.real>0; r=z.sqrt(); kap=e/r; sq=s*r; mod=abs(r)*s.real; eo=r/abs(r); et=kap/abs(kap); ak=abs(kap); sth=et.imag; wd=((-H1/H-s*e*thy/th).imag)/2      # sq=sqrt Q, mod=|sqrt Q|, eo=e^{i omega}, et=e^{i theta}, wd=d omega/d tau
    B,P_,A,C=[[[acb(0)]*8 for _ in range(8)] for _ in range(4)]; met=-I1*et
    for i,a in enumerate(MAIN):
        for j,b in enumerate(MAIN):
            f=d[i]/d[j]; dc=CE[a]-CE[b]; l=w.get(('l',a,b))
            if l is not None: B[i][j]=-I1*(sq*l+I1*(CE[a]*2-1)*wd/kap) if i==j else -I1*f*(eo*l if dc==-1 else sq*l if dc==0 else l/eo)
            for nm,X in (('A',A),('C',C)):
                l=w.get((nm,a,b))
                if l is not None: X[i][j]=met*f*(mod*eo*eo*l if dc==-1 else l if dc==0 else mod*l)
            if b=='a' and a in SPEC: P_[i][j]=I1*f*eo*w['g',a]; C[i][j]=C[i][j]+I1*f*eo*(w['g1',a]*sq*et-I1*wd*w['g',a]/ak)
    return dict(B=B,P=P_,A=A,C=C,ak=ak,sth=sth,mod=mod,m=abs(z),et=et,sq=sq,w=w)
def posdef(H):
    """Hermitian ball matrix: positive definite?  V* H V with an approximate eigenbasis V is strictly diagonally dominant with positive diagonal (V is then invertible)"""
    n=H.nrows(); X=np.array([[complex(float(H[i,j].real.mid()),float(H[i,j].imag.mid())) for j in range(n)] for i in range(n)]); lam,V=np.linalg.eigh((X+X.conj().T)/2)
    if not lam[0]>0: return False,float(lam[0])
    Vb=acb_mat([[acb(z.real,z.imag) for z in r] for r in V]); Vh=acb_mat([[acb(z.real,-z.imag) for z in r] for r in V.T]); X=Vh*H*Vb; b=[X[i,i].real-sum((abs(X[i,j]) for j in range(n) if j!=i),arb(0)) for i in range(n)]; return all(bool(z>0) for z in b),min(float(z.mid())-float(z.rad()) for z in b)
def hermitian(q,sJ,r,eta):
    """(sin(theta) sJ-eta) 1 + Hermitian matrix of Re(q* B p+p* P q+r q* A q); order (p,q)"""
    n=8; cj=lambda a: acb(a.real,-a.imag); X=[[(q['B'][i][j]+cj(q['P'][j][i]))/2 for j in range(n)] for i in range(n)]; di=acb(q['sth']*sJ-eta); M=[[acb(0)]*16 for _ in range(16)]
    for i in range(n):
        M[i][i]=di; M[8+i][8+i]=di
        for j in range(n): M[8+i][j]=X[i][j]; M[j][8+i]=cj(X[i][j]); M[8+i][8+j]=M[8+i][8+j]+(q['A'][i][j]+cj(q['A'][j][i]))*r/2
    return acb_mat(M)
def norm2(M):
    """upper bound of the operator norm: |M|^2 <= max_i sum_j |(M*M)_ij| v_j/v_i for every positive vector v"""
    X=np.array([[complex(float(z.real.mid()),float(z.imag.mid())) for z in r] for r in M]); n=len(M); A=np.abs(X.conj().T@X); v=np.ones(n)
    for _ in range(30): v=A@v+1e-3*np.abs(A).max(); v=v/v.max()
    G=[[sum((acb(M[k][i].real,-M[k][i].imag)*M[k][j] for k in range(n)),acb(0)) for j in range(n)] for i in range(n)]; return arb(mx([sum((abs(G[i][j])*arb(float(v[j])) for j in range(n)),arb(0))/arb(float(v[i])) for i in range(n)])).sqrt()
sq2=lambda l: sum((x*x for x in l),arb(0)).sqrt()
def scalars(q,d,n0):
    """pointwise quantities of the N- and D-terms (M.5)"""
    w,ak,sth,et=[q[k] for k in ('w','ak','sth','et')]; G=w['G']; Q=q['sq']*q['sq'] if q['pole'] else w['Q']; a=U_(q['mod']); aQ=a*a; e=abs(w['q'])-3*abs(G*Q)/n0; assert e>0; ab=lambda *k: abs(w[k if len(k)>1 else k[0]])
    sw={1:a.sqrt(),2:a.sqrt()*a}; pw=[arb(1),a,aQ]           # sw[c]=w_i^{1/2}=|Q|^{(c-1/2)/2};  pw[k]=|Q|^{k/2}
    nu=[ab('nu',i) for i in MAIN]; out={}; b1=[]; b0=[]
    for i,r in enumerate(MAIN):
        for j,c in enumerate(MAIN):
            f=d[i]/d[j]*nu[i]/(2*e); dc=CE[r]-CE[c]; b1.append(f*ab('k1',c)*pw[dc+1]); b0.append(f*(ab('k01',c)+ab('k00',c)/n0)*pw[dc+(2 if CE[c]==2 else 0)])
    out['beta1']=sq2(b1); out['beta0']=sq2(b0); out['a1']=2*sq2([d[i]*sw[CE[r]]*ab('lD',r) for i,r in enumerate(MAIN)])
    for nm,key in (('a21','D1'),('a20','D0')): out[nm]=sq2([d[i]*(arb(1) if CE[r]==1 else a)*ab(key,r) for i,r in enumerate(MAIN)])
    a3=sq2([d[i]*sw[CE[r]]*nu[i] for i,r in enumerate(MAIN)]); kS=(ab('kD1')+ab('kD0')/n0)/e; out['a3S']=a3*kS; out['a3R']=a3*a*(1+ab('m1')/(2*n0)+ab('m0')/(2*n0*n0))/e
    out['g1']=sq2([ab('k1',c)*a.sqrt()*(a if CE[c]==1 else 1)/d[j] for j,c in enumerate(MAIN)])/(2*e); out['g0']=sq2([(ab('k01',c)+ab('k00',c)/n0)*a.sqrt()*(1 if CE[c]==1 else a)/d[j] for j,c in enumerate(MAIN)])/(2*e)
    Gm=abs(G); phi=6*abs((et*G*Q/w['q']).imag); dev=phi*n0/(n0+1)**2+(3*Gm+18*Gm**2*aQ**2/(abs(w['q'])*e)+3*Gm*aQ*(ab('m1')+ab('m0')/n0)/e)/(n0+1)**2; off=6*Gm*a*kS/(n0+1)
    out['minus_spp']=-(sth-dev-off/2); out['Gam']=Gm; out['km']=ak/q['m']; out['kM']=ak; out['sin']=sth; out['minus_sin']=-sth; return out
if __name__=='__main__':
    t=time.time(); n0=int(sys.argv[1]) if len(sys.argv)>1 else 60; M=int(sys.argv[2]) if len(sys.argv)>2 else 1600; cf=json.load(open(os.path.join(HERE,'thmM_data.json')))['contour']; g,p=T.load_gc(); k=T.NMID
    h=[acb(arb(fmpq(z[0],10**6)),arb(fmpq(z[1],10**6))) for z in cf['h'][1:]]; h=[acb(1)-sum(h,acb(0))]+h; d=[arb(fmpq(z,1000)) for z in cf['d']]          # H(1)=1 exactly
    pole=Piece(k+1,p,g); P=[Piece(i,p,g,pole.const) for i in range(k)]+[pole]; print('coefficient functions on %d pieces'%len(P),round(time.time()-t,1),'s',flush=True); J0=arb(n0*(n0+1)); sJ=J0.sqrt(); r0=(arb(n0)/(n0+1)).sqrt(); sup={}; cC=0.0; data=[]; far=0.0
    def on(a,b):                                          # (the last middle piece, whose series converge slowly because Q(1)=0, is not used: its neighbours cover the contour, see the assertion ds<0.95)
        """matrices on the interval a/2^40<=s<=b/2^40, from the piece with the smallest |y|/rho"""
        global far
        s=acb(arb(a+b)/2**41+arb(0,1)*arb(b-a)/2**41); x=geom(h,s)[0]; ds=[o.dist(x) for o in P]; i=min(range(len(P)),key=lambda j: ds[j]); assert ds[i]<0.95; q=matrices_at(P[i],h,s,d); q['pole']=P[i].kind=='p'; far=max(far,ds[i]); return q
    grid=[(m*2**40)//M for m in range(M+1)]
    for m in range(M):
        q=on(grid[m],grid[m+1])
        for key,v in scalars(q,d,n0).items(): sup[key]=max(up(v),sup.get(key,-math.inf))
        cC=max(cC,up(norm2(q['C']))); data.append((grid[m],grid[m+1],q))
    S={k_:arb(v) for k_,v in sup.items()}; spp=-S['minus_spp']; t1=1/sJ; assert spp>0
    zeta=6*S['Gam']/((n0+1)*spp)*t1*(S['g0']**2+S['g1']**2*(n0+1)/n0).sqrt(); hc=(4*S['km']*S['kM']).sqrt(); ED=(S['a1']+(n0*S['a21']+S['a20'])*(hc/(2*(n0+1))).sqrt()+S['a3S']+S['a3R'])*zeta; EN=S['beta1']/(2*n0)+t1*S['beta0']; EC=t1*cC; eta=U_(ED+EN+EC)
    print('suprema:',{k_:float('%.4g'%v) for k_,v in sup.items() if 'sin' not in k_}); print('sin(theta) in [%.4f,%.4f], inf s\'\'=%.4f, h_c=%.2f, sup|kappa|=%.3f'%(-sup['minus_sin'],sup['sin'],-sup['minus_spp'],up(hc),sup['kM'])); print('n0=%d: sup|C|=%.2f  E_C=%.4f  E_N=%.4f  E_D=%.4f  zeta=%.2e;  largest |y|/rho=%.2f'%(n0,cC,up(EC),up(EN),up(ED),up(zeta),far),round(time.time()-t,1),'s',flush=True)
    low=math.inf; cnt=0; bad=[]; stack=[(u,v,q,0) for u,v,q in data]
    while stack:
        u,v,q,dep=stack.pop(); q=on(u,v) if q is None else q; z=[posdef(hermitian(q,sJ,r_,eta)) for r_ in (r0,arb(1))]
        if all(x[0] for x in z): low=min(low,*[x[1] for x in z]); cnt+=1
        elif dep<6: c=(u+v)//2; stack+=[(u,c,None,dep+1),(c,v,None,dep+1)]
        else: bad.append(round(u/2**40,5))
    print('Hermitian form positive definite on all %d intervals: %s (smallest Gershgorin bound %.4f)'%(cnt,not bad,low),bad[:6],round(time.time()-t,1),'s'); print('LARGE ORDERS n>=%d: %s'%(n0,'EXCLUDED' if not bad else 'NOT DECIDED'))
