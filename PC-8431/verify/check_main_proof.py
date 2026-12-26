#!/usr/bin/env python3
"""Every step of the proof of Theorem A (p c_-c_+ <= 1) in solution.md, sections 4-7, 100 digits, nondegenerate and degenerate horizons.
For the solutions of verify_highprec.py (CASES) the residues of F_0 and F_0^{-1} are computed from the product formula and the following is tested:
  Lemma 1       signs of the residues; s^_i=0 on U, t^_l=0 on L
  Lemma 7       (degenerate) double poles of F_0 and F_0^{-1} at zeta: rank one and positive; form of the simple poles in (24); N_-,N_+>0 and their expressions by s_zeta, t_zeta;  mu^2>0
  (11), (12)    determinants of all blocks T_JJ, J={1..j} and J={j+1..n}, and their 'mixed' partners;  cone factors c_j from the residues of f_j and (2)
  (15), (16)    inner products of ALL columns T^(l) with each other and with s^, s'
  (17), (25)    the residue identity for vectors x orthogonal to s' (random x), and the residues behind it
  (19)          the identity between the two quadratic forms on W (both reference points z_h, z_{h+1}); Lemma 4(ii): Delta>0
  (20), Lemma 5 inner products (a_l,b_m) and all minors: |det N_J|=c_j c_k |det(v_j,v_k)| for all axis rods j left and k right of the horizon
  (21)          Delta Delta'=p c_-c_+,  Delta'<=Delta<=1, Hadamard bound (Lemma 6)
usage: check_main_proof.py [group 0..3]     (no argument: all)
       check_main_proof.py control          negative control: one parameter shifted by 1e-20"""
import sys
import mpmath as mp
from axis_solver import solve, solve_degenerate
from verify_highprec import Sol, laurent, rank1, adjinv, dot, mul, q, CASES
TOL=mp.mpf(10)**(-50)
def rnd(m,seed): return [mp.mpf(((seed*7919+37*i*i+101*i+13)%211)-105)/29 for i in range(m)]       # fixed "random" numbers
def adj_form(M,a,b):                                                                                # a^T adj(M) b
    m=len(a)
    if m==0: return mp.mpf(0)
    B=mp.matrix(m+1,m+1)
    for i in range(m):
        for j in range(m): B[i,j]=M[i,j]
        B[i,m]=b[i]; B[m,i]=a[i]
    return -mp.det(B)
