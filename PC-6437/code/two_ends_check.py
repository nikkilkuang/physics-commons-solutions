#!/usr/bin/env python3
"""Checks for Theorem 6 (b),(c), Section 4.11 (bodies with two ends). Not a part of the proof.
usage: python3 two_ends_check.py [A] [B] [C] [D] [E]   (default: all parts; they can also be run at the same time)
A: slow tubes (Lemma 4.12).  B: the wall of the tube of a round end, formula (4.9).  C: formula (4.10j).
D: the function f_1 near the gate, comparisons (1)-(3).  E: the tube of an arm, the function f_5, comparisons (7).
"""
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
ok=True
def check(name,cond,info=''):
    global ok; ok&=bool(cond); print(('PASS ' if cond else 'FAIL ')+name+('  '+info if info else ''),flush=True)

# ---------- part A : level sets of the function c in a slow tube, by the first variation of area on a triangulated leaf
def part_A(nphi=180,nr=26,ns=40,delta=0.30,delta1=0.05):
    ph=2*np.pi*np.arange(nphi)/nphi
    # discs O^theta: from an ellipse to the same ellipse turned by 90 degrees and slightly enlarged (neither fits into the other one)
    def h12(p): return np.sqrt(1.3**2*np.cos(p)**2+0.75**2*np.sin(p)**2), 1.12*np.sqrt(0.75**2*np.cos(p)**2+1.3**2*np.sin(p)**2)
    K=np.fft.fftfreq(nphi,1/nphi)
    D=lambda f: np.real(np.fft.ifft(1j*K*np.fft.fft(f)))
    def area(h): return .5*np.sum(h*(h+D(D(h))))*2*np.pi/nphi
    h1,h2=h12(ph); A1,A2=area(h1),area(h2)
    def fam(th):                       # support function for theta in [1/3,2/3] region: simple smooth family, sigma = smoothstep, prescribed area
        s=np.clip((th-0.25)/0.5,0,1); s=s*s*(3-2*s); hs=(1-s)*h1+s*h2; a=A1+(A2-A1)*th
        return np.sqrt(a/area(hs))*hs
    th0=0.45; e=1e-4
    dh=lambda th:(fam(th+e)-fam(th-e))/(2*e)
    v=dh(th0); check('A0 the normal velocity v changes sign (not nested)',v.min()<-0.2 and v.max()>0.2,'min v %.3f max v %.3f'%(v.min(),v.max()))
    # edge profile: half circle, theta(s)=pi s/delta
    rho=lambda s: delta/np.pi*np.sin(np.pi*s/delta); zz=lambda s: delta/np.pi*(1-np.cos(np.pi*s/delta)); z1=2*delta/np.pi
    # labels p=(phi_j, k): k=0..nr-1 lower face (radius fraction), then edge s_0..s_ns, then upper face
    # upper face T: z=0 (s=0), lower face T': z=-z1 (s=delta)
    fr=np.sqrt(np.linspace(0,1,nr+1))[1:-1]; fr=np.linspace(0,1,nr+1)[1:-1]
    rows=[('T',f) for f in fr]+[('E',s) for s in np.linspace(0,delta,ns+1)]+[("T'",f) for f in fr[::-1]]
    nrow=len(rows)
    n=np.stack([np.cos(ph),np.sin(ph)]); nt=np.stack([-np.sin(ph),np.cos(ph)])
    def pos(t,al):                     # t: array (nrow,nphi) heights, plus centres handled separately; returns X (nrow,nphi,4)
        X=np.zeros((nrow,nphi,4)); X[:,:,3]=t
        for i,(kind,val) in enumerate(rows):
            r=delta1+(rho(val) if kind=='E' else 0.0)
            tt=t[i].copy()
            for it in range(6):        # height t' on the wall of T_0 with t'+r*n_t = t
                H,DH,V=interp(al*tt); q=np.sqrt(1+al**2*V**2); tt=t[i]+r*al*V/q
            H,DH,V=interp(al*tt); q=np.sqrt(1+al**2*V**2)
            x=(H+r/q)*n+DH*nt
            f=val if kind!='E' else 1.0
            X[i,:,0]=f*x[0]; X[i,:,1]=f*x[1]; X[i,:,2]=-zz(val) if kind=='E' else (0.0 if kind=='T' else -z1)
        return X
    # third order Taylor interpolation of the family near th0
    ee=2e-3; F=[fam(th0+k*ee) for k in (-2,-1,0,1,2)]
    c0=F[2]; c1=(F[0]-8*F[1]+8*F[3]-F[4])/(12*ee); c2=(-F[0]+16*F[1]-30*F[2]+16*F[3]-F[4])/(12*ee**2)/2; c3=(-F[0]+2*F[1]-2*F[3]+F[4])/(2*ee**3)/6
    Dc=[D(c) for c in (c0,c1,c2,c3)]
    def interp(dth): return c0+c1*dth+c2*dth**2+c3*dth**3, Dc[0]+Dc[1]*dth+Dc[2]*dth**2+Dc[3]*dth**3, c1+2*c2*dth+3*c3*dth**2
    # triangulation
    idx=lambda i,j:i*nphi+j%nphi
    nv=nrow*nphi+2; tri=[]
    for i in range(nrow-1):
        for j in range(nphi):
            a,b,c,d=idx(i,j),idx(i,j+1),idx(i+1,j),idx(i+1,j+1)
            tri+= [(a,b,d),(a,d,c)] if (i+j)%2 else [(a,b,c),(b,d,c)]
    for j in range(nphi): tri+=[(nv-2,idx(0,j),idx(0,j+1)),(nv-1,idx(nrow-1,j),idx(nrow-1,j+1))]
    tri=np.array(tri)
    def full(X,tc): 
        Y=np.zeros((nv,4)); Y[:-2]=X.reshape(-1,4); Y[-2]=[0,0,0,tc[0]]; Y[-1]=[0,0,-z1,tc[1]]; return Y
    def grad_area(Y):                  # gradient of the area of the triangulated surface in R^4
        a,b,c=Y[tri[:,0]],Y[tri[:,1]],Y[tri[:,2]]; u=b-a; w=c-a
        uu=(u*u).sum(1);ww=(w*w).sum(1);uw=(u*w).sum(1); Ar=.5*np.sqrt(uu*ww-uw**2)
        gu=(ww[:,None]*u-uw[:,None]*w)/(4*Ar[:,None]); gw=(uu[:,None]*w-uw[:,None]*u)/(4*Ar[:,None])
        G=np.zeros_like(Y)
        for k in range(4):
            G[:,k]=np.bincount(tri[:,1],gu[:,k],nv)+np.bincount(tri[:,2],gw[:,k],nv)-np.bincount(tri[:,0],gu[:,k]+gw[:,k],nv)
        M=np.bincount(tri.ravel(),np.repeat(Ar/3,3),nv); return G,M,Ar.sum()
    # Sigma_theta0 : alpha=0 geometry
    Y0=full(pos(np.zeros((nrow,nphi)),0.0),(0,0)); G0,M,A0=grad_area(Y0)
    a,b,c=(Y0[tri[:,k]] for k in range(3)); 
    # stiffness matrix
    I=[];J=[];Vv=[]
    e1=c-b;e2=a-c;e3=b-a; uu=(e3*e3).sum(1);ww=(e2*e2).sum(1);uw=-(e3*e2).sum(1); Ar=.5*np.sqrt(uu*ww-uw**2)
    E_=[e1,e2,e3]
    for r in range(3):
        for q in range(3): I.append(tri[:,r]);J.append(tri[:,q]);Vv.append((E_[r]*E_[q]).sum(1)/(4*Ar))
    S=sp.csr_matrix((np.concatenate(Vv),(np.concatenate(I),np.concatenate(J))),shape=(nv,nv))
    # P_theta = v sin(vartheta) tr A : by the formula in the text
    Pv=np.zeros(nv)
    kap=1/(c0+D(D(c0)))                # curvature of dO at the point with normal angle phi
    for i,(kind,val) in enumerate(rows):
        if kind=='E':
            r=delta1+rho(val); st=np.sin(np.pi*val/delta); ks=kap/(1+r*kap)
            Pv[i*nphi:(i+1)*nphi]=c1*st*(np.pi/delta+ks*st)
    # exact integral of P against the formula 2|O|'+(2 delta1+delta)|dO|'
    sg=(np.arange(4000)+.5)/4000*delta; tot=0
    R=1/kap
    for s_ in sg[::10]:
        r=delta1+rho(s_); st=np.sin(np.pi*s_/delta); ks=1/(R+r); tot+=np.sum(c1*st*(np.pi/delta+ks*st)*(R+r))*2*np.pi/nphi*(delta/400)
    dA=(area(fam(th0+e))-area(fam(th0-e)))/(2*e); dl=np.sum(c1)*2*np.pi/nphi
    check("A1 int P = 2|O|'+(2 delta_1+delta)|dO|'",abs(tot-(2*dA+(2*delta1+delta)*dl))<2e-4*abs(tot),'%.6f %.6f'%(tot,2*dA+(2*delta1+delta)*dl))
    avg=tot/(2*(area(c0+delta1))+np.sum([np.sum(R+delta1+rho(s_)) for s_ in sg[::10]])*2*np.pi/nphi*(delta/400))
    rhs=M*(avg-Pv); rhs-=M*rhs.sum()/M.sum()
    Sx=S.tolil(); Sx[0,:]=0; Sx[0,0]=1; rr=-rhs.copy(); rr[0]=0     # Laplace w = f  <=> -S w = M f
    w=spl.spsolve(Sx.tocsc(),rr); w-=(M*w).sum()/M.sum()
    print('   avg P = %.4f, range of P: %.3f .. %.3f, range of w: %.3f .. %.3f'%(avg,Pv.min(),Pv.max(),w.min(),w.max()))
    # leaves: t = -alpha w ; compare the first variation of area with alpha*avg P ; without the correction w: alpha*P (changes sign)
    for al in (0.02,0.005):
        res=[]
        for ww_ in (0*w,w):
            t=-al*ww_; T=t[:-2].reshape(nrow,nphi); et=1e-3
            Y=full(pos(T,al),t[-2:]); Yp=full(pos(T+et,al),t[-2:]+et); Ym=full(pos(T-et,al),t[-2:]-et)
            G,M_,_=grad_area(Y); g=(G*(Yp-Ym)/(2*et)).sum(1)/M_/al
            res.append(g)
        # weak form: average over patches of vertices to reduce the discretisation error of single vertices
        def patch(g):
            Gm=(g*M)[:-2].reshape(nrow,nphi); Mm=M[:-2].reshape(nrow,nphi); b1,b2=4,6; r_=nrow//b1*b1
            return Gm[:r_].reshape(r_//b1,b1,nphi//b2,b2).sum((1,3))/Mm[:r_].reshape(r_//b1,b1,nphi//b2,b2).sum((1,3))
        p0,p1=patch(res[0]),patch(res[1])
        check('A2 leaves of c are mean convex, alpha=%g'%al,p1.min()>0 and abs(p1-avg).max()<0.35*avg+20*al,'H/alpha in [%.3f,%.3f], avg P %.3f; for the leaves of t: [%.3f,%.3f]'%(p1.min(),p1.max(),avg,p0.min(),p0.max()))


# ---------- second order jets in m variables (value, gradient, Hessian), vectorised
class J:
    def __init__(s,v,g,h): s.v,s.g,s.h=v,g,h
    @staticmethod
    def var(vals):
        m=len(vals); vals=[np.asarray(x,float) for x in vals]; sh=np.broadcast(*vals).shape; out=[]
        for i in range(m):
            g=np.zeros((m,)+sh); g[i]=1; out.append(J(np.broadcast_to(vals[i],sh).copy(),g,np.zeros((m,m)+sh)))
        return out
    def _c(s,o): return o if isinstance(o,J) else J(np.broadcast_to(np.asarray(o,float),s.v.shape).copy(),0*s.g,0*s.h)
    def __add__(s,o): o=s._c(o); return J(s.v+o.v,s.g+o.g,s.h+o.h)
    __radd__=__add__
    def __neg__(s): return J(-s.v,-s.g,-s.h)
    def __sub__(s,o): return s+(-s._c(o))
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        o=s._c(o); return J(s.v*o.v,s.v*o.g+o.v*s.g,s.v*o.h+o.v*s.h+s.g[:,None]*o.g[None]+o.g[:,None]*s.g[None])
    __rmul__=__mul__
    def f(s,a,b,c): return J(a,b*s.g,b*s.h+c*s.g[:,None]*s.g[None])       # composition with a function with derivatives a,b,c
    def __truediv__(s,o): o=s._c(o); return s*o.f(1/o.v,-1/o.v**2,2/o.v**3)
    def __rtruediv__(s,o): return s._c(o)/s
    def sqrt(s): r=np.sqrt(s.v); return s.f(r,.5/r,-.25/r**3)
    def sin(s): return s.f(np.sin(s.v),np.cos(s.v),-np.sin(s.v))
    def cos(s): return s.f(np.cos(s.v),-np.sin(s.v),-np.cos(s.v))
    def exp(s): e=np.exp(s.v); return s.f(e,e,e)
    def log(s): return s.f(np.log(s.v),1/s.v,-1/s.v**2)
def step(y):                             # smooth step 0 -> 1 on [0,1], jets
    v=np.clip(y.v,1e-3,1-1e-3); y=J(v,y.g*((y.v>1e-3)&(y.v<1-1e-3)),y.h*((y.v>1e-3)&(y.v<1-1e-3)))
    a=(-1/y).exp(); b=(-1/(1-y)).exp(); return a/(a+b)
def ubar(u,u1,N): return u*step((u/u1).log()/N+1)          # u mu(u), mu = 0 for u<exp(-N)u1, 1 for u>u1
def mean_curv_R3(X,sgn):                 # X = 3 jets in 2 variables; mean curvature with respect to the normal sgn*(X_1 x X_2)
    G=np.stack([x.g for x in X]); H=np.stack([x.h for x in X]); a,b=G[:,0],G[:,1]
    n=np.cross(a,b,axis=0); n=sgn*n/np.sqrt((n*n).sum(0))
    E,F_,Gg=(a*a).sum(0),(a*b).sum(0),(b*b).sum(0); L=-(H[:,0,0]*n).sum(0);M=-(H[:,0,1]*n).sum(0);Nn=-(H[:,1,1]*n).sum(0)
    return (L*Gg-2*M*F_+Nn*E)/(E*Gg-F_**2), n
# ---------- part B : the wall a = A(q, u mu(u)) near a contact curve with non-constant height s(q), in a curved tube
OA,OB=1.0,0.8                            # O = ellipse with these semi-axes, outer normal n
KV=np.array([0.30,-0.12])                # curvature vector k of the tube (constant): the axis is an arc of a circle
def tube(q,t,x1,x2):                     # Psi(x,t) = c(t)+x_1 X_1+x_2 X_2 for constant k, exact
    kk=np.hypot(*KV); e1=KV/kk; y1=x1*e1[0]+x2*e1[1]; y2=x2*e1[0]-x1*e1[1]      # y1 along k
    th=t*kk; r=1/kk-y1
    return [r*th.cos(),r*th.sin(),y2]
def bdO(q): 
    c,s=q.cos(),q.sin(); w=(c*c*OB**2+s*s*OA**2).sqrt(); return OA*c,OB*s,OB*c/w,OA*s/w
def sfun(q): return 1.5+0.35*q.cos()+0.15*(2*q).sin()
def Afun(q,u): return u*u*(0.45+0.2*(3*q).cos())*(1+0.5*u+0.2*u*(q.sin()))
def part_B():
    q=np.linspace(0,2*np.pi,181)[:-1]
    # (4.4): kappa_O*(1-k.x)-k.n > 0
    qq,=J.var([q]); x1,x2,n1,n2=bdO(qq); kap=OA*OB/(OA**2*np.sin(q)**2+OB**2*np.cos(q)**2)**1.5
    c4=(kap-(KV[0]*n1.v+KV[1]*n2.v)/(1-KV[0]*x1.v-KV[1]*x2.v)).min(); check('B0 (4.4) holds for the example',c4>0,'min(kappa_O-k.n/l) = %.3f'%c4)
    body=[]; 
    for N in (3,10,40):
        out=[]
        for u1 in (0.3,0.1,0.03,0.01):
            u=u1*np.exp(-np.concatenate([np.linspace(0,1,400)*N*1.02,-np.linspace(0.001,0.3,20)])); Q,U=np.meshgrid(q,u)
            jq,ju=J.var([Q,U]); 
            def wall(ub):
                a=Afun(jq,ub); x1,x2,n1,n2=bdO(jq); return tube(jq,sfun(jq)-ju,x1-a*n1,x2-a*n2),a
            ub=ubar(ju,u1,N); X,a=wall(ub); H,nn=mean_curv_R3(X,-1.0)
            X0,_=wall(ju); H0,nn0=mean_curv_R3(X0,-1.0)
            # orientation: outer normal has positive product with n(q) direction
            dist=np.abs(Afun(jq,ju).v-a.v).max(); ang=np.abs(nn-nn0).max(); dA=(ub.g[1]).min()
            out.append((H.min(),dist/u1**2,ang/u1,dA)); body.append(H0.min())
        print('   N=%3d: min H of the wall for u_1=0.3,0.1,0.03,0.01: '%N+' '.join('%.3f'%o[0] for o in out)+' | shell/u_1^2 '+' '.join('%.2f'%o[1] for o in out)+' | angle/u_1 '+' '.join('%.2f'%o[2] for o in out))
        if N==40:
            check('B1 the wall is mean convex for large N and small u_1',min(o[0] for o in out[1:])>0.5*c4,'compare min(kappa_O-k.n/l)=%.3f'%c4)
            check('B2 shell <= C u_1^2, angle <= C u_1, sections monotone',max(o[1] for o in out)<2 and max(o[2] for o in out)<4 and min(o[3] for o in out)>=-1e-12)
    print('   min H of the body near the contact curve: %.3f'%min(body))
    # formula (4.9) with a random small wall function
    rng=np.random.default_rng(1); Q=rng.uniform(0,2*np.pi,2000); T=rng.uniform(0,1,2000); jq,jt=J.var([Q,T]); x1,x2,n1,n2=bdO(jq); res=[]
    sp_=np.sqrt(OA**2*np.sin(Q)**2+OB**2*np.cos(Q)**2)       # |d(bdO)/dq| : q is not the arc length here
    kp=OA*OB/sp_**3; l=1-KV[0]*x1.v-KV[1]*x2.v
    for e in (1e-2,1e-3):
        # small function with second derivatives of size 1:  e^2 * cos(q/e...)
        a=(e*e)*((jq*(1/e)).sin()*0.4+(jt*(1/e)+jq).cos()*0.5); X=tube(jq,jt,x1-a*n1,x2-a*n2); H,_=mean_curv_R3(X,1.0)
        dsp=(OA**2-OB**2)*np.sin(Q)*np.cos(Q)/sp_
        aqq=(a.h[0,0]-a.g[0]*dsp/sp_)/sp_**2
        res.append(np.abs(H-(kp-(KV[0]*n1.v+KV[1]*n2.v)/l+aqq+a.h[1,1]/l**2)).max())
    check('B3 formula (4.9)',res[0]<0.2 and res[1]<0.15*res[0],'errors %.1e %.1e for walls with |a|+|da|~e, |D^2a|~1, e=1e-2,1e-3'%tuple(res))


# ---------- part C : formula (4.10j) for tr_Pi Hess f_1 on the edge, on T' and on T, against a direct computation on N_0 in R^4
def part_C():
    rng=np.random.default_rng(5); worst=0; npos=0
    for trial in range(300):
        face=trial%3                     # 0: edge, 1: T', 2: T
        k1,k2,k12=rng.uniform(-.8,1.5,3); c3=rng.uniform(-.5,.5,4)
        y0=rng.uniform(-.3,.3,2); y1,y2,s=J.var([np.array(y0[0]),np.array(y0[1]),np.array(0.0)])
        f=-.5*(k1*y1*y1+2*k12*.3*y1*y2+k2*y2*y2)+c3[0]*y1*y1*y1+c3[1]*y1*y1*y2+c3[2]*y1*y2*y2+c3[3]*y2*y2*y2
        f1=-(k1*y1+.3*k12*y2)+3*c3[0]*y1*y1+2*c3[1]*y1*y2+c3[2]*y2*y2; f2=-(.3*k12*y1+k2*y2)+c3[1]*y1*y1+2*c3[2]*y1*y2+3*c3[3]*y2*y2
        W=(1+f1*f1+f2*f2).sqrt(); n=[-f1/W,-f2/W,1/W]
        if face==0: th,dth,r0=rng.uniform(0,np.pi),rng.uniform(1,30),rng.uniform(0,.1)
        elif face==1: th,dth,r0=np.pi,0.0,-rng.uniform(0,.2)      # T': position q-d n, b=-d, moving with s inwards
        else: th,dth,r0=0.0,0.0,-rng.uniform(0,.1)                # T : q-d n, b=delta+d
        # X = (S+rho n, -z), rho'=cos th, z'=sin th
        rho=s.f(np.array(r0),np.cos(th),-np.sin(th)*dth); z=s.f(np.array(0.),np.sin(th),np.cos(th)*dth)
        X=[y1+rho*n[0],y2+rho*n[1],f+rho*n[2],-z]
        cc=rng.uniform(-1,1,(3,));Q=rng.uniform(-1,1,(3,3));Q=Q+Q.T
        ph=sum(cc[a]*X[a] for a in range(3))+sum(.5*Q[a,b]*X[a]*X[b] for a in range(3) for b in range(3))
        eps,Z1,Z2=rng.uniform(.01,.3),rng.uniform(1,2),rng.uniform(0,50)
        b=-s; F=b.f(np.array(.0),Z1,Z2)+eps*ph                    # b decreases with s: b = const - s
        G=np.stack([x.g for x in X]); H=np.stack([x.h for x in X]); g=np.einsum('ai,aj->ij',G,G); gi=np.linalg.inv(g)
        Gam=np.einsum('kl,aij,al->kij',gi,H,G); HF=F.h-np.einsum('kij,k->ij',Gam,F.g); gr=gi@F.g
        direct=np.einsum('ij,ij',gi,HF)-gr@HF@gr/(F.g@gr)
        # right-hand side of the formula
        N=np.array([float(x.v) for x in n]); Sy=np.array([[1,0,float(f1.v)],[0,1,float(f2.v)]]); dn=np.stack([x.g[:2] for x in n],1)   # rows: d/dy_i n
        E,_=np.linalg.qr(Sy.T); co=np.linalg.solve(Sy@E,np.eye(2)).T     # E_i = sum co_ij S_j
        co=np.linalg.inv(Sy@E).T; S=np.array([[ (co.T[i]@dn)@E[:,j] for j in range(2)] for i in range(2)])
        S=.5*(S+S.T); I2=np.eye(2); Sr=S@np.linalg.inv(I2+r0*S)           # shape operator of the parallel surface at distance r0
        Sb=-np.cos(th)*Sr
        x0=np.array([float(x.v) for x in X[:3]]); gphi=cc+Q@x0; gT=E.T@gphi; p=eps*np.linalg.norm(gT); v=gT/np.linalg.norm(gT); vp=np.array([-v[1],v[0]])
        dphib=-(np.cos(th)*(gphi@N)); Y=Z1+eps*dphib                       # d xi(d_b) = -cos(th) n
        den=Y*Y+p*p; e2=(Y*v/np.sqrt(den),-p/np.sqrt(den))                 # second basis vector = (tangential part, b part)
        dxi1=E@vp; dxi2=E@e2[0]-np.cos(th)*N*e2[1]
        A=lambda tang,bb: np.sin(th)*(tang@Sr@tang)+dth*bb*bb
        trA=A(vp,0)+A(e2[0],e2[1]); nu=np.sin(th)*(gphi@N)
        rhs=Z1*(np.trace(Sb)-p*p*(v@Sb@v)/den)+Z2*p*p/den+eps*(dxi1@Q@dxi1+dxi2@Q@dxi2)-eps*nu*trA
        worst=max(worst,abs(direct-rhs)/(1+abs(direct)))
    check("C1 formula (4.10j) on the edge, on T' and on T (300 random cases)",worst<1e-9,'max relative error %.1e'%worst)


# ---------- part D : f_1 near the gate for the contact curve of part B, with explicit parameters: (4.10c), property (P), the comparisons (1)-(3)
def surf(q,u,wallfun):                   # wall {a=wallfun(q,u)} as jets in (q,u); returns X, outer unit normal, shape operator in an orthonormal basis E
    jq,ju=J.var([q,u]); a=wallfun(jq,ju); x1,x2,n1,n2=bdO(jq); X=tube(jq,sfun(jq)-ju,x1-a*n1,x2-a*n2)
    V=np.stack([x.v for x in X]);G=np.stack([x.g for x in X]);H=np.stack([x.h for x in X]); a_,b_=G[:,0],G[:,1]
    n=-np.cross(a_,b_,axis=0); n/=np.sqrt((n*n).sum(0))
    E1=a_/np.sqrt((a_*a_).sum(0)); E2=np.cross(n,E1,axis=0)
    c=np.stack([[ (a_*E1).sum(0),(a_*E2).sum(0)],[(b_*E1).sum(0),(b_*E2).sum(0)]])            # X_i = sum c_ij E_j
    II=-np.einsum('aijm,am->ijm',H,n); ci=np.moveaxis(np.linalg.inv(np.moveaxis(c,-1,0)),0,-1)
    S=np.einsum('ikm,klm,jlm->ijm',ci,II,ci); return V,n,np.stack([E1,E2]),S,G,H
def phihat(y,q0,u0):                     # phi o pi_B + rho_B with phi = u, by Newton's method for the nearest point of dB = {a=A(q,u)}
    q,u=q0.copy(),u0.copy()
    for it in range(12):
        V,n,E,S,G,H=surf(q,u,Afun); r=V-y; F=np.einsum('am,aim->im',r,G); DF=np.einsum('aim,ajm->ijm',G,G)+np.einsum('am,aijm->ijm',r,H)
        d=np.linalg.solve(np.moveaxis(DF,-1,0),np.moveaxis(F,-1,0)[...,None])[...,0]; q-=d[:,0]; u-=d[:,1]
    V,n,E,S,G,H=surf(q,u,Afun); return u-((y-V)*n).sum(0),q,u
def part_D(eps=0.03,u1=1e-4,C4=200.):
    de=de1=1e-8; e1=u1**3; Ke=C4/eps**2; Nn=10
    def wallfun(jq,ju):
        x=J(np.where(ju.v>0,ju.v,1.0),ju.g*(ju.v>0),ju.h*(ju.v>0)); ub=ubar(x,u1,Nn); a=Afun(jq,ub); m=(ju.v>0)
        c=step(ju/u1); c=J(np.where(ju.v<=0,0,np.where(ju.v>=u1,1,c.v)),c.g,c.h)
        return J(np.where(m,a.v,0),a.g*m,a.h*m)-e1*(1-c)
    rng=np.random.default_rng(3); n0=1500
    q=rng.uniform(0,2*np.pi,n0); u=np.concatenate([rng.uniform(-u1,-.75*u1,n0//5),rng.uniform(-.75*u1,-.125*u1,n0//5),rng.uniform(-.125*u1,1.2*u1,n0//5),u1*np.exp(-rng.uniform(0,Nn,n0//5)),10**rng.uniform(-4,-0.7,n0//5)])
    V,n,E,S,_,_=surf(q,u,wallfun); trS=S[0,0]+S[1,1]; print('   tr S on the wall: min %.3f, |S| <= %.2f'%(trS.min(),np.abs(S).max()))
    d1=0.05; hh=4e-3; st=[-2,-1,1,2]; w1=np.array([1,-8,8,-1])/12/hh
    # samples of b : T' collar, T' near the edge, edge (three parts of the profile), shell
    res={'c1':[], 'c2':[], 'P':[], '1':[], '2':[], '3':[]}
    def Zf(b):                          # Z''=K*smoothstep((b+de)/de)
        x=np.clip((b+de)/de,0,1); I1=x**3-x**4/2; I2=x**4/4-x**5/10; bp=np.maximum(b,0)
        return b+Ke*de**2*I2+np.where(b>0,Ke*de*.5*bp+Ke*bp**2/2,0), 1+Ke*de*I1+Ke*bp, Ke*(3*x**2-2*x**3)
    C0=50.
    for kind in ['c0','c1','c2','n','e1','e2','e3','s']:
        if kind[0]=='c': d=np.full(n0,{'c0':.9,'c1':.55,'c2':.05}[kind]*d1); b=-d; r=de1-d; sth,cth,dth=0*d,-1+0*d,0*d
        elif kind=='n': d=rng.uniform(0,2*de,n0); b=-d; r=de1-d; sth,cth,dth=0*d,-1+0*d,0*d
        elif kind=='e1': s=rng.uniform(0,.5*de,n0); b=de-s; r=de1+s; sth,cth,dth=0*s,1+0*s,0*s
        elif kind=='e3': s=rng.uniform(.5*de,de,n0); b=de-s; r=de1+(de-s); sth,cth,dth=0*s,-1+0*s,0*s
        elif kind=='e2':                # the turning part of the profile of Lemma 4.9 : y in (-12,12), s ~ delta/2
            y=rng.uniform(-12,12,n0); sig=y*de**2/8; s=de/2+sig; b=de-s; r=de1+de/2+0*s; sth=1/np.cosh(y); cth=-np.tanh(y); dth=(C0+1/s**2+1/(de-s)**2)*sth
        else:
            # shell: from the wall T inwards to dB ; depth of dB below the wall along n (approximately): distance
            ph0,_,_=phihat(V,q,u); y=V; _,qq,uu=phihat(V,q,u); dist=np.sqrt(((surf(qq,uu,Afun)[0]-V)**2).sum(0)); d=rng.uniform(0,1,n0)*(dist+de1); b=de+d; r=de1-d; sth,cth,dth=0*d,1+0*d,0*d
        y=V+r*n; f0,_,_=phihat(y,q,u)
        # gradient and Hessian of phi^ by fourth order differences
        gr=np.zeros((3,n0)); Hs=np.zeros((3,3,n0)); cache={}
        for a in range(3):
            for k,wk in zip(st,w1): z=y.copy(); z[a]+=k*hh; cache[a,k]=phihat(z,q,u)[0]; gr[a]+=wk*cache[a,k]
            Hs[a,a]=(-cache[a,-2]+16*cache[a,-1]-30*f0+16*cache[a,1]-cache[a,2])/12/hh**2
        for a in range(3):
            for c in range(a):
                acc=0
                for k in (1,-1):
                    for l in (1,-1): z=y.copy(); z[a]+=k*hh; z[c]+=l*hh; acc=acc+k*l*phihat(z,q,u)[0]
                Hs[a,c]=Hs[c,a]=acc/4/hh**2
        gn=(gr*n).sum(0); gT=np.einsum('iam,am->im',E,gr); res['c1'].append(gn.max()); res['c2'].append(np.sqrt((gT**2).sum(0)).min())
        Z,Z1,Z2=Zf(b); f1=Z+eps*(f0+u1/2)
        I=np.eye(2)[:,:,None]; Sr=np.moveaxis(np.moveaxis(S,-1,0)@np.linalg.inv(np.moveaxis(I+r*S,-1,0)),0,-1); Sb=-cth*Sr
        pp=eps*np.sqrt((gT**2).sum(0)); v=gT/np.sqrt((gT**2).sum(0)); vp=np.stack([-v[1],v[0]]); Y=Z1-eps*cth*gn; den=Y**2+pp**2
        t2=Y*v/np.sqrt(den); b2=-pp/np.sqrt(den); X1=np.einsum('iam,im->am',E,vp); X2=np.einsum('iam,im->am',E,t2)-cth*b2*n
        qf=lambda M,a: np.einsum('ijm,im,jm->m',M,a,a)
        trA=sth*(qf(Sr,vp)+qf(Sr,t2))+dth*b2**2
        tr=Z1*(Sb[0,0]+Sb[1,1]-pp**2*qf(Sb,v)/den)+Z2*pp**2/den+eps*(qf(Hs,X1)+qf(Hs,X2))-eps*sth*gn*trA
        res['P'].append((kind,tr.min())); lam=eps*u1/16
        m=(b>=-de)&(u>=-u1/8); res['1'].append((f1[m]-eps*u1/8).min() if m.any() else 9)
        m=(u<=-.75*u1); res['2'].append((-eps*u1/8-f1[m]).min())
        m=(b<=-d1/2); res['3'].append((-d1/4-f1[m]).min() if m.any() else 9)
    check('D1 (4.10c): <grad phi^,n> <= -1/2 and |grad^T phi^| >= c_3',max(res['c1'])<-.5 and min(res['c2'])>.3,'max %.3f, min %.3f'%(max(res['c1']),min(res['c2'])))
    check('D2 tr Hess f_1 > 0 on ker df_1 (property (P))',min(x[1] for x in res['P'])>0,' '.join('%s:%.3g'%x for x in res['P']))
    check('D3 comparisons (1), (2), (3)',min(res['1'])>0 and min(res['2'])>0 and min(res['3'])>0,'margins/(eps u_1): %.2f %.2f ; %.3f'%(min(res['1'])/eps/u1,min(res['2'])/eps/u1,min(res['3'])))

# ---------- part E : the tube of an arm (4.9b) and the function f_5: mean curvature of the wall, property (P), the comparisons (7) that do not involve f_1
def part_E(la=1.0,d5=0.12,C4p=60.):
    l=la/16; e5=d5/8/(la+1.0); K5=C4p/e5**2; es=1/(4*K5); de=de1=1/(64*K5); rng=np.random.default_rng(11); n0=1500; hs=la/4
    def eta(t):                         # eta = t for t<=la/2, constant for t>=3la/4, eta' = 1-S, S = smootherstep
        x=np.clip((t.v-la/2)/hs,0,1); S0=10*x**3-15*x**4+6*x**5; S1=(30*x**2-60*x**3+30*x**4)/hs; I=x-(2.5*x**4-3*x**5+x**6)
        return t.f(np.where(t.v<la/2,t.v,la/2+hs*I),1-S0,-S1)
    def aK(q,t): return es*t*t*0.12*(2+(3*q).cos()+t*(1+q.sin()))              # increasing in t, C^2-norm about eps_*
    def wall_t(q,t): return aK(q,eta(t))-de1
    def wallfun(jq,ju): return wall_t(jq,sfun(jq)-ju)
    Q=np.linspace(0,2*np.pi,181)[:-1]; qq,=J.var([Q]); x1,x2,n1,n2=bdO(qq); kap=OA*OB/(OA**2*np.sin(Q)**2+OB**2*np.cos(Q)**2)**1.5
    c4=.5*(kap-(KV[0]*n1.v+KV[1]*n2.v)/(1-KV[0]*x1.v-KV[1]*x2.v)).min()
    q=rng.uniform(0,2*np.pi,n0); t=np.concatenate([rng.uniform(0,l/4,n0//3),rng.uniform(l/4,la/2,n0//3),rng.uniform(la/2,la,n0//3)]); u=sfun(J.var([q])[0]).v-t
    V,n,E,S,_,_=surf(q,u,wallfun); trS=S[0,0]+S[1,1]
    jq,jt=J.var([q,t]); a0,a1=aK(jq,jt),wall_t(jq,jt); size=max(np.abs(a0.v).max(),np.abs(a0.g).max(),np.abs(a0.h).max()); gap=a0.v-a1.v
    check('E1 the wall of the tube of an arm is mean convex, contains the body, sections do not grow',trS.min()>c4 and gap.min()>0 and a1.g[1].min()>=0,'min tr S = %.3f, c_4 = %.3f, |a_K|_C2 = %.1e, gap <= %.1e, 1/K_5 = %.1e'%(trS.min(),c4,size,gap.max(),1/K5))
    def phi5(y,q0,t0):                  # value, gradient, Hessian (Cartesian) of t-l/2+a-a_K(q,eta(t)) at y
        q,t,a=q0.copy(),t0.copy(),0*q0
        for it in range(14):
            jq,ja,jt=J.var([q,a,t]); x1,x2,n1,n2=bdO(jq); X=tube(jq,jt,x1-ja*n1,x2-ja*n2); r=np.stack([x.v for x in X])-y; G=np.stack([x.g for x in X])
            d=np.linalg.solve(np.moveaxis(G,-1,0),r.T[...,None])[...,0]; q-=d[:,0]; a-=d[:,1]; t-=d[:,2]
        jq,ja,jt=J.var([q,a,t]); x1,x2,n1,n2=bdO(jq); X=tube(jq,jt,x1-ja*n1,x2-ja*n2); G=np.stack([x.g for x in X]); H=np.stack([x.h for x in X])
        ph=jt-l/2+ja-aK(jq,eta(jt)); Gi=np.linalg.inv(np.moveaxis(G,-1,0)); gr=np.einsum('mia,im->am',Gi,ph.g)      # Gi[m,i,a] = d(coord_i)/dX_a
        hh=ph.h-np.einsum('am,aijm->ijm',gr,H); return ph.v,gr,np.einsum('mia,mjb,ijm->abm',Gi,Gi,hh)
    def Zf(b):
        x=np.clip((b+de)/de,0,1); I1=x**3-x**4/2; I2=x**4/4-x**5/10; bp=np.maximum(b,0)
        return b+K5*de**2*I2+np.where(b>0,K5*de*.5*bp+K5*bp**2/2,0), 1+K5*de*I1+K5*bp, K5*(3*x**2-2*x**3)
    P=[]; m1=[]; m2=[]; m3=[]; g1=[]; g2=[]
    for kind in ['c0','c1','c2','n','e1','e2','e3','s']:
        if kind[0]=='c': d=np.full(n0,{'c0':.95,'c1':.55,'c2':.05}[kind]*d5); b=-d; r=-d; sth,cth,dth=0*d,-1+0*d,0*d
        elif kind=='n': d=rng.uniform(0,2*de,n0); b=-d; r=-d; sth,cth,dth=0*d,-1+0*d,0*d
        elif kind=='e1': s=rng.uniform(0,.5*de,n0); b=de-s; r=s; sth,cth,dth=0*s,1+0*s,0*s
        elif kind=='e3': s=rng.uniform(.5*de,de,n0); b=de-s; r=de-s; sth,cth,dth=0*s,-1+0*s,0*s
        elif kind=='e2': y=rng.uniform(-12,12,n0); sig=y*de**2/8; s=de/2+sig; b=de-s; r=de/2+0*s; sth=1/np.cosh(y); cth=-np.tanh(y); dth=(50.+1/s**2+1/(de-s)**2)*sth
        else: d=rng.uniform(0,1.05,n0)*gap; b=de+d; r=-d; sth,cth,dth=0*d,1+0*d,0*d
        f0,gr,Hs=phi5(V+r*n,q,t); gn=(gr*n).sum(0); gT=np.einsum('iam,am->im',E,gr); g1.append(gn.max()); g2.append(np.sqrt((gT**2).sum(0)).min())
        Z,Z1,Z2=Zf(b); f5=Z+e5*f0; I=np.eye(2)[:,:,None]; Sr=np.moveaxis(np.moveaxis(S,-1,0)@np.linalg.inv(np.moveaxis(I+r*S,-1,0)),0,-1); Sb=-cth*Sr
        pp=e5*np.sqrt((gT**2).sum(0)); v=gT/np.sqrt((gT**2).sum(0)); vp=np.stack([-v[1],v[0]]); Y=Z1-e5*cth*gn; den=Y**2+pp**2
        t2=Y*v/np.sqrt(den); b2=-pp/np.sqrt(den); X1=np.einsum('iam,im->am',E,vp); X2=np.einsum('iam,im->am',E,t2)-cth*b2*n
        qf=lambda M,a: np.einsum('ijm,im,jm->m',M,a,a); trA=sth*(qf(Sr,vp)+qf(Sr,t2))+dth*b2**2
        P.append((kind,(Z1*(Sb[0,0]+Sb[1,1]-pp**2*qf(Sb,v)/den)+Z2*pp**2/den+e5*(qf(Hs,X1)+qf(Hs,X2))-e5*sth*gn*trA).min()))
        m=t<=l/4; m1.append((-f5[m]).min()); m=(t>=3*l/4)&(b>=-de)
        if m.any(): m2.append((f5[m]-e5*l/8).min())
        if kind in('c0','c1'): m3.append((-d5/4-f5).min())
    check('E2 <grad phi_5,n> <= -1/2 and |grad^T phi_5| bounded below',max(g1)<-.5 and min(g2)>.5,'max %.3f, min %.3f'%(max(g1),min(g2)))
    check('E3 tr Hess f_5 > 0 on ker df_5 (property (P))',min(x[1] for x in P)>0,' '.join('%s:%.3g'%x for x in P))
    check('E4 comparisons (7) for f_5 alone',min(m1)>0 and min(m2)>0 and min(m3)>0,'margins/(eps_5 l): %.2f %.2f ; %.4f'%(min(m1)/e5/l,min(m2)/e5/l,min(m3)))

if __name__=='__main__':
    parts=[a for a in sys.argv[1:]] or ['A','B','C','D','E']
    if 'A' in parts: part_A()
    if 'B' in parts: part_B()
    if 'C' in parts: part_C()
    if 'D' in parts: part_D()
    if 'E' in parts: part_E()
    print('ALL PASS' if ok else 'SOME FAILED')
