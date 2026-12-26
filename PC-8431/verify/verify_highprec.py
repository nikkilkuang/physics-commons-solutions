#!/usr/bin/env python3
"""Independent high-precision (mpmath) check of every identity used in the proof (supplement.md), for nondegenerate AND degenerate horizons.

Only the *initial guess* comes from the double precision solver axis_solver.py; everything else (product formula, Newton refinement, residues,
identities) is re-implemented here with mpmath at DPS=100 digits.  Residues, regular parts and double-pole coefficients are Laurent coefficients computed
with an M-point trapezoidal rule on a circle whose radius is 1/20 of the distance to the nearest other node (error 20^-M, no cancellation).
A check "passes" if the identity holds to 1e-50 (relative to 1+size of the terms).

usage: python3 verify_highprec.py [case-group 0..5]     (no argument: all groups one after another)
       python3 verify_highprec.py control               negative control on group 0: a parameter is shifted by 1e-20 and most checks must FAIL
"""
import sys, itertools
import mpmath as mp
import numpy as np
from axis_solver import solve, solve_degenerate
DPS=100; mp.mp.dps=DPS; TOL=mp.mpf(10)**(-50); MPT=64
I3=mp.eye(3); Cm=mp.diag([-1,1,-1])
def outer(a,b): return mp.matrix(3,3)+mp.matrix([[a[i]*b[j] for j in range(3)] for i in range(3)])
def dot(a,b): return mp.fsum(a[i]*b[i] for i in range(len(a)))
def col(M,j): return [M[i,j] for i in range(M.rows)]
def mul(M,v): return [mp.fsum(M[i,j]*v[j] for j in range(3)) for i in range(3)]
def q(M,a,b): return dot(a,mul(M,b))
class Sol:
    """data of the product formula  F0 = - X_0(z_1)^{-1} R_1 ... R_{n-1} X_n(z_n) C ,  R_j = 1+eta_j v_j^T/(2(k-z_{j+1}))"""
    def __init__(s,x,l,chi,V,hor):
        s.l=[mp.mpf(a) for a in l]; s.chi=[mp.mpf(a) for a in chi]; s.hor=hor; s.n=len(l)+1
        s.V=[[mp.mpf(a) for a in v] for v in V]; s.z=[mp.mpf(0)]
        for a in s.l: s.z.append(s.z[-1]+a)
        s.x=[mp.mpf(a) for a in x]; s.set(s.x)
    def set(s,x):
        s.Om=x[:2]; s.vec=[]; s.eta=[]; m=2
        for j in range(s.n-1):
            if j==s.hor:
                s.vec.append([mp.mpf(1),x[0],x[1]]); s.eta.append([2*s.l[j]+x[0]*s.chi[0]+x[1]*s.chi[1],-s.chi[0],-s.chi[1]])
            else:
                a,b=s.V[j]; nn=a*a+b*b; s.vec.append([mp.mpf(0),a,b])
                s.eta.append([x[m],(2*s.l[j]*a-x[m+1]*b)/nn,(2*s.l[j]*b+x[m+1]*a)/nn]); m+=2
        S=mp.matrix(3,3)
        for e,v in zip(s.eta,s.vec): S+=outer(e,v)/2
        s.bL=[2*S[0,2],2*S[1,2]]; s.bR=[-2*S[0,1],-2*S[2,1]]
    def XLinv(s,k): x=2*(k-s.z[0]); return mp.matrix([[-1,0,s.bL[0]/x],[0,-1,s.bL[1]/x],[0,0,1/x]])
    def XR(s,k): return mp.matrix([[-1,s.bR[0],0],[0,2*(k-s.z[-1]),0],[0,s.bR[1],-1]])
    def R(s,j,k): return I3+outer(s.eta[j],s.vec[j])/(2*(k-s.z[j+1]))
    def left(s,m,k):                      # X_0(z_1)^{-1} R_1..R_m   (m finite rods)
        M=s.XLinv(k)
        for j in range(m): M=M*s.R(j,k)
        return M
    def F0(s,k): return -s.left(s.n-1,k)*s.XR(k)*Cm
    def resid(s):
        L=s.z[-1]; out=[]
        for i in range(s.n+1):
            k=-L/3-mp.mpf(i+1)*L/7; F=s.F0(k); out+= [F[0,1]-F[1,0],F[0,2]-F[2,0],F[1,2]-F[2,1]]
        return out
    def refine(s,it=9):
        x=list(s.x); m=len(x); h=mp.mpf(10)**(-60)
        for _ in range(it):
            s.set(x); f=s.resid(); J=mp.matrix(len(f),m)
            for i in range(m):
                y=list(x); y[i]+=h; s.set(y); g=s.resid()
                for r in range(len(f)): J[r,i]=(g[r]-f[r])/h
            A=J.T*J; b=J.T*mp.matrix(f); d=mp.lu_solve(A,b); x=[x[i]-d[i] for i in range(m)]
            if max(abs(t) for t in d)<mp.mpf(10)**(-DPS+15): break
        s.set(x); s.x=x; return max(abs(t) for t in s.resid())
