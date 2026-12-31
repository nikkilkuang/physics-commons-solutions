#!/usr/bin/env python3
"""A member of a LOCAL family with terms of higher degree, near a point of T' close to T; used by run_sparkling.py (numerical illustration, not part of the proof).
Family: v* + R1 + R2 + sum_{15 monomials of degree<=2} alpha_k N_k   (c, l, R1, R2 as in check_double_eye.py; 12 of the 15 directions are transversal to G3, three are G3-directions).
In the coordinates x=dX, y=d^2 Y the member alpha_k=d^{w_k} beta_k is  v* + sum beta_k N_k + d R1 + d^2 R2.
  python3 local_model.py d eps [l1,l2,l3]     (default l=3,1,4) finds (double precision) beta with the nine connections of T' (triangles of size eps at p=(0,0), q=(1,0)) and an orthonormal basis of nine directions
                                   on which the nine gaps are independent; writes local_<d>_<eps>.json (local_<d>_<eps>_<l1>_<l2>_<l3>.json). All stored double precision numbers define the field exactly.
class ModelLocal has the interface of hidden_pair.Model, for arbitrary precision: parameters p in R^9, beta = beta_* + V p."""
import sys,os,json
from operator import mul
import gmpy2
from gmpy2 import mpfr
from taylor import horner,to_section
HERE=os.path.dirname(os.path.abspath(__file__))
EDGES={"S1M":('S1','M',1),"S1I'":('S1',"I'",1),"S2I'":('S2',"I'",1),"MI":('M','I',2),"I'I":("I'",'I',2),"I'M'":("I'","M'",2),"IS1":('I','S1',3),"IS2":('I','S2',3),"M'S2":("M'",'S2',3)}
class GField:
    """polynomial field with arbitrary monomials x^a y^b; Taylor series of its solutions"""
    def __init__(s,P,Q):
        s.P={k:mpfr(v) for k,v in P.items() if v!=0}; s.Q={k:mpfr(v) for k,v in Q.items() if v!=0}; need=set(s.P)|set(s.Q)
        s.rule=[((a,0),(a-1,0),(1,0)) for a in range(2,max(a for a,b in need)+1)]+[((0,b),(0,b-1),(0,1)) for b in range(2,max(b for a,b in need)+1)]+[((a,b),(a,0),(0,b)) for a,b in sorted(need) if a and b]
    def __call__(s,x,y):
        f=lambda D: sum((c*x**a*y**b for (a,b),c in D.items()),mpfr(0)); return f(s.P),f(s.Q)
    def jac(s,x,y):
        dx=lambda D: sum((c*a*x**(a-1)*y**b for (a,b),c in D.items() if a),mpfr(0)); dy=lambda D: sum((c*b*x**a*y**(b-1) for (a,b),c in D.items() if b),mpfr(0))
        return dx(s.P),dy(s.P),dx(s.Q),dy(s.Q)
    def products(s,T,k):                                                      # coefficient k of all products; T[(1,0)], T[(0,1)] are known up to k
        T[(0,0)][k:]=[mpfr(1 if k==0 else 0)]
        for m,A,B in s.rule: T[m][k:]=[sum(map(mul,T[A][:k+1],T[B][k::-1]),mpfr(0))]
    def table(s): return {m:[] for m in [(0,0),(1,0),(0,1)]+[r[0] for r in s.rule]}
    def rhs(s,T,k): return sum((c*T[m][k] for m,c in s.P.items()),mpfr(0)),sum((c*T[m][k] for m,c in s.Q.items()),mpfr(0))
    def series(s,x0,y0,N,sg=1):
        T=s.table(); X=T[(1,0)]; Y=T[(0,1)]; X.append(x0); Y.append(y0)
        for k in range(N):
            s.products(T,k); a,b=s.rhs(T,k); X.append(sg*a/(k+1)); Y.append(sg*b/(k+1))
        return X,Y