def det(M): return mp.det(M) if M.rows else mp.mpf(1)
def analyse(s,deg):
    n,h,z=s.n,s.hor,s.z; F0=s.F0; G0=lambda k: adjinv(F0(k)); e={}
    def put(name,*v): e[name]=max([e.get(name,mp.mpf(0))]+[abs(t) for t in v])
    L=list(range(h)); U=list(range(h+2,n)); nodes=L+([] if deg else [h,h+1])+U; zt=z[h]
    rad=lambda i: min([abs(z[m]-z[i]) for m in range(n) if z[m]!=z[i]] or [mp.mpf(1)])/20
    S,T,sg,sp,ka={},{},{},{},{}
    for i in nodes:
        lf=laurent(F0,z[i],rad(i),(-1,0)); lg=laurent(G0,z[i],rad(i),(-1,)); sg[i],S[i],_=rank1(lf[-1]); a,T[i],_=rank1(lg[-1]); sp[i]=-a
        put('signs',sg[i]-(1 if i==h+1 else -1),sp[i]-(1 if i==h else -1)); w=mul(lf[0],T[i]); m=max(range(3),key=lambda t:abs(S[i][t])); ka[i]=w[m]/S[i][m]
    Tm={(i,l):(sg[i]*ka[i] if i==l else dot(S[i],T[l])/(z[i]-z[l])) for i in nodes for l in nodes}
    # the Lorentzian space: components (nodes ; P,Q)
    if deg:
        lf=laurent(F0,zt,rad(h),(-2,-1)); lg=laurent(G0,zt,rad(h),(-2,-1)); s1,sz,r1=rank1(lf[-2]); s2,tz,r2=rank1(lg[-2]); put('double poles: rank one, positive',r1,r2,s1-1,s2-1); a=max(range(3),key=lambda t:abs(sz[t])); M1=lf[-1]; w=[mp.mpf(0)]*3; w[a]=M1[a,a]/(2*sz[a])
        for t in range(3):
            if t!=a: w[t]=(M1[a,t]-w[a]*sz[t])/sz[a]
        a=max(range(3),key=lambda t:abs(tz[t])); M2=lg[-1]; v=[mp.mpf(0)]*3; v[a]=M2[a,a]/(2*tz[a])
        for t in range(3):
            if t!=a: v[t]=(M2[a,t]-v[a]*tz[t])/tz[a]
        put('(24) simple poles',*[M1[i,j]-sz[i]*w[j]-w[i]*sz[j] for i in range(3) for j in range(3)],*[M2[i,j]-tz[i]*v[j]-v[i]*tz[j] for i in range(3) for j in range(3)])
        P=lambda u: dot(sz,u); Q=lambda u,du: dot(w,u)+dot(sz,du); O=[mp.mpf(0)]*3
        vecT={l:[Tm[i,l] for i in nodes]+[P([t/(zt-z[l]) for t in T[l]]),Q([t/(zt-z[l]) for t in T[l]],[-t/(zt-z[l])**2 for t in T[l]])] for l in nodes}
        const=lambda c: [S[i][c] for i in nodes]+[sz[c],w[c]]; m=len(nodes)
        ip=lambda x,y: -dot(x[:m],y[:m])+x[m]*y[m+1]+x[m+1]*y[m]; dim=m+2
        unit={i:[mp.mpf(int(t==i)) for t in nodes]+[mp.mpf(0)]*2 for i in nodes}
    else:
        vecT={l:[Tm[i,l] for i in nodes] for l in nodes}; const=lambda c:[S[i][c] for i in nodes]; ip=lambda x,y: mp.fsum(sg[i]*x[r]*y[r] for r,i in enumerate(nodes)); dim=n; unit={i:[mp.mpf(int(t==i)) for t in nodes] for i in nodes}
    sh,sc=const(0),const(2); mu2=s.l[h]+(s.Om[0]*s.chi[0]+s.Om[1]*s.chi[1])/2
    e['mu^2>0']=mp.mpf(0) if mu2>0 else mp.mpf(1)
    for l in nodes:
        put('(15)',ip(vecT[l],sh)-T[l][0],ip(vecT[l],sc),*[ip(vecT[l],vecT[m])-(sp[l] if l==m else 0)-2*T[l][1]*T[m][1] for m in nodes])
    put('(16)',ip(sh,sh)-mu2,ip(sc,sc)+mp.mpf(1)/2,ip(sh,sc)); put('s^_i=0 on U, t^_l=0 on L',*[S[i][0] for i in U],*[T[l][0] for l in L])
    # (17), (25): x orthogonal to s'
    lin=lambda x,c,y: [a+c*b for a,b in zip(x,y)]
    def pole_part(x):                      # sum <x,e_i> s_i/(k-z_i) (+ part at zeta)
        def f(k):
            v=[mp.fsum(ip(x,unit[i])*S[i][t]/(k-z[i]) for i in nodes) for t in range(3)]
            if deg: v=[v[t]+x[-2]*sz[t]/(k-zt)**2+(x[-1]*sz[t]+x[-2]*w[t])/(k-zt) for t in range(3)]
            return v
        return f
    def extra(x):                          # P'^2: square of t_zeta applied to the regular part r=S_x-F_0 u at zeta
        i0=max(range(3),key=lambda t:abs(sz[t])); u0=[mp.mpf(0)]*3; u0[i0]=x[-2]/sz[i0]; du=[mp.mpf(0)]*3; du[i0]=(x[-1]-dot(w,u0))/sz[i0]; f=pole_part(x)
        r=laurent(lambda k: mp.matrix([a-b for a,b in zip(f(k),mul(F0(k),[u0[t]+(k-zt)*du[t] for t in range(3)]))]),zt,rad(h),(-2,-1,0)); put('S_x-F_0u regular at zeta',*r[-2],*r[-1]); return dot(tz,list(r[0]))**2
    def sums(x,z0): return mp.fsum((z[i]-z0)*(sg[i]*ip(x,unit[i])**2-sp[i]*ip(x,vecT[i])**2) for i in nodes)
    for seed in range(1,4):
        x=rnd(dim,seed); x=lin(x,2*ip(x,sc),sc); put('x orthogonal to s\'',ip(x,sc)); f=pole_part(x); B=20*(z[-1]+1); g=lambda k: q(G0(k),f(k),f(k)); c=laurent(g,mp.mpf(0),B,(-1,-2)); put('F_0^-1(S,S)=<x,s^>^2/k^2+O(k^-3)',c[-1],c[-2]-ip(x,sh)**2)
        put('residues of F_0^-1(S,S)',*[laurent(g,z[l],rad(l),(-1,))[-1]-sg[l]*ip(x,unit[l])**2+sp[l]*ip(x,vecT[l])**2 for l in nodes])
        if deg: pp=extra(x); put('double pole of F_0^-1(S,S)',laurent(g,zt,rad(h),(-2,))[-2]-x[-2]**2-pp); put('(25)',sums(x,zt)+x[-2]**2+pp-ip(x,sh)**2)
        else: put('(17) sum of the residues of F_0^-1(S,S)',mp.fsum(sg[i]*ip(x,unit[i])**2-sp[i]*ip(x,vecT[i])**2 for i in nodes)); put('(17)',sums(x,0)-ip(x,sh)**2,sums(x,zt)-ip(x,sh)**2)
    # W, the two systems of vectors, volumes
    pr=lambda x: lin(lin(x,-ip(x,sh)/mu2,sh),2*ip(x,sc),sc); eu=lambda x,y:-ip(x,y)
    A=[pr(vecT[l]) for l in L]+[pr(unit[i]) for i in U]; Bs=[pr(unit[i]) for i in L]+[pr(vecT[l]) for l in U]; m=len(A)
    put('T^(l) in W (l in L), e_i-2s\'_i s\' (i in U)',*[A[r][t]-vecT[l][t] for r,l in enumerate(L) for t in range(dim)],*[A[len(L)+r][t]-unit[i][t]+2*S[i][2]*sc[t] for r,i in enumerate(U) for t in range(dim)])
    gram=lambda X,Y: mp.matrix([[eu(a,b) for b in Y] for a in X]) if X else mp.matrix(0,0)
    D2,Dp2=det(gram(A,A)),det(gram(Bs,Bs)); N=gram(A,Bs)
    for seed in range(4,6):                # (19)
        x=pr(rnd(dim,seed)); wt=lambda i: abs(z[i]-zt); lhs=mp.fsum(wt(l)*eu(x,vecT[l])**2 for l in L)+mp.fsum(wt(i)*eu(x,unit[i])**2 for i in U); rhs=mp.fsum(wt(i)*eu(x,unit[i])**2 for i in L)+mp.fsum(wt(l)*eu(x,vecT[l])**2 for l in U)
        put('(19) identity between the two forms',lhs-rhs-(x[-2]**2+extra(x) if deg else s.l[h]*(eu(x,unit[h+1])**2+eu(x,vecT[h+1])**2)))
        if not deg: put('(19) the same with z_{h+1}',mp.fsum(abs(z[i]-z[h+1])*(eu(x,vecT[i])**2-eu(x,unit[i])**2)*(1 if i<h else -1) for i in L+U)-s.l[h]*(eu(x,unit[h])**2+eu(x,vecT[h])**2))
    for r,l in enumerate(L):
        put('(20)',*[N[r,c]-Tm[i,l] for c,i in enumerate(L)],*[N[r,len(L)+c]+2*T[l][1]*T[j][1] for c,j in enumerate(U)])
    for r,j in enumerate(U):
        put('(20)',*[N[len(L)+r,c]+2*S[j][2]*S[i][2] for c,i in enumerate(L)],*[N[len(L)+r,len(L)+c]-Tm[j,l] for c,l in enumerate(U)])
    # cone factors from the residues of f_j and (2.6)
    allv=[[mp.mpf(0),mp.mpf(1)]]+[None if j==h else s.V[j] for j in range(n-1)]+[[mp.mpf(1),mp.mpf(0)]]; full=lambda j: [mp.mpf(0)]+list(allv[j])
    def Y(j,k): return [mp.mpf(0),mp.mpf(0),mp.mpf(1)] if j==0 else mul(adjinv(s.left(j-1,k)).T,[a/(2*(k-z[j-1])) for a in full(j)])
    def f(j,k): row=Y(j,k); return q(F0(k),row,row)
    if deg:                                                                                         # Lemma 7: N_-=[s_zeta(Y_{h-1}(zeta))]^2, N_+=[t_zeta(Z(zeta))]^2, Z=F_0 Y_{h+1}
        Nm,Np=[laurent(lambda k:f(j,k),zt,rad(h),(-2,))[-2] for j in (h,h+2)]; ym=laurent(lambda k:mp.matrix(Y(h,k)),zt,rad(h),(-1,0)); zp=laurent(lambda k:mp.matrix(mul(F0(k),Y(h+2,k))),zt,rad(h),(-2,-1,0))
        put('Lemma 7: Y_{h-1}, F_0 Y_{h+1} regular at zeta',*ym[-1],*zp[-1],*zp[-2]); put('Lemma 7: N_-,N_+',Nm-dot(sz,list(ym[0]))**2,Np-dot(tz,list(zp[0]))**2); e['Lemma 7: N_-,N_+>0']=mp.mpf(0) if Nm>0 and Np>0 else mp.mpf(1)
    res=lambda j,i: laurent(lambda k:f(j,k),z[i],rad(i),(-1,))[-1]
    c={0:mp.mpf(1),n:mp.mpf(1)}
    for i in L: c[i+1]=c[i]*mp.sqrt(abs(res(i,i)/res(i+1,i)))
    for i in reversed(U): c[i]=c[i+1]*mp.sqrt(abs(res(i+1,i)/res(i,i)))
    blk=lambda I: mp.matrix([[Tm[i,l] for l in I] for i in I]) if I else mp.matrix(0,0); LU=L+U
    for j in list(range(h+1))+list(range(h+2,n+1)):                                                 # Lemma 2
        J=list(range(j)) if j<=h else list(range(j,n)); d,y=det(blk(J)),2*adj_form(blk(J),[T[l][1] for l in J],[S[i][2] for i in J]); a,b=(1,0) if j<=h else (0,1); v=allv[j]
        sg_=mp.sign(d*v[a]+y*v[b]); put('(11)' if j<=h else '(12)',d-sg_*c[j]*v[a],y-sg_*c[j]*v[b])
    for j in range(h+1):                                                                            # Lemma 5
        for k in range(h+2,n+1):
            J=[r for r,i in enumerate(LU) if i<j or i>=k]; put('Lemma 5',abs(det(mp.matrix([[N[r,t] for t in J] for r in J]) if J else mp.matrix(0,0)))-c[j]*c[k]*abs(allv[j][0]*allv[k][1]-allv[j][1]*allv[k][0]))
    vm,vp,cm,cp=allv[h],allv[h+2],c[h],c[h+2]; p=abs(vm[0]*vp[1]-vm[1]*vp[0]); HB=(1-2*mp.fsum(T[l][1]**2 for l in L))*(1-2*mp.fsum(S[i][2]**2 for i in U))
    D,Dp=mp.sqrt(D2),mp.sqrt(abs(Dp2)); put('(21) Delta Delta\'=p c_-c_+',D*Dp-p*cm*cp); e["(21) Delta'<=Delta, 0<Delta^2<=Hadamard bound<=1"]=mp.mpf(0) if Dp2<=D2*(1+mp.mpf(10)**-70)+mp.mpf(10)**-70 and 0<D2<=HB*(1+mp.mpf(10)**-70)<=1+2*mp.mpf(10)**-70 else mp.mpf(1)
    if m: e["Delta'<Delta<1 if there is a finite axis rod"]=mp.mpf(0) if Dp2<D2<1 and HB<1 else mp.mpf(1)
    return e,dict(Delta=D,Deltap=Dp,pcc=p*cm*cp),p