def rank1(M):
    """M symmetric rank one -> (sign, vector, error)"""
    i=max(range(3),key=lambda a:abs(M[a,a])); sg=mp.sign(M[i,i]); v=[M[i,j]/mp.sqrt(abs(M[i,i])) for j in range(3)]
    return sg,v,mp.mnorm(M-sg*outer(v,v),'f')/mp.mnorm(M,'f')
def laurent(fn,z0,rad,orders):
    """Laurent coefficients of fn (matrix or scalar valued, real on the real axis) at z0; all other singularities at distance >= 20*rad (or, if rad is the
    large radius of an expansion at infinity, inside |k-z0|<rad/20)"""
    acc={m:None for m in orders}
    for j in range(MPT//2):                              # points in the upper half plane; the lower half gives the complex conjugate
        u=mp.expjpi(mp.mpf(2*j+1)/MPT); w=rad*u; v=fn(z0+w)
        for m in orders:
            t=v*(w**(-m)); acc[m]=t if acc[m] is None else acc[m]+t
    re=lambda t: t.apply(mp.re) if isinstance(t,mp.matrix) else mp.re(t)
    return {m:re(acc[m])*mp.mpf(2)/MPT for m in orders}
def adjinv(F):
    """inverse of a 3x3 matrix by cofactors"""
    c=lambda i,j:F[(i+1)%3,(j+1)%3]*F[(i+2)%3,(j+2)%3]-F[(i+1)%3,(j+2)%3]*F[(i+2)%3,(j+1)%3]
    d=F[0,0]*c(0,0)+F[0,1]*c(0,1)+F[0,2]*c(0,2); return mp.matrix([[c(j,i)/d for j in range(3)] for i in range(3)])
def check(s,deg):
    e={}; n=s.n; h=s.hor; z=s.z; ell=s.l[h]; Om=s.Om; chi=s.chi; mu2=ell+(Om[0]*chi[0]+Om[1]*chi[1])/2
    def put(name,*vals): e[name]=max([e.get(name,mp.mpf(0))]+[abs(v) for v in vals])
    nodes=[i for i in range(n) if not(deg and i in(h,h+1))]
    F0=s.F0; G0=lambda k: adjinv(F0(k)); e0=[mp.mpf(1),mp.mpf(0),mp.mpf(0)]
    def rad(i): return min([abs(z[m]-z[i]) for m in range(n) if z[m]!=z[i]] or [mp.mpf(1)])/20
    # --- asymptotics
    big=20*(z[-1]+1); LF=laurent(F0,mp.mpf(0),big,(2,1,0,-1)); LG=laurent(G0,mp.mpf(0),big,(2,1,0,-1)); det=mp.det(F0(mp.mpc(1,2))); put('det F0=-1',det+1)
    D=LF[1]-2*outer([0,1,0],[0,1,0]); put('F0 at infinity',*LF[2],*D,LF[0][0,0]-1,LF[0][0,1],LF[0][0,2],LF[0][1,2],LF[0][2,2])
    D=LG[1]+2*outer([0,0,1],[0,0,1]); put('F0^-1 at infinity',*LG[2],*D,LG[0][0,0]-1,LG[0][0,1],LG[0][0,2],LG[0][1,2],LG[0][1,1])
    put('mu^2 from F_00, F^00',LF[-1][0,0]-mu2,LG[-1][0,0]+mu2); e['mu2>=ell']=mp.mpf(0) if mu2>ell or (chi[0]==0 and chi[1]==0) else mp.mpf(1)
    # --- residues of F0, F0^-1
    S={};T={};sg={};sgp={};al={}
    for i in nodes:
        lf=laurent(F0,z[i],rad(i),(-2,-1,0)); lg=laurent(G0,z[i],rad(i),(-2,-1,0)); put('simple poles',*lf[-2],*lg[-2])
        sg[i],S[i],r1=rank1(lf[-1]); a,T[i],r2=rank1(lg[-1]); sgp[i]=-a; put('rank one residues',r1,r2); put('s.t=0',dot(S[i],T[i]))
        put('signs of residues',sg[i]-(1 if i==h+1 else -1),sgp[i]-(1 if i==h else -1))
        w=mul(lf[0],T[i]); m=max(range(3),key=lambda a:abs(S[i][a])); al[i]=w[m]/S[i][m]; put('F0(z_i)t_i || s_i',*[w[a]-al[i]*S[i][a] for a in range(3)])
        w=mul(lg[0],S[i]); put("F0^-1(z_i)s_i=sigma sigma' alpha t_i",*[w[a]-sg[i]*sgp[i]*al[i]*T[i][a] for a in range(3)])
    put('s_i0=0 above, t_i0=0 below',*[S[i][0] for i in nodes if i>h+1],*[T[i][0] for i in nodes if i<h])
    Tm={(i,j):(sg[i]*al[i] if i==j else dot(S[i],T[j])/(z[i]-z[j])) for i in nodes for j in nodes}
    xi=[mp.mpf(1),Om[0],Om[1]]; dt=e0; chh=[-(Om[0]*chi[0]+Om[1]*chi[1]),chi[0],chi[1]]; dtp=[dt[a]+chh[a] for a in range(3)]
    # --- horizon function G=P^T F0^-1 P
    def P(k): x=k-z[h]; return s.left(h,k)*(-I3+outer([(2*x+1)*a for a in dt],xi))
    def GG(k): p=P(k); return p.T*G0(k)*p
    k=mp.mpc('0.371','1.1')*(1+z[-1]); x=k-z[h]; y=k-z[h+1]; g=GG(k); sc=1+mp.mnorm(g,'f')
    put('G(dt,dt)=4x^2F^00',(q(g,dt,dt)-4*x*x*G0(k)[0,0])/sc); put("G(dt,dt')=4xy",(q(g,dt,dtp)-4*x*y)/sc); put("G(dt',dt')=4y^2F_00",(q(g,dtp,dtp)-4*y*y*F0(k)[0,0])/sc)
    put('det G=-1',mp.det(g)+1)
    ax=[[-Om[0],mp.mpf(1),mp.mpf(0)],[-Om[1],mp.mpf(0),mp.mpf(1)]]      # basis alpha_1, alpha_2 of ann(xi)
    tau={}
    for i in nodes:
        lt=laurent(GG,z[i],rad(i),(-2,-1)); put('tau: simple pole',*lt[-2]); sgn,tau[i],r=rank1(lt[-1]); put('tau: rank one',r); put('tau: sign',sgn-(1 if i>h else -1))
        want=2*(z[i]-z[h+1])*S[i][0] if i<=h else 2*(z[i]-z[h])*T[i][0]; have=dot(dtp,tau[i]) if i<=h else dot(dt,tau[i]); zero=dot(dt,tau[i]) if i<=h else dot(dtp,tau[i])
        if want*have<0: tau[i]=[-a for a in tau[i]]; have=-have
        put('tau: time components',want-have,zero)
    hat={i:[dot(ax[0],tau[i]),dot(ax[1],tau[i])] for i in nodes}
    wd=lambda a,b:a[0]*b[1]-a[1]*b[0]
    allv=[[mp.mpf(0),mp.mpf(1)]]+[None if j==h else s.V[j] for j in range(n-1)]+[[mp.mpf(1),mp.mpf(0)]]; vm=allv[h]; vp=allv[h+2]; p=abs(wd(vm,vp))
    for a in range(2):
        for b in range(2):
            val=ax[a][0]*ax[b][0]+mp.fsum((1 if i>h else -1)*hat[i][a]*hat[i][b]/(k-z[i]) for i in nodes); put('G on ann(xi)',(val-q(g,ax[a],ax[b]))/sc)
        put('G(dt,alpha)',(q(g,dt,ax[a])-2*x*(-ax[a][0]+mp.fsum(T[i][0]*hat[i][a]/(k-z[i]) for i in nodes if i>h)))/sc if not deg else 0)
        put("G(dt',alpha)",(q(g,dtp,ax[a])-2*y*(-ax[a][0]-mp.fsum(S[j][0]*hat[j][a]/(k-z[j]) for j in nodes if j<=h)))/sc if not deg else 0)
    # --- rod functions and cone factors
    vfull=[[mp.mpf(0)]+list(v) if v is not None else xi for v in allv]
    def f(j,k):                             # f_j = y_j^T F_0 y_j,  y_j^T = v_j^T (P_1...P_j)^{-1}
        if j==0: return F0(k)[2,2]
        row=[a/(2*(k-z[j-1])) for a in vfull[j]]; row=mul(adjinv(s.left(j-1,k)).T,row); return q(F0(k),row,row)
    def res_f(j,i): c=laurent(lambda k:f(j,k),z[i],rad(i),(-3,-2,-1)); put('f_j: simple poles',c[-3],c[-2]); return c[-1]
    c2=[None]*(n+1); c2[0]=mp.mpf(1); c2[n]=mp.mpf(1)
    if deg:
        for i in range(h): c2[i+1]=c2[i]*abs(res_f(i,i)/res_f(i+1,i))
        for i in range(n-1,h+1,-1): c2[i]=c2[i+1]*abs(res_f(i+1,i)/res_f(i,i))
    else:
        for i in range(n): lo=res_f(i,i); hi=res_f(i+1,i); put('signs of f_j',mp.sign(lo)-(1 if i==h+1 else -1),mp.sign(hi)-(-1 if i==h else 1)); c2[i+1]=(c2[i] if i else 1)*abs(lo/hi)
        put('closure c_n=1',c2[n]-1)
    cm2=c2[h]; cp2=c2[h+2]; res={}
    if not deg:
        A=S[h+1][0]**2; B=T[h][0]**2; ik2=c2[h+1]
        put('A sum rule',A-mu2-mp.fsum(S[j][0]**2 for j in range(h+1))); put('B sum rule',B-mu2-mp.fsum(T[i][0]**2 for i in range(h+1,n)))
        put("T Sig' T^t=Sig+2 s_N s_N^t",*[mp.fsum(sgp[l]*Tm[i,l]*Tm[m,l] for l in nodes)-(sg[i] if i==m else 0)-2*S[i][2]*S[m][2] for i in nodes for m in nodes])
        put("T^t Sig T=Sig'+2 t^1 t^1t",*[mp.fsum(sg[l]*Tm[l,i]*Tm[l,m] for l in nodes)-(sgp[i] if i==m else 0)-2*T[i][1]*T[m][1] for i in nodes for m in nodes])
        put("s_0=T Sig' t^0",*[S[i][0]-mp.fsum(sgp[l]*Tm[i,l]*T[l][0] for l in nodes) for i in nodes])
        for j in range(1,n+1):              # determinant formula for c_j v_j, all rods
            Tj=mp.matrix(j,j)
            for a in range(j):
                for b in range(j): Tj[a,b]=Tm[a,b]
            def bord(u):  # u^T adj(Tj) s_N
                M=mp.matrix(j+1,j+1)
                for a in range(j):
                    for b in range(j): M[a,b]=Tj[a,b]
                    M[a,j]=S[a][2]; M[j,a]=T[a][u]
                return -mp.det(M)
            r=[2*bord(0),2*bord(1),mp.det(Tj)]; c=mp.sqrt(c2[j]); w=[c*a for a in vfull[j]]; sn=mp.sign(dot(r,w)); put('determinant formula for c_j v_j',*[sn*r[a]-w[a] for a in range(3)])
        m=h+1; Rm=mp.matrix(m,m)
        for a in range(m):
            for b in range(m-1): Rm[a,b]=Tm[a,b]
            Rm[a,m-1]=mp.sqrt(2)*S[a][2]
        put('kappa^-2=2B det(RR^t)',ik2-2*B*mp.det(Rm)**2)
        M=mp.eye(m)-Rm*Rm.T
        for a in range(m):
            for b in range(m): M[a,b]+=S[a][0]*S[b][0]/mu2
        put('RR^t<=1+s0s0^t/mu^2',max(mp.mpf(0),-min(mp.eigsy(M,eigvals_only=True))))
        qh=dot(hat[h],hat[h])/dot(vm,vm); qp=dot(hat[h+1],hat[h+1])/dot(vp,vp)
        put('tau_h || v_-, tau_h+1 || v_+',wd(hat[h],vm),wd(hat[h+1],vp)); put('c_-^2=q_h/(kappa^2 B), c_+^2=q_h+1/(kappa^2 A)',cm2-ik2*qh/B,cp2-ik2*qp/A)
        for a in range(2): put('(V)',mu2*ax[a][0]-mp.fsum(S[j][0]*hat[j][a] for j in range(h+1))-mp.fsum(T[i][0]*hat[i][a] for i in range(h+1,n)))
        put('(M)',mu2**2-ell*A-mp.fsum(S[j][0]**2*(z[h]-z[j]) for j in range(h))-mp.fsum(T[i][0]**2*(z[i]-z[h]) for i in range(h+1,n)))
        put("(M')",mu2**2-ell*B-mp.fsum(S[j][0]**2*(z[h+1]-z[j]) for j in range(h+1))-mp.fsum(T[i][0]**2*(z[i]-z[h+1]) for i in range(h+2,n)))
        Y=mp.fsum(wd(hat[h],hat[j])**2/(z[h]-z[j]) for j in range(h))+mp.fsum(wd(hat[h],hat[i])**2/(z[i]-z[h]) for i in range(h+1,n)); put('(I)',Y-1/(4*B)-wd(Om,hat[h])**2)
        Y2=mp.fsum(wd(hat[h+1],hat[j])**2/(z[h+1]-z[j]) for j in range(h+1))+mp.fsum(wd(hat[h+1],hat[i])**2/(z[i]-z[h+1]) for i in range(h+2,n)); put("(I')",Y2-1/(4*A)-wd(Om,hat[h+1])**2)
        # radii of the non-collapsing circles at the two poles, from the horizon metric g(u,u)=-F_H(u,u)+F_H(xi,u)^2/F_H(xi,xi)  (ratio of residues)
        def pole_radius2(i,v):
            uu=[mp.mpf(0),-v[1]/dot(v,v),v[0]/dot(v,v)]            # |det(v,u)|=1
            num=laurent(lambda k:(lambda H:q(H,xi,uu)**2-q(H,uu,uu)*q(H,xi,xi))(adjinv(GG(k))),z[i],rad(i),(-3,-2,-1)); den=laurent(lambda k:q(adjinv(GG(k)),xi,xi),z[i],rad(i),(-3,-2,-1))
            put('horizon metric: simple poles',num[-3],num[-2],den[-3],den[-2]); return num[-1]/den[-1]
        RL2=pole_radius2(h,vm); RR2=pole_radius2(h+1,vp); put('R_-^2=4B q_-, R_+^2=4A q_+ (horizon metric)',RL2-4*B*qh,RR2-4*A*qp)
        put('R_-=2B kappa c_-, R_+=2A kappa c_+',mp.sqrt(RL2)-2*B*mp.sqrt(cm2/ik2),mp.sqrt(RR2)-2*A*mp.sqrt(cp2/ik2))
        res=dict(step1=ik2*mu2/(2*A*B),step2=p*mp.sqrt(qh*qp*4*A*B)/mu2)
    else:
        zt=z[h]; rd=rad(h); lm=laurent(lambda k:f(h,k),zt,rd,(-4,-3,-2)); lp=laurent(lambda k:f(h+2,k),zt,rd,(-4,-3,-2)); put('f_-, f_+ have double poles',lm[-4],lm[-3],lp[-4],lp[-3]); am=1/lm[-2]; ap=1/lp[-2]
        lf=laurent(F0,zt,rd,(-4,-3,-2)); lg=laurent(G0,zt,rd,(-4,-3,-2)); put('F0, F0^-1 have double poles',*lf[-4],*lf[-3],*lg[-4],*lg[-3]); a=lf[-2][0,0]; b=lg[-2][0,0]
        L0=laurent(GG,zt,rd,(-4,-3,-2,-1,0)); put('G regular at zeta',*L0[-4],*L0[-3],*L0[-2],*L0[-1]); g0=L0[0]; e['a,b,alpha>0']=mp.mpf(0) if min(a,b,am,ap)>0 else mp.mpf(1)
        put("G_zeta(dt,dt)=4b etc",q(g0,dt,dt)-4*b,q(g0,dtp,dtp)-4*a,q(g0,dt,dtp))
        gm=mul(g0,dtp); gp=mul(g0,dt); vmf=[mp.mpf(0)]+list(vm); vpf=[mp.mpf(0)]+list(vp); cvp=dot(chh,vpf); cvm=dot(chh,vmf); vt=[vpf[t]-cvp*xi[t] for t in range(3)]
        i1=max(range(3),key=lambda t:abs(vmf[t])); gmc=gm[i1]/vmf[i1]; i2=max(range(3),key=lambda t:abs(vt[t])); gpc=gp[i2]/vt[i2]
        put("G_zeta dt' || v_-, G_zeta dt || v_+ - chi(v_+)xi",*[gm[t]-gmc*vmf[t] for t in range(3)],*[gp[t]-gpc*vt[t] for t in range(3)]); put('g_-^2=a alpha_-, g_+^2=b alpha_+',gmc**2-a*am,gpc**2-b*ap); put('a=g_-chi(v_-)/4, b=-g_+chi(v_+)/4',a-gmc*cvm/4,b+gpc*cvp/4)
        L=[i for i in nodes if i<h]; U=[i for i in nodes if i>h+1]
        put('(M_d)',mu2**2-a-b-mp.fsum(S[j][0]**2*(zt-z[j]) for j in L)-mp.fsum(T[i][0]**2*(z[i]-zt) for i in U))
        for t in range(2): put('(V_d)',mu2*ax[t][0]-mp.fsum(S[j][0]*hat[j][t] for j in L)-mp.fsum(T[i][0]*hat[i][t] for i in U)+gmc*vm[t]/2-gpc*vp[t]/2)
        Y=mp.fsum(wd(vm,hat[j])**2/(zt-z[j]) for j in L)+mp.fsum(wd(vm,hat[i])**2/(z[i]-zt) for i in U)+ap*p*p/4; put('(I_d)',Y-wd(Om,vm)**2-1/(b*am))
        sh=rank1(lf[-2]); put('x^2F0 rank one, positive',sh[2],sh[0]-1); sh=sh[1]; m=len(L)+1; Rm=mp.matrix(m,m)
        for r in range(m):
            for t in range(m-1): Rm[r,t]=Tm[L[r],L[t]] if r<m-1 else dot(sh,T[L[t]])/(zt-z[L[t]])
            Rm[r,m-1]=mp.sqrt(2)*(S[L[r]][2] if r<m-1 else sh[2])
        put('c_-^2/alpha_-=det(R^)^2/2',cm2/am-mp.det(Rm)**2/2)
        u=[S[j][0] for j in L]+[sh[0]]; M=-Rm*Rm.T
        for r in range(m):
            for t in range(m): M[r,t]+=u[r]*u[t]/mu2+(1 if r==t and r<m-1 else 0)
        put('R^R^^t<=diag(1..1,0)+uu^t/mu^2',max(mp.mpf(0),-min(mp.eigsy(M,eigvals_only=True))))
        # residue sums and local lemma behind R^R^^t<=diag(1..1,0)+uu^t/mu^2, for a fixed generic coefficient vector c
        cc=[mp.mpf(3*r+2)/7*(-1)**r for r in range(m)]; SS=lambda k:[mp.fsum(cc[r]*S[L[r]][t]/(k-z[L[r]]) for r in range(m-1))+cc[m-1]*sh[t]/(k-zt) for t in range(3)]
        lc=laurent(lambda k:q(G0(k),SS(k),SS(k)),zt,rd,(-4,-3,-2,-1)); ld=laurent(lambda k:q(G0(k),dt,SS(k)),zt,rd,(-4,-3,-2,-1)); lb=laurent(lambda k:G0(k)[0,0],zt,rd,(-3,-2,-1)); P0=-lc[-1]; om0=ld[-1]; B1=-lb[-1]
        put('pole orders at zeta of S^tF0^-1S, dt^tF0^-1S',lc[-4],lc[-3],ld[-4],ld[-3]); cR=[mp.fsum(cc[r]*Rm[r,t] for r in range(m)) for t in range(m)]; th={i:dot(T[i],SS(z[i])) for i in U}
        put('|cR^|^2-sum c_j^2=P_0-sum theta^2',dot(cR,cR)-mp.fsum(cc[r]**2 for r in range(m-1))-P0+mp.fsum(th[i]**2 for i in U))
        put('c.u=omega_0+sum t^0 theta',dot(cc,u)-om0-mp.fsum(T[i][0]*th[i] for i in U)); put('mu^2=B_1-sum (t^0)^2',mu2-B1+mp.fsum(T[i][0]**2 for i in U))
        Pinv=lambda k:mul(adjinv(P(k)),SS(k)); lh=laurent(lambda k:mp.matrix(Pinv(k)),zt,rd,(-3,-2,-1,0)); h0=[lh[0][t] for t in range(3)]
        put('P^-1 S=h_-1 dt/x+h_0+O(x)',*lh[-3],*lh[-2],lh[-1][1],lh[-1][2]); put('local lemma omega_0^2-P_0B_1=G_zeta(dt,h_0)^2/4',om0**2-P0*B1-q(g0,dt,h0)**2/4)
        def axis_radius2(j,v):                                     # g(u,u) on the axis rod I_j next to the horizon, limit at zeta
            uu=[mp.mpf(0),-v[1]/dot(v,v),v[0]/dot(v,v)]
            def FF(k): Mi=adjinv(s.left(j-1,k)*XJ(j,k)) if j else I3; return Mi*F0(k)*Mi.T
            vv=[mp.mpf(0)]+list(v)
            num=laurent(lambda k:(lambda H:q(H,vv,uu)**2-q(H,uu,uu)*q(H,vv,vv))(FF(k)),zt,rd,(-4,-3,-2)); den=laurent(lambda k:q(FF(k),vv,vv),zt,rd,(-4,-3,-2)); return num[-2]/den[-2]
        def XJ(j,k):                                               # X_j(z_j,k)=-1+(2(k-z_j)+1) b v_j^t with b(v_j)=1
            vv=vfull[j]; nn=dot(vv,vv); return -I3+outer([(2*(k-z[j-1])+1)*a/nn for a in vv],vv)
        RL2=axis_radius2(h,vm); RR2=axis_radius2(h+2,vp); put('R_-^2=b alpha_-, R_+^2=a alpha_+ (axis metric)',RL2-b*am,RR2-a*ap)
        res=dict(step1L=2*mu2*cm2/(a*am),step1R=2*mu2*cp2/(b*ap),step2=p*mp.sqrt(am*ap*a*b)/(2*mu2))
    # --- sharper form (Appendix B): U = R^n with form sum sigma_i x_i y_i (degenerate horizon: the pair (h,h+1) is replaced by a null pair (p,q)), W = {s^, s'}^perp
    LL=[i for i in nodes if i<h]; RR=[i for i in nodes if i>h+1]; idx=LL+RR
    def corner_N2(which):            # -g(d_t,d_t) at the first/last node from the metric on the adjacent semi-infinite axis rod (ratio of residues)
        i=0 if which==0 else n-1; Fn=(F0 if which==0 else (lambda k: Cm*G0(k)*Cm)); v=2 if which==0 else 1
        nu=laurent(lambda k:Fn(k)[0,0]*Fn(k)[v,v]-Fn(k)[0,v]**2,z[i],rad(i),(-3,-2,-1)); de=laurent(lambda k:Fn(k)[v,v],z[i],rad(i),(-3,-2,-1)); put('corner: simple poles',nu[-3],nu[-2],de[-3],de[-2]); return nu[-1]/de[-1]
    dm=dp=mp.mpf(0); wdet=lambda a,b:abs(a[0]*b[1]-a[1]*b[0])
    if LL:
        N2=corner_N2(0); e['corner: d_t timelike']=mp.mpf(0) if N2>0 else mp.mpf(1); dm=wdet(allv[0],allv[1])*mp.sqrt(c2[1])*mp.sqrt(N2); put('2 t1_1^2 = p_1 c_1 N_1',2*T[0][1]**2-dm); put('2 s2_1^2 = p_1 c_1/N_1',2*S[0][2]**2-dm/N2)
    if RR:
        N2=corner_N2(1); e['corner: d_t timelike']=max(e.get('corner: d_t timelike',mp.mpf(0)),mp.mpf(0) if N2>0 else mp.mpf(1)); dp=wdet(allv[n-1],allv[n])*mp.sqrt(c2[n-1])*mp.sqrt(N2); put('2 s2_n^2 = p_n c_{n-1} N_n',2*S[n-1][2]**2-dp); put('2 t1_n^2 = p_n c_{n-1}/N_n',2*T[n-1][1]**2-dp/N2)
    if deg:
        lf=laurent(F0,z[h],rad(h),(-2,-1)); _,sz,_=rank1(lf[-2]); M1=lf[-1]; ia=max(range(3),key=lambda t:abs(sz[t]))       # M_{-1}=sz w^t+w sz^t
        w=[mp.mpf(0)]*3; w[ia]=M1[ia,ia]/(2*sz[ia])
        for t in range(3):
            if t!=ia: w[t]=(M1[ia,t]-w[ia]*sz[t])/sz[ia]
        put('residue of F0 at zeta = s w^t + w s^t',*[M1[r,t]-sz[r]*w[t]-w[r]*sz[t] for r in range(3) for t in range(3)])
        hpart=lambda u,du:[dot(sz,u),dot(w,u)+dot(sz,du)]; hform=lambda a,b:a[0]*b[1]+a[1]*b[0]
        colT={l:([Tm[i,l] for i in idx],hpart([a/(z[h]-z[l]) for a in T[l]],[-a/(z[h]-z[l])**2 for a in T[l]])) for l in LL}
        sh0=([S[i][0] for i in idx],[sz[0],w[0]]); sc0=([S[i][2] for i in idx],[sz[2],w[2]])
        form=lambda A,B:-dot(A[0],B[0])+hform(A[1],B[1])
    else:
        hform=lambda a,b:-a[0]*b[0]+a[1]*b[1]
        colT={l:([Tm[i,l] for i in idx],[Tm[h,l],Tm[h+1,l]]) for l in LL}; sh0=([S[i][0] for i in idx],[S[h][0],S[h+1][0]]); sc0=([S[i][2] for i in idx],[S[h][2],S[h+1][2]]); form=lambda A,B:-dot(A[0],B[0])+hform(A[1],B[1])
    for l in LL:
        put('<T_l,s0>=<T_l,s2>=0',form(colT[l],sh0),form(colT[l],sc0))
        for m in LL: put('<T_l,T_m>=-delta+2 t1 t1',form(colT[l],colT[m])+(1 if l==m else 0)-2*T[l][1]*T[m][1])
    put('<s0,s0>=mu^2, <s2,s2>=-1/2, <s0,s2>=0',form(sh0,sh0)-mu2,form(sc0,sc0)+mp.mpf(1)/2,form(sh0,sc0))
    unit={i:([mp.mpf(1) if m==i else mp.mpf(0) for m in idx],[mp.mpf(0),mp.mpf(0)]) for i in RR}
    vecs=[colT[l] for l in LL]+[unit[i] for i in RR]+[sh0,sc0]; MM=mp.matrix(len(vecs),len(vecs))
    for r,(a,b) in enumerate(vecs):
        for t,val in enumerate(list(a)+list(b)): MM[r,t]=val
    Dp2=mp.det(MM)**2*2/mu2                                                    # Delta'^2
    put("c_-c_+ 2mu^2 = Delta'^2 R_-R_+",mp.sqrt(cm2*cp2)*2*mu2-Dp2*mp.sqrt(RL2*RR2))
    sL=1-2*mp.fsum(T[l][1]**2 for l in LL); sR=1-2*mp.fsum(S[i][2]**2 for i in RR)
    e["0<Delta'^2<=(1-2|t1_L|^2)(1-2|s2_R|^2)<=(1-dm)(1-dp)"]=mp.mpf(0) if 0<Dp2<=sL*sR*(1+mp.mpf(10)**-60) and 0<sL<=(1-dm)*(1+mp.mpf(10)**-60) and 0<sR<=(1-dp)*(1+mp.mpf(10)**-60) else mp.mpf(1)
    if len(idx)==1: put("one extra node: Delta'^2=(1-dm)(1-dp)",Dp2-(1-dm)*(1-dp))
    e["(c'): p c_-c_+<=(1-dm)(1-dp)"]=mp.mpf(0) if p*mp.sqrt(cm2*cp2)<=(1-dm)*(1-dp)*(1+mp.mpf(10)**-60) else mp.mpf(1)
    res['(1-dm)(1-dp)']=(1-dm)*(1-dp); res['Dp2']=Dp2
    res['final']=p*mp.sqrt(cm2*cp2)
    return e,res,p
CASES=[ # (left integers, right integers, rod lengths, chi)   -> chains of axis rods, see axis_solver.py
 ([],[],[1.],[.7,-.4]),([],[2],[1.,.7],[.5,.3]),([],[3],[.4,1.3],[-1.1,.8]),([1],[],[.6,1.],[.3,.9]),([],[2,3],[1.,.7,.9],[.5,.3]),([],[0,2],[1.,.6,1.2],[.9,-.5]),
 ([2],[3],[.6,1.,.9],[.5,-.3]),([-2],[-1],[.163,.077,18.423],[11.305,10.64]),([2],[1],[17.968,.06,.063],[-13.88,7.497]),([1,2],[3],[.6,.8,1.,.9],[.5,-.3]),([-1],[2,2],[.5,1.1,.4,.9],[-.8,.6]),([1,2],[3,1],[.6,.8,1.,.9,.5],[.5,-.3])]
if __name__=='__main__':
    ctl=len(sys.argv)>1 and sys.argv[1]=='control'          # negative control: Omega_1 shifted by 1e-20, i.e. NOT a solution; the identities must fail
    grp=0 if ctl else int(sys.argv[1]) if len(sys.argv)>1 else None; worst=mp.mpf(0); tot=nb=0
    for num,(bs,as_,l,chi) in enumerate(CASES):
        if grp is not None and num%6!=grp: continue
        for deg in (False,True):
            if deg and len(l)==1: continue            # one node only: extremal Myers-Perry is treated in check_exact_metrics.py
            r=solve_degenerate(bs,as_,l,chi) if deg else solve(bs,as_,l,chi)
            if r is None: print('no double precision seed',bs,as_,deg); continue
            ll=list(l); 
            if deg: ll[len(bs)]=0
            s=Sol(r['x'],ll,chi,r['V'],len(bs)); rs=s.refine()
            if ctl: s.x[0]+=mp.mpf(10)**(-20); s.set(s.x); rs=max(abs(t) for t in s.resid())
            e,res,p=check(s,deg)
            bad={k:mp.nstr(v,3) for k,v in e.items() if abs(v)>TOL}; w=max(abs(v) for v in e.values()); worst=max(worst,w); tot+=len(e); nb+=len(bad)
            print(('degenerate   ' if deg else 'nondegenerate'),'left',bs,'right',as_,'p=%d'%int(mp.nint(p)),'| symmetry residual',mp.nstr(rs,2),'| %d checks, worst error'%len(e),mp.nstr(w,2),'|',{k:mp.nstr(v,12) for k,v in res.items()},'| FAILED: %s'%bad if bad else '| all pass',flush=True)
    print('group',grp,'checks',tot,'failed',nb,'worst error',mp.nstr(worst,3))