class ModelLocal:
    def __init__(s,fn,N=40):
        s.D=D=json.load(open(fn)); s.N=N; s.l=[mpfr(a) for a in D['l']]; s.tol=mpfr(2)**(-gmpy2.get_context().precision+20); s.E=dict(EDGES)
        s.xv={v:mpfr(a[0]) for v,a in D['vertices'].items()}; s.yv={v:mpfr(a[1]) for v,a in D['vertices'].items()}
        s.sec={e:tuple(mpfr(v) for v in D['sections'][e]) for e in s.E}                              # (x, lower end, upper end, y on the Darboux curve)
        s.key=lambda t: tuple(int(a) for a in t.split(','))
        s.P0={s.key(k):mpfr(v) for k,v in D['P0'].items()}; s.Q0={s.key(k):mpfr(v) for k,v in D['Q0'].items()}  # v*+dR1+d^2R2 (without the beta-terms)
        s.MX=[tuple(m) for m in D['MX']]; s.MY=[tuple(m) for m in D['MY']]
    def beta(s,p): return [mpfr(b)+sum((mpfr(v)*q for v,q in zip(row,p)),mpfr(0)) for b,row in zip(s.D['beta'],s.D['V'])]
    def field(s,p):
        P=dict(s.P0); Q=dict(s.Q0); be=s.beta(p)
        for m,b in zip(s.MX,be): P[m]=P.get(m,mpfr(0))+b
        for m,b in zip(s.MY,be[len(s.MX):]): Q[m]=Q.get(m,mpfr(0))+b
        s.F=GField(P,Q); s.S={}
        for v in s.xv:
            x,y=s.xv[v],s.yv[v]
            for it in range(60):
                a,b=s.F(x,y); J=s.F.jac(x,y); D=J[0]*J[3]-J[1]*J[2]; dx=(J[3]*a-J[1]*b)/D; dy=(-J[2]*a+J[0]*b)/D; x-=dx; y-=dy
                if abs(dx)+abs(dy)<s.tol: break
            J=s.F.jac(x,y); T=J[0]+J[3]; D=J[0]*J[3]-J[1]*J[2]; assert D<0; R=gmpy2.sqrt(T*T/4-D); s.S[v]=(x,y,J,T/2-R,T/2+R)
        return s.F
    def branch(s,v,kind,xdir):
        """point close to the saddle v on its unstable (kind 'u') or stable ('s') separatrix, on the side xdir"""
        x,y,J,m,p=s.S[v]; lam=p if kind=='u' else m; e=(J[1],lam-J[0]) if abs(J[1])>abs(J[2]) else (lam-J[3],J[2])
        n=abs(e[0])+abs(e[1]); sg=1 if e[0]*xdir>0 else -1; N=max(30,gmpy2.get_context().precision//6); T=s.F.table(); X=T[(1,0)]; Y=T[(0,1)]
        X+=[x,sg*e[0]/n]; Y+=[y,sg*e[1]/n]; s.F.products(T,0); s.F.products(T,1)
        for k in range(2,N+1):
            X.append(mpfr(0)); Y.append(mpfr(0)); s.F.products(T,k); a,b=s.F.rhs(T,k); A11=k*lam-J[0]; A12=-J[1]; A21=-J[2]; A22=k*lam-J[3]; D=A11*A22-A12*A21
            X[k]=(A22*a-A12*b)/D; Y[k]=(-A21*a+A11*b)/D; s.F.products(T,k)
        h=gmpy2.exp(gmpy2.log(s.tol/max(abs(X[N]),abs(Y[N])))/N)/2; return horner(X,h),horner(Y,h)
    def go(s,x,y,sg,names=None): return to_section(s.F,x,y,{e:s.sec[e][:3] for e in (names or s.sec)},sg,s.N,s.tol)
if __name__=='__main__':
    for v in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v]='1'
    tag='_'.join(sys.argv[3].split(',')) if len(sys.argv)>3 else ''
    if tag: os.environ['RESIDUES']=sys.argv[3]
    import numpy as np,multiprocessing as mp
    from check_triangles import *
    d,eps=float(sys.argv[1]),float(sys.argv[2]); pool=mp.Pool(4)
    bT=solve_T(d)[0]; b0,_=darboux(0.); b1,g=darboux(eps); V=verts(g); assert V['M'][0]<V['S1'][0]<V['I'][0]<V["I'"][0]<V['S2'][0]<V["M'"][0]
    beta=bT+(b1-b0); J=None
    for it in range(14):
        if it%2==0 and it<8 or J is None:
            hh=1e-6*eps; B=np.vstack([beta]+[beta+hh*e for e in np.eye(15)]+[beta-hh*e for e in np.eye(15)]); g_=gaps(pool,B,d,V); F=g_[:,0]; J=(g_[:,1:16]-g_[:,16:])/(2*hh)
        else: F=gaps(pool,beta[None],d,V)[:,0]
        print('iteration',it,'largest gap %.1e'%abs(F).max(),flush=True)
        if abs(F).max()<5e-12: break
        beta=beta+np.linalg.lstsq(J,-F,rcond=1e-12)[0]
    Vt=np.linalg.svd(J)[2][:9]; CP,CQ=coefs(beta[None],d); vert={v:[float(a[0]) for a in saddle(CP,CQ,*V[v])[:2]] for v in V}
    lam={v:(lambda s:float(-s[6][0]/s[7][0]))(saddle(CP,CQ,*V[v])) for v in V}
    sec={}
    for e,(a,b,i) in EDGES.items():
        xm=(vert[a][0]+vert[b][0])/2; ym=float(g[i-1](xm)); w=min(abs(float(h(xm))-ym) for k,h in enumerate(g) if k!=i-1)/2; sec[e]=[xm,ym-w,ym+w,ym]
    P,Q=field(np.zeros(15),d); str_=lambda D:{f'{a},{b}':float(v) for (a,b),v in D.items() if v!=0}
    w_=[3-(a+2*b-1) for a,b in MX]+[3-(a+2*b-2) for a,b in MY]
    out=dict(d=d,eps=eps,c=[float(v) for v in c],l=[float(v) for v in l],beta=[float(v) for v in beta],V=[[float(v) for v in r] for r in Vt.T],vertices=vert,sections=sec,P0=str_(P),Q0=str_(Q),MX=MX,MY=MY,exponents=lam,weights=w_)
    json.dump(out,open(os.path.join(HERE,f'local_{d:g}_{eps:g}'+('_'+tag if tag else '')+'.json'),'w'),indent=0)
    print('exponents at the point of T\':',{v:round(x,4) for v,x in lam.items()}); a=np.log(lam['S1']*lam['S2']); print('ln lambda(gamma)/|ln lambda(gamma\')| there: %.4f'%((a+np.log(lam['M']))/-(a+np.log(lam["M'"]))))
    print('alpha_k=d^w_k beta_k :',[float('%.3g'%(d**w*b)) for w,b in zip(w_,beta)],'  rho =',round(sum(abs(d**w*b)**(1/w) for w,b in zip(w_,beta)),3))