if __name__=='__main__':
    arg=sys.argv[1] if len(sys.argv)>1 else None; ctl=arg=='control'; grp=0 if ctl else int(arg) if arg else None; tot=nb=0; worst=mp.mpf(0)
    for num,(bs,as_,l,chi) in enumerate(CASES):
        if grp is not None and num%4!=grp: continue
        for deg in (False,True):
            if deg and len(l)==1: continue
            r=solve_degenerate(bs,as_,l,chi) if deg else solve(bs,as_,l,chi); ll=list(l)
            if r is None: print('no double precision seed',bs,as_,deg); continue
            if deg: ll[len(bs)]=0
            s=Sol(r['x'],ll,chi,r['V'],len(bs)); s.refine()
            if ctl: s.x[0]+=mp.mpf(10)**(-20); s.set(s.x)
            e,res,p=analyse(s,deg); bad={k:mp.nstr(v,3) for k,v in e.items() if abs(v)>TOL}; w=max(abs(v) for v in e.values()); worst=max(worst,w); tot+=len(e); nb+=len(bad)
            print('degenerate   ' if deg else 'nondegenerate','left',bs,'right',as_,'p=%d'%int(mp.nint(p)),'| %d checks, worst error'%len(e),mp.nstr(w,2),'|',{k:mp.nstr(v,12) for k,v in res.items()},'| FAILED: %s'%bad if bad else '| all pass',flush=True)
    print('group',grp,'checks',tot,'failed',nb,'worst error',mp.nstr(worst,3))
