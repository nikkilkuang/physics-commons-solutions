#!/usr/bin/env python3
"""High-precision check (mpmath, 100 digits) of every step of the proof of Theorem 2 (black rings, p=0; supplement.md, Appendix C).

The solutions are built as in verify_highprec.py (class Sol: product formula + Newton refinement; seed from axis_solver.py).  All quantities of the proof
are then computed from F_0(k) by Laurent expansion, the radii, lapses and cone factors from the metric on the axis.
Notation of the program: nodes 0..n-1, horizon between nodes h and h+1, L = nodes < h, U = nodes > h+1 (degenerate horizon: nodes h, h+1 coincide = zeta).
A check passes if it holds to 1e-50.   usage: check_rings.py [group 0..5 | control]     control: Omega_1 shifted by 1e-20, the identities must fail
"""
import sys
import mpmath as mp
from axis_solver import solve, solve_degenerate
from verify_highprec import Sol, laurent, rank1, adjinv, outer, dot, mul, q, I3, Cm, TOL
cross=lambda a,b:[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
det2=lambda a,b:a[0]*b[1]-a[1]*b[0]
def check(s,deg):
    e={}; n=s.n; h=s.hor; z=s.z; ell=s.l[h]; Om=s.Om; chi=s.chi; mu2=ell+(Om[0]*chi[0]+Om[1]*chi[1])/2
    def put(name,*vals): e[name]=max([e.get(name,mp.mpf(0))]+[abs(v) for v in vals])
    def ineq(name,a,b): e[name+' (inequality)']=max(e.get(name+' (inequality)',mp.mpf(0)),a-b if a>b*(1+mp.mpf(10)**-70)+mp.mpf(10)**-70 else mp.mpf(0))      # a<=b
    L=list(range(h)); U=list(range(h+2,n)); idx=L+U; F0=s.F0; G0=lambda k:adjinv(F0(k))
    rad=lambda i:min([abs(z[m]-z[i]) for m in range(n) if z[m]!=z[i]] or [mp.mpf(1)])/20
    v2=[[mp.mpf(0),mp.mpf(1)]]+[None if j==h else s.V[j] for j in range(n-1)]+[[mp.mpf(1),mp.mpf(0)]]
    if dot(v2[h],v2[h+2])<0: v2[h+2]=[-a for a in v2[h+2]]                                 # choice of sign: v_+ = v_-
    put('p=0: v_+=v_-',v2[h][0]-v2[h+2][0],v2[h][1]-v2[h+2][1])
    xi=[mp.mpf(1),Om[0],Om[1]]; V3=[[mp.mpf(0)]+list(v) if v is not None else xi for v in v2]; v=V3[h]; u=[mp.mpf(0),-v[2]/dot(v,v),v[1]/dot(v,v)]; dt=[mp.mpf(1),mp.mpf(0),mp.mpf(0)]
    al=cross(v,xi); Omu=al[0]                                                             # alpha = v x xi, Om_u = alpha(d_t)
    if len(idx)==0: return None
    # residue data of F_0, F_0^{-1}
    S={};T={}
    for i in idx: sg,S[i],_=rank1(laurent(F0,z[i],rad(i),(-1,))[-1]); a,T[i],_=rank1(laurent(G0,z[i],rad(i),(-1,))[-1]); put('signs sigma=sigma_prime=-1 at the extra nodes',sg+1,a-1)
    # horizon matrix G, residue vectors tau_i, a_i=alpha(tau_i)
    P=lambda k:s.left(h,k)*(-I3+outer([(2*(k-z[h])+1)*a for a in dt],xi)); GG=lambda k:(lambda p:p.T*G0(k)*p)(P(k)); tau={}
    chh=[-(Om[0]*chi[0]+Om[1]*chi[1]),chi[0],chi[1]]; dtp=[dt[a]+chh[a] for a in range(3)]
    for i in (idx if deg else range(n)):
        sg,tau[i],_=rank1(laurent(GG,z[i],rad(i),(-1,))[-1]); 
        if i in idx:
            have=dot(dtp,tau[i])/(2*(z[i]-z[h+1])) if i<h else dot(dt,tau[i])/(2*(z[i]-z[h])); want=S[i][0] if i<h else T[i][0]
            if have*want<0: tau[i]=[-t for t in tau[i]]; have=-have
            put('(5.6)',have-want)
    a={i:dot(al,tau[i]) for i in tau}
    if not deg: put('a_h=a_{h+1}=0',a[h],a[h+1])
    # cone factors, radii, lapses from the metric on the axis:  F_j=-g+f_j b b^T on I_j
    def Fj(j,k):
        if j==0: return F0(k)
        w=V3[j]; nn=dot(w,w); Mi=adjinv(s.left(j-1,k)*(-I3+outer([(2*(k-z[j-1])+1)*t/nn for t in w],w))); return Mi*F0(k)*Mi.T
    def res_f(j,i): return laurent(lambda k:q(Fj(j,k),V3[j],V3[j]),z[i],rad(i),(-1,))[-1]
    c2=[None]*(n+1); c2[0]=mp.mpf(1); c2[n]=mp.mpf(1)
    if deg:
        for i in L: c2[i+1]=c2[i]*abs(res_f(i,i)/res_f(i+1,i))
        for i in reversed(U): c2[i]=c2[i+1]*abs(res_f(i+1,i)/res_f(i,i))
    else:
        for i in range(n): c2[i+1]=(c2[i] if i else 1)*abs(res_f(i,i)/res_f(i+1,i))
        put('closure c_n=1',c2[n]-1)
    c=[mp.sqrt(t) if t is not None else None for t in c2]; cm,cp=c[h],c[h+2]
    def gdiag(j,i,w,order):                                                                # g(w,w) at the end point z_i of the axis rod I_j (ratio of leading Laurent coefficients)
        nu=laurent(lambda k:(lambda F:q(F,V3[j],w)**2-q(F,w,w)*q(F,V3[j],V3[j]))(Fj(j,k)),z[i],rad(i),(order,))[order]; de=laurent(lambda k:q(Fj(j,k),V3[j],V3[j]),z[i],rad(i),(order,))[order]; return nu/de
    od=-2 if deg else -1; Rm2=gdiag(h,h,u,od); Rp2=gdiag(h+2,h+1,u,od); RR=mp.sqrt(Rm2*Rp2)
    N2={i:-gdiag(i+1,i,dt,-1) for i in L}; N2.update({i:-gdiag(i,i,dt,-1) for i in U})       # lapse^2 at the corners (vector d_t = (1,0,0))
    N={i:mp.sqrt(N2[i]) for i in idx}
    ap0=lambda k:G0(k)[0,0]; a0=lambda k:F0(k)[0,0]
    for i in L: put("N_l^-2 = F_0^-1(dt,dt)(z_l)",1/N2[i]-laurent(ap0,z[i],rad(i),(0,))[0])
    for i in U: put('N_i^-2 = F_0(d_t,d_t)(z_i)',1/N2[i]-laurent(a0,z[i],rad(i),(0,))[0])
    for i in L[1:]: ineq('lapse decreases towards the horizon rod side (L)',N[i],N[i-1])
    for i in U[:-1]: ineq('lapse decreases towards the horizon rod side (U)',N[i],N[i+1])
    for i in idx: ineq('N<1',N[i],mp.mpf(1))
    # Gamma, Lambda_-, Lambda_+ and the rod functions
    Gam=lambda k:Omu**2-mp.fsum(a[i]**2/(k-z[i]) for i in L)+mp.fsum(a[i]**2/(k-z[i]) for i in U)
    Lm=lambda k:Omu-mp.fsum(T[i][0]*a[i]/(k-z[i]) for i in U); Lp=lambda k:Omu+mp.fsum(S[i][0]*a[i]/(k-z[i]) for i in L)
    Y=lambda j,k:mul(adjinv(s.left(j-1,k)).T,[t/(2*(k-z[j-1])) for t in V3[j]]) if j else [mp.mpf(0),mp.mpf(0),mp.mpf(1)]
    k=mp.mpc('0.371','1.1')*(1+z[-1]); F=F0(k); Ym,Yp=Y(h,k),Y(h+2,k); put('Gamma(k)=G(alpha,alpha)',Gam(k)-q(GG(k),al,al))
    put("f_-=Lam_-^2-a'Gam",q(F,Ym,Ym)-Lm(k)**2+ap0(k)*Gam(k)); put('f_+=Lam_+^2-a Gam',q(F,Yp,Yp)-Lp(k)**2+a0(k)*Gam(k)); put('(not used) f_-+=Lam_-Lam_+ - Gam',q(F,Ym,Yp)-Lm(k)*Lp(k)+Gam(k))
    put('Gamma at the poles = -1/R^2',Gam(z[h])+1/Rm2,Gam(z[h+1])+1/Rp2); put('mu^2 Om_u=sum s a+sum t a',mu2*Omu-mp.fsum(S[i][0]*a[i] for i in L)-mp.fsum(T[i][0]*a[i] for i in U))
    # coefficients rho
    coef=lambda vec,base:(lambda m:vec[m]/base[m])(max(range(3),key=lambda t:abs(base[t]))); r_m={}; r_p={}
    for i in L:
        w=laurent(lambda k:mp.matrix(Y(h,k)),z[i],rad(i),(-1,))[-1]; r_m[i]=coef(w,T[i]); w=laurent(lambda k:mp.matrix(Y(h+2,k)),z[i],rad(i),(-1,))[-1]; r_p[i]=coef(w,T[i])
        put("rho_l^-^2=a'(z_l)a_l^2",r_m[i]**2-a[i]**2/N2[i])
    for i in U:
        w=laurent(lambda k:mp.matrix(mul(F0(k),Y(h,k))),z[i],rad(i),(-1,))[-1]; r_m[i]=coef(w,S[i]); w=laurent(lambda k:mp.matrix(mul(F0(k),Y(h+2,k))),z[i],rad(i),(-1,))[-1]; r_p[i]=coef(w,S[i])
        put('rho_i^+^2=a(z_i)a_i^2',r_p[i]**2-a[i]**2/N2[i])
    put('sum_L rho^- t1=-v1/2, sum_U rho^+ s2=-v2/2',mp.fsum(r_m[i]*T[i][1] for i in L)+v[1]/2,mp.fsum(r_p[i]*S[i][2] for i in U)+v[2]/2)
    # Gram matrix of the vectors g_l (l in L), g_i (i in U); x=sum xi^c g_c
    m=len(idx); Til=lambda i,l:dot(S[i],T[l])/(z[i]-z[l]); G=mp.matrix(m,m)
    for r,i in enumerate(idx):
        for t,j in enumerate(idx):
            d=mp.mpf(1) if i==j else mp.mpf(0)
            G[r,t]=d-2*T[i][1]*T[j][1] if i<h and j<h else d-2*S[i][2]*S[j][2] if i>h and j>h else Til(j,i) if i<h else Til(i,j)
    X=[r_m[i] if i<h else r_p[i] for i in idx]; xg=[mp.fsum(G[r,t]*X[t] for t in range(m)) for r in range(m)]
    put('(x,g_l)=rho^- - rho^+, (x,g_i)=rho^+ - rho^-',*[xg[r]-(r_m[i]-r_p[i] if i<h else r_p[i]-r_m[i]) for r,i in enumerate(idx)]); xx=dot(X,xg)
    # second moments
    if deg:
        lF=laurent(F0,z[h],rad(h),(-2,))[-2][0,0]; lG=laurent(G0,z[h],rad(h),(-2,))[-2][0,0]; M1=(lF+lG)/Rm2; M2=(lF+lG)/Rp2; put('degenerate: R_-=R_+',Rm2-Rp2); E1=E2=lF+lG
    else:
        A=rank1(laurent(F0,z[h+1],rad(h+1),(-1,))[-1])[1][0]**2; B=rank1(laurent(G0,z[h],rad(h),(-1,))[-1])[1][0]**2
        t=rank1(laurent(G0,z[h+1],rad(h+1),(-1,))[-1])[1][0]**2; s1=rank1(laurent(F0,z[h],rad(h),(-1,))[-1])[1][0]**2; E1=ell*(A+t); E2=ell*(B+s1); M1=E1/Rp2; M2=E2/Rm2
    wt=lambda i,j:abs(z[i]-z[j])
    put('second moment identity at z_h',mp.fsum(wt(i,h)*xg[r]**2 for r,i in enumerate(idx))-M1); put('second moment identity at z_{h+1}',mp.fsum(wt(i,h+1)*xg[r]**2 for r,i in enumerate(idx))-M2)
    put('(5.10)/(8.3)',mp.fsum(wt(i,h)*(S[i][0]**2 if i<h else T[i][0]**2) for i in idx)-mu2**2+E1,mp.fsum(wt(i,h+1)*(S[i][0]**2 if i<h else T[i][0]**2) for i in idx)-mu2**2+E2)
    put('sum a^2/dist = Om_u^2+1/R^2',mp.fsum(a[i]**2/wt(i,h) for i in idx)-Omu**2-1/Rm2,mp.fsum(a[i]**2/wt(i,h+1) for i in idx)-Omu**2-1/Rp2)
    ineq('E(1+Om_u^2R_-^2)<=mu^4',E1*(1+Omu**2*Rm2),mu2**2); lhs=mp.fsum(abs(a[i]*xg[r]) for r,i in enumerate(idx)); ineq('sum|a_c(x,g_c)|<=mu^2/(R_-R_+)',lhs,mu2/RR); mx=max(1/N[i] for i in idx); ineq('|x|^2<=max(1/N) mu^2/(R_-R_+)',xx,mx*mu2/RR)
    # volumes and conclusion
    D2=mp.det(G); put('2mu^2 c_-c_+=Delta^2R_-R_+',2*mu2*cm*cp-D2*RR); out={}
    def minor(r):
        if m==1: return mp.mpf(1)
        keep=[t for t in range(m) if t!=r]; H=mp.matrix(m-1,m-1)
        for x_,i in enumerate(keep):
            for y_,j in enumerate(keep): H[x_,y_]=G[i,j]
        return mp.det(H)
    lapse=[N[h-1] if L else mp.inf,N[h+2] if U else mp.inf]
    for side in (0,1):
        if (side==0 and not L) or (side==1 and not U): continue
        i=h-1 if side==0 else h+2; r=idx.index(i); far,near=(h-1,h+2) if side==0 else (h+3,h)      # rods: far neighbour of the corner, rod on the other side of the horizon
        D=abs(det2(v2[far],v2[h]))*c[far]*c[near]; put('corner relation',D-2*cm*cp*a[i]**2/N[i]); V=minor(r)
        hb=(1-2*mp.fsum(T[l][1]**2 for l in L if l!=i))*(1-2*mp.fsum(S[j][2]**2 for j in U if j!=i)); ineq('volume of the other g_c <= Hadamard bound <= 1',V,hb); ineq('volume of the other g_c <= Hadamard bound <= 1',hb,mp.mpf(1))
        ineq('(xi Delta)^2<=|x|^2 V',X[r]**2*D2,xx*V); ineq('p c c <= N max(1/N) V',D,N[i]*mx*V)
        if N[i]==min(lapse): ineq('THEOREM 2: p c c <= Hadamard bound at the corner with the smaller lapse',D,hb)
        out['left' if side==0 else 'right']=dict(N=N[i],D=D,bound=hb)
    return e,out
CASES=[ # left integers, right integers, rod lengths, chi, (optional) explicit real rod vectors;   v_-=+-v_+ in all cases
 ([0],[],[.8,1.],[.4,.9],None),([],[0],[1.,.7],[.9,.3],None),([1],[1],[.6,1.,.9],[.5,.8],None),([-1],[-1],[.3,.4,.9],[1.5,-.8],None),
 ([1,1],[],[.5,.8,1.],[.3,.7],None),([2,1],[1],[.6,.8,1.,.9],[.5,.6],None),([3,0],[0],[.7,.4,.5,1.2],[1.1,.4],None),([2,1],[1,2],[.6,.8,1.,.9,.5],[.5,.3],None),
 ([2,1],[1,2],[.2,.3,.1,.4,.6],[2.5,1.7],None),([2,2,1],[1],[.5,.6,.8,1.,.9],[.4,.5],None),
 ([0],[0],[.6,.7,.9],[.8,.6],[[.8,.7],[0,0],[.8,.7]]),([2,1],[1],[.6,.5,.7,.9],[.8,.9],[[.9,1.7],[1.1,.8],[0,0],[1.1,.8]])]
if __name__=='__main__':
    ctl=len(sys.argv)>1 and sys.argv[1]=='control'; grp=2 if ctl else int(sys.argv[1]) if len(sys.argv)>1 else None; tot=nb=0; worst=mp.mpf(0)
    for num,(bs,as_,l,chi,V) in enumerate(CASES):
        if grp is not None and num%6!=grp: continue
        for deg in (False,True):
            if deg and V is not None: continue
            r=solve_degenerate(bs,as_,l,chi) if deg else solve(bs,as_,l,chi,V)
            if r is None or not r.get('ok',True): print('no double precision seed',bs,as_,deg); continue
            ll=list(l)
            if deg: ll[len(bs)]=0
            s=Sol(r['x'],ll,chi,r['V'],len(bs)); rs=s.refine()
            if ctl: s.x[0]+=mp.mpf(10)**(-20); s.set(s.x)
            e,out=check(s,deg); bad={k:mp.nstr(t,3) for k,t in e.items() if abs(t)>TOL}; w=max(abs(t) for t in e.values()); worst=max(worst,w); tot+=len(e); nb+=len(bad)
            print('degenerate   ' if deg else 'nondegenerate','left',bs,'right',as_,'real vectors' if V else '','| residual',mp.nstr(rs,2),'| %d checks, worst'%len(e),mp.nstr(w,2),'|',{k:{a:mp.nstr(b,8) for a,b in d.items()} for k,d in out.items()},'| FAILED: %s'%bad if bad else '| all pass',flush=True)
    print('group',grp,'checks',tot,'failed',nb,'worst error',mp.nstr(worst,3))
