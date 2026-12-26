#!/usr/bin/env python3
"""Every step of the proof of Theorem B (p=0) in solution.md, section 6, 100 digits, nondegenerate and degenerate horizons.
For the ring solutions of check_rings.py (CASES) the two systems a_i, b_i of n-2 vectors in the Euclidean space W are built from the residues of F_0 and F_0^{-1};  tested are
  - Delta'=vol(b)=0, Delta=vol(a)>0;  the b's lie in the hyperplane n_0^perp
  - g_i h_i=M_i with g_i=vol(n_0,a_m (m!=i)), h_i=vol in n_0^perp of b_m (m!=i), M_i=|minor of the matrix (a_l,b_m)|   (g_i, h_i are A_i, B_i in the main text)
  - M_{h-1}=c_{h-2} c_+ |det(v_{h-2},v_+)|, M_{h+2}=c_- c_{h+2} |det(v_-,v_{h+2})|  (c from the residues of f_j and the corner relation)
  - sum W_i h_i^2 <= sum W_i g_i^2 ;  sum_L g_i^2 <= 1-2|s'_U|^2 , sum_U g_i^2 <= 1-2|t'_L|^2 ;  g_{h-1}^2 <= (1-2|t'_L'|^2)(1-2|s'_U|^2) etc.
  - conclusion: M_{h-1} <= (1-delta_+) sqrt(1-delta_-')  or  M_{h+2} <= (1-delta_-) sqrt(1-delta_+')
usage: check_ring_proof.py [group 0..5 | control]"""
import sys
import mpmath as mp
from axis_solver import solve, solve_degenerate
from verify_highprec import Sol, laurent, rank1, adjinv, dot, mul, q
from check_rings import CASES
TOL=mp.mpf(10)**(-50)
def det(M): return mp.det(M) if M.rows else mp.mpf(1)
def analyse(s,deg):
    n,h,z=s.n,s.hor,s.z; F0=s.F0; G0=lambda k: adjinv(F0(k)); e={}; info={}
    def put(name,*v): e[name]=max([e.get(name,mp.mpf(0))]+[abs(t) for t in v])
    def ineq(name,a,b): e[name]=max(e.get(name,mp.mpf(0)),a-b if a>b+mp.mpf(10)**-70*(1+abs(b)) else mp.mpf(0))
    L=list(range(h)); U=list(range(h+2,n)); LU=L+U; nodes=L+([] if deg else [h,h+1])+U; zt=z[h]
    rad=lambda i: min([abs(z[m]-z[i]) for m in range(n) if z[m]!=z[i]] or [mp.mpf(1)])/20
    S,T,sg,ka={},{},{},{}
    for i in nodes:
        lf=laurent(F0,z[i],rad(i),(-1,0)); lg=laurent(G0,z[i],rad(i),(-1,)); sg[i],S[i],_=rank1(lf[-1]); a,T[i],_=rank1(lg[-1]); w=mul(lf[0],T[i]); m=max(range(3),key=lambda t:abs(S[i][t])); ka[i]=w[m]/S[i][m]
    Tm={(i,l):(sg[i]*ka[i] if i==l else dot(S[i],T[l])/(z[i]-z[l])) for i in nodes for l in nodes}
    if deg:
        lf=laurent(F0,zt,rad(h),(-2,-1)); s1,sz,r1=rank1(lf[-2]); a=max(range(3),key=lambda t:abs(sz[t])); M1=lf[-1]; w=[mp.mpf(0)]*3; w[a]=M1[a,a]/(2*sz[a])
        for t in range(3):
            if t!=a: w[t]=(M1[a,t]-w[a]*sz[t])/sz[a]
        P=lambda u: dot(sz,u); Q=lambda u,du: dot(w,u)+dot(sz,du)
        vecT={l:[Tm[i,l] for i in nodes]+[P([t/(zt-z[l]) for t in T[l]]),Q([t/(zt-z[l]) for t in T[l]],[-t/(zt-z[l])**2 for t in T[l]])] for l in nodes}
        const=lambda c: [S[i][c] for i in nodes]+[sz[c],w[c]]; m=len(nodes); ip=lambda x,y: -dot(x[:m],y[:m])+x[m]*y[m+1]+x[m+1]*y[m]; dim=m+2; unit={i:[mp.mpf(int(t==i)) for t in nodes]+[mp.mpf(0)]*2 for i in nodes}
    else:
        vecT={l:[Tm[i,l] for i in nodes] for l in nodes}; const=lambda c:[S[i][c] for i in nodes]; ip=lambda x,y: mp.fsum(sg[i]*x[r]*y[r] for r,i in enumerate(nodes)); dim=n; unit={i:[mp.mpf(int(t==i)) for t in nodes] for i in nodes}
    sh,sc=const(0),const(2); mu2=s.l[h]+(s.Om[0]*s.chi[0]+s.Om[1]*s.chi[1])/2; lin=lambda x,c,y: [a+c*b for a,b in zip(x,y)]
    pr=lambda x: lin(lin(x,-ip(x,sh)/mu2,sh),2*ip(x,sc),sc); eu=lambda x,y:-ip(x,y); gram=lambda X,Y: mp.matrix([[eu(a,b) for b in Y] for a in X]) if X and Y else mp.matrix(0,0)
    A=[pr(vecT[l]) for l in L]+[pr(unit[i]) for i in U]; B=[pr(unit[i]) for i in L]+[pr(vecT[l]) for l in U]; m=len(A); GA=gram(A,A); N=gram(A,B); D2=det(GA)
    # n_0: B=C A with C=N^T GA^{-1};  Delta'=0 <=> det N=0;  n_0=sum x_i a_i with (n_0,b_m)=0, i.e. x^T N=0, normalised by x^T GA x=1
    put("Delta'=0",det(N))
    if m==1: x=mp.matrix([1])
    else:
        ad=[[(-1)**(r+c)*det(mp.matrix([[N[u,v] for v in range(m) if v!=c] for u in range(m) if u!=r])) for c in range(m)] for r in range(m)]            # cofactors: rows of N^T-kernel
        c0=max(range(m),key=lambda c:max(abs(ad[r][c]) for r in range(m))); x=mp.matrix([ad[r][c0] for r in range(m)])
        if max(abs(t) for t in x)<mp.mpf(10)**-40: info['rank']='b-vectors have rank < n-3'; return e,info,None
    x=x/mp.sqrt((x.T*GA*x)[0]); n0=[mp.fsum(x[r]*A[r][t] for r in range(m)) for t in range(dim)]
    put('n_0 orthogonal to all b_i, unit',*[eu(n0,b) for b in B],eu(n0,n0)-1)
    vol=lambda X: mp.sqrt(abs(det(gram(X,X))))
    g=[vol([n0]+[A[t] for t in range(m) if t!=r]) for r in range(m)]; hh=[vol([B[t] for t in range(m) if t!=r]) for r in range(m)]; D=mp.sqrt(D2)
    M=[abs(det(mp.matrix([[N[u,v] for v in range(m) if v!=r] for u in range(m) if u!=r]))) if m>1 else mp.mpf(1) for r in range(m)]
    put('g_i=Delta|x_i|',*[g[r]-D*abs(x[r]) for r in range(m)]); put('g_i h_i=M_i',*[g[r]*hh[r]-M[r] for r in range(m)])
    wt=[abs(z[i]-zt) for i in LU]; W=[mp.fprod(wt[t] for t in range(m) if t!=r) for r in range(m)]; ineq('sum W h^2 <= sum W g^2',mp.fsum(W[r]*hh[r]**2 for r in range(m)),mp.fsum(W[r]*g[r]**2 for r in range(m)))
    tL=mp.fsum(T[l][1]**2 for l in L); sU=mp.fsum(S[i][2]**2 for i in U); gL=mp.fsum(g[r]**2 for r,i in enumerate(LU) if i<h); gU=mp.fsum(g[r]**2 for r,i in enumerate(LU) if i>h)
    ineq('sum_L g^2 <= 1-2|s_U|^2',gL,1-2*sU); ineq('sum_U g^2 <= 1-2|t_L|^2',gU,1-2*tL)
    # cone factors from the residues of f_j and the corner relation
    allv=[[mp.mpf(0),mp.mpf(1)]]+[None if j==h else s.V[j] for j in range(n-1)]+[[mp.mpf(1),mp.mpf(0)]]; full=lambda j: [mp.mpf(0)]+list(allv[j])
    def f(j,k):
        if j==0: return F0(k)[2,2]
        row=mul(adjinv(s.left(j-1,k)).T,[a/(2*(k-z[j-1])) for a in full(j)]); return q(F0(k),row,row)
    res=lambda j,i: laurent(lambda k:f(j,k),z[i],rad(i),(-1,))[-1]; c={0:mp.mpf(1),n:mp.mpf(1)}
    for i in L: c[i+1]=c[i]*mp.sqrt(abs(res(i,i)/res(i+1,i)))
    for i in reversed(U): c[i]=c[i+1]*mp.sqrt(abs(res(i+1,i)/res(i,i)))
    dt2=lambda a,b: abs(a[0]*b[1]-a[1]*b[0]); put('p=0',dt2(allv[h],allv[h+2])); dm=2*T[0][1]**2 if L else mp.mpf(0); dp=2*S[n-1][2]**2 if U else mp.mpf(0); ok=False
    if L:
        r=LU.index(h-1); put('M_{h-1}=c_{h-2}c_+|det|',M[r]-c[h-1]*c[h+2]*dt2(allv[h-1],allv[h+2])); d1=dm if len(L)>1 else mp.mpf(0); ineq('g_{h-1}^2 <= Hadamard',g[r]**2,(1-2*mp.fsum(T[l][1]**2 for l in L[:-1]))*(1-2*sU)); b=(1-dp)*mp.sqrt(1-d1); ok|=M[r]<=b*(1+mp.mpf(10)**-60); info['left']=(M[r],b)
    if U:
        r=LU.index(h+2); put('M_{h+2}=c_-c_{h+2}|det|',M[r]-c[h]*c[h+3]*dt2(allv[h],allv[h+3])); d1=dp if len(U)>1 else mp.mpf(0); ineq('g_{h+2}^2 <= Hadamard',g[r]**2,(1-2*mp.fsum(S[i][2]**2 for i in U[1:]))*(1-2*tL)); b=(1-dm)*mp.sqrt(1-d1); ok|=M[r]<=b*(1+mp.mpf(10)**-60); info['right']=(M[r],b)
    e['conclusion: one of the two inequalities']=mp.mpf(0) if ok else mp.mpf(1); info['Delta']=D
    return e,info,mp.fsum(W[r]*hh[r]**2 for r in range(m))/mp.fsum(W[r]*g[r]**2 for r in range(m))
if __name__=='__main__':
    arg=sys.argv[1] if len(sys.argv)>1 else None; ctl=arg=='control'; grp=2 if ctl else int(arg) if arg else None; tot=nb=0; worst=mp.mpf(0)
    for num,(bs,as_,l,chi,V) in enumerate(CASES):
        if grp is not None and num%6!=grp: continue
        for deg in (False,True):
            if deg and V is not None: continue
            r=solve_degenerate(bs,as_,l,chi) if deg else solve(bs,as_,l,chi,V)
            if r is None or not r.get('ok',True): print('no double precision seed',bs,as_,deg); continue
            ll=list(l)
            if deg: ll[len(bs)]=0
            s=Sol(r['x'],ll,chi,r['V'],len(bs)); s.refine()
            if ctl: s.x[0]+=mp.mpf(10)**(-20); s.set(s.x)
            e,info,ratio=analyse(s,deg); bad={k:mp.nstr(t,3) for k,t in e.items() if abs(t)>TOL}; w=max(abs(t) for t in e.values()); worst=max(worst,w); tot+=len(e); nb+=len(bad)
            print('degenerate   ' if deg else 'nondegenerate','left',bs,'right',as_,'real vectors' if V else '','| %d checks, worst'%len(e),mp.nstr(w,2),'| (M, bound)',{k:tuple(mp.nstr(t,6) for t in v) for k,v in info.items() if isinstance(v,tuple)},'| ratio of the two sums',mp.nstr(ratio,6) if ratio is not None else info,'| FAILED: %s'%bad if bad else '| all pass',flush=True)
    print('group',grp,'checks',tot,'failed',nb,'worst error',mp.nstr(worst,3))
