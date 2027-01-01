#!/usr/bin/env python3
"""A near-horizon geometry with sections S^1 x S^2 and dipole charge that has NO reflection symmetry (lambda=1/2, Lambda=-1); numerical, part F.5.
Unknowns at N Gauss nodes: theta (Q=(1-x^2)theta), U=ln Gam, Pi=ln|k|^2, Phi, and the constants c, beta of (D3); equations (D4)-(D6) with C^2=1, plus: ring condition int bt/(Gam P^2)=0,
equal periods of d_1 at the two poles, and the prescribed value of Gam(0).  Start: rounded Legendre coefficients found by a random search.  The result is tested in the full 5D equations (thmF_modes.residual).
Usage: thmF_noreflection.py        the horizon at N=20,28,36
       thmF_noreflection.py modes  its transverse modes: all real exponents in (0.4,5.6) at N=28,32 (no parity available), and the kernel at n=1 with Gam^(1/2) S1 = const (test of Theorem F, part 1 (a))
       thmF_noreflection.py zd     (part N.6) lambda=1, zero dipole charge, no reflection symmetry: the horizon at N=96,112 and the kernel at n=1"""
import os, sys
for _k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')      # one thread is fastest here; must be set before numpy is loaded
import numpy as np
from thmF_modes import NH, NAMES, FAC, wjet, diffmat, leg, pencil, exponents_eig, smin, residual
lam=0.5; mu=2*lam/np.sqrt(3); G00=0.0782
START=dict(th=[0.7664,0.01099,0.000525],U=[-2.5584,-0.14286,-0.02043,-0.001708],Pi=[-2.7162,0.31411,0.00847,0.0037],Phi=[-0.06764,0.01935,-0.00111],c=-0.058,be=-0.0161)
def solve(N):
    x,wq=leg.leggauss(N); D=diffmat(x); w=1-x*x; V=leg.legvander(x,N-1); Vi=np.linalg.inv(V); at=lambda y: leg.legvander(np.array([y]),N-1)[0]@Vi; lp,lm,l0=at(1.0),at(-1.0),at(0.0); top=Vi[-1]
    sp=lambda Y: (Y[:N],Y[N:2*N],Y[2*N:3*N],Y[3*N:4*N],Y[4*N],Y[4*N+1])
    def F(Y):
        th,U,Pi,Ph,c,be=sp(Y); G=np.exp(U); P=np.exp(Pi); Q=w*th; Q1=-2*x*th+w*(D@th); f=D@Ph; ct=c+mu*Ph**2; bt=be+4*c*Ph+4*mu/3*Ph**3; M=Q*f*f/P; K=ct**2/(G*P)
        return np.concatenate([(Q1*f+Q*(D@f)-Q*f*(D@Pi))/P+ct*bt/(G*P**2)+Ph/G+2*mu*Ph*ct/(G*P), Q1*(D@Pi)+Q*(D@(D@Pi))-(bt**2/(G*P**2)+2*G-P/G-4*M-4/3*Ph**2/G+4/3*(M+K)),
            Q1*(D@U)+Q*(D@(D@U))-(-2+2*G+P/G+8/3*Ph**2/G+4/3*(M+K)), D@Q1+2-6*G, [top@th, wq@(bt/(G*P**2)), (lp-lm)@(U+Pi/2)-np.log(lp@th)+np.log(lm@th), l0@U-np.log(G00)]])
    Y=np.concatenate([leg.legval(x,START[k]) for k in ('th','U','Pi','Phi')]+[[START['c'],START['be']]])
    for it in range(30):
        r=F(Y); m=np.abs(r).max()
        if m<1e-11: break
        C=Y.astype(complex); J=[]
        for i in range(len(Y)): C[i]+=1e-30j; J.append(F(C).imag/1e-30); C[i]=Y[i]
        Y=Y+np.linalg.lstsq(np.array(J).T,-r,rcond=1e-14)[0]
    th,U,Pi,Ph,c,be=sp(Y); G=np.exp(U); P=np.exp(Pi); ct=c+mu*Ph**2; bt=be+4*c*Ph+4*mu/3*Ph**3; integ=lambda g: (lambda q: leg.legval(x,leg.legint(q))-leg.legval(-1.0,leg.legint(q)))(Vi@g)
    om=integ(-bt/(G*P**2)); dav=ct/(G*P)+om*(D@Ph); q=wq@dav; a1=(integ(dav)-q*(1+x)/2)/w; oms=om/w        # omega-omega_0; a(v)'; dipole charge q
    o=NH(N,-lam,G,{'V':-G+P,'H1':P*oms,'H2':P,'gxx':G/th,'g11':P*oms**2*w+th/(G*P),'g12':P*oms,'g22':P,'av':Ph,'a1':a1,'a2':Ph},p=q/2)            # -lam: orientation convention of thmF_modes
    per=[np.exp(l@(U+Pi/2))/(l@th) for l in (lm,lp)]                                                         # periods of d_1/(2 pi) at the two poles, up to the same factor
    print('N=%d: reduced equations %.0e, 5D equations %.0e, periods at the poles %.12f %.12f, c=%.10f, beta=%.10f, dipole charge q=%.8f'%(N,m,o.check(),per[0],per[1],c,be,q))
    print('      Gam(-1)=%.8f, Gam(1)=%.8f, |k|^2(-1)=%.8f, |k|^2(1)=%.8f, Phi(-1)=%.8f, Phi(1)=%.8f, min theta=%.4f'%tuple([l@v for v in (G,P,Ph) for l in (lm,lp)]+[th.min()]))
    return o
def kernel_one(o):
    """n=1: linearised equations together with Gam^(1/2) S1 = const (this fixes the cross-section up to a constant); smallest singular values"""
    N=o.N; x=o.x; f=lambda k: o.bg.get(k,np.zeros(N))*wjet(FAC[k],x)[0]; g=np.zeros((N,3,3)); idx={'gxx':(0,0),'gx1':(0,1),'gx2':(0,2),'g11':(1,1),'g12':(1,2),'g22':(2,2)}
    for k,(i,j) in idx.items(): g[:,i,j]=g[:,j,i]=f(k)
    gi=np.linalg.inv(g); S=np.zeros((N,14*N))
    for k,(i,j) in idx.items(): m=NAMES.index(k); S[:,m*N:(m+1)*N]=np.diag(gi[:,i,j]*wjet(FAC[k],x)[0]*(1 if i==j else 2)/2*np.sqrt(o.Gam))
    L=o.linop(1.0); rn=np.linalg.norm(L,axis=1); rn[rn<1e-10*rn.max()]=1; L=L/rn[:,None]; B=np.hstack([np.vstack([L,S]),np.r_[np.zeros(len(L)),-np.ones(N)][:,None]]); return np.linalg.svd(B/np.linalg.norm(B,axis=0),compute_uv=False)[::-1][:4]
ZD=dict(th=[0.10726,-0.062591,0.024818,0.040325,0.008792,-0.0024313,-0.00041603,0.00034363,0.00027439,3.8332e-05,-3.4528e-05],U=[-1.2757,0.043863,-0.26442,-0.50138,-0.20693,-0.026303,-0.07642,-0.062326,-0.033702,-0.020538,-0.014112,-0.0088317,-0.005913,-0.0040001,-0.0025834,-0.0018229,-0.0014316,-0.0010609,-0.00068646,-0.00040411,-0.00024796,-0.00018089,-0.00014668,-0.00011244,-7.5842e-05,-4.6465e-05],V=[0.18271,0.099989,0.62219,0.82924,0.28306,-0.035338,-0.12861,-0.04063,0.019133,0.015635,-0.015405,-0.031726,-0.026215,-0.012848,-0.0040209,-0.0019152,-0.0028349,-0.0034015,-0.0027626,-0.0016086,-0.0007014,-0.00026812,-0.00015256,-0.00013959,-0.00011803,-7.4411e-05,-3.0721e-05],ps=[-0.2609,0.19518,-0.067979,-0.14792,-0.21954,-0.12898,-0.070789,-0.030334,-0.024211,-0.027815,-0.027628,-0.02055,-0.012964,-0.0080853,-0.0058323,-0.0047511,-0.0038211,-0.0028132,-0.0019371,-0.001339,-0.00097701,-0.0007388,-0.00055135,-0.00039656,-0.00027905,-0.00019842,-0.00014491,-0.00010709,-7.8263e-05,-5.6047e-05,-3.9814e-05],P0=0.327748,G0=0.3)
def frame_residual(o):
    """largest component of the 5D residual with the coordinate basis normalised to unit length (coordinate components are amplified by 1/(1-x^2) at the poles)"""
    b=o.base(); H=np.sqrt(np.abs(np.stack([o.Gam,o.Gam,b[0][:,2,2],b[0][:,3,3],b[0][:,4,4]],1))); E,M=residual(*b,-1.0,o.lam); return max(np.abs(E/(H[:,:,None]*H[:,None,:])).max(),np.abs(M*H).max())
def solve_zd(N,S=ZD):
    """(B1)-(B4) with C^2=1, lambda=1, Lambda=-1 on the whole interval: th=Q/(1-x^2), U=ln Gam, V=ln F, Phi=P0+(1-x^2)ps; Gam(0)=G0 prescribed, equal periods of d_1 at the poles"""
    mu=2/np.sqrt(3); x,wq=leg.leggauss(N); D=diffmat(x); w=1-x*x; Vi=np.linalg.inv(leg.legvander(x,N-1)); at=lambda y: leg.legvander(np.array([y]),N-1)[0]@Vi; lp,lm,l0=at(1.0),at(-1.0),at(0.0); sp=lambda Y: (Y[:N],Y[N:2*N],Y[2*N:3*N],Y[3*N:4*N],Y[4*N])
    def eqs(Y):
        th,U,V,ps,P0=sp(Y); G=np.exp(U); F=np.exp(V); P=P0+w*ps; Q=w*th; Q1=w*(D@th)-2*x*th; Px=w*(D@ps)-2*x*ps; cq=mu*ps*(P+P0)/th; bq=(4*mu/3)*ps*ps*(P+2*P0)/(th*th); E=(P*P/G)*4/3-(G*F*Px*Px)*4/3+(cq*cq*F*Q)*8/3+bq*bq*G*F*F*Q*Q; R=-2+2*G+Q/(G*G*F)+(P*P/G)*8/3+(G*F*Px*Px)*4/3+(cq*cq*F*Q)*4/3
        return np.concatenate([D@Q1+2-6*G, Q1*(D@V)+Q*(D@(D@V))-2*G+E, Q1*(D@U)+Q*(D@(D@U))-R, G*F*(D@Px+(D@U+D@V)*Px)+P/G+2*mu*P*cq*F+cq*bq*Q*G*F*F, [l0@U-np.log(S['G0']),(lp-lm)@(U+V/2)-np.log(lp@th)+np.log(lm@th)]])
    Y=np.concatenate([leg.legval(x,S[k]) for k in ('th','U','V','ps')]+[[S['P0']]])
    for it in range(40):
        r=eqs(Y); C=Y.astype(complex); J=[]
        for i in range(len(Y)): C[i]+=1e-30j; J.append(eqs(C).imag/1e-30); C[i]=Y[i]
        J=np.array(J).T; rs=1/np.abs(J).max(1); d=np.linalg.lstsq(J*rs[:,None],-r*rs,rcond=1e-14)[0]; m=np.abs(d).max(); Y=Y+d*min(1,0.5/m)
        if m<1e-8: break
    th,U,V,ps,P0=sp(Y); G=np.exp(U); Fv=np.exp(V); Ph=P0+w*ps; integ=lambda f: (lambda c: leg.legval(x,c)-leg.legval(0.0,c))(leg.legint(Vi@f)); om=integ(-(4*mu/3)*ps**2*(Ph+2*P0)*G*Fv**2/th**2); p=th/(G*Fv); a2=integ(om*(D@(w*ps))+mu*ps*(Ph+P0)*Fv/th)
    o=NH(N,1.0,G,{'V':-G+w*p,'H1':p,'H2':w*p*om,'gxx':G/th,'g11':p,'g12':p*om,'g22':Fv+w*p*om**2,'av':Ph,'a1':ps,'a2':a2}); per=[np.exp(l@(U+V/2))/(l@th) for l in (lm,lp)]
    print('N=%d: scaled residual of (B1)-(B4) %.0e, residual of the 5D equations %.0e, periods at the poles %.8f %.8f, Phi*=%.8f, |Lambda|Gam at x=-1,0,1: %.8f %.8f %.8f, min theta=%.4f'%(N,np.abs(r*rs).max(),frame_residual(o),per[0],per[1],P0,lm@G,l0@G,lp@G,th.min())); return o
if __name__=='__main__':
    if sys.argv[1:]==['zd']:
        for N in (96,112): print('   n=1 with Gam^(1/2)S1=const: smallest singular values',' '.join('%.1e'%z for z in kernel_one(solve_zd(N))),flush=True)
    elif sys.argv[1:]==['modes']:
        E=[]
        for N in (28,32):
            o=solve(N); C=pencil(o,np.eye(14*N)); E.append([z[0] for z in exponents_eig(C,0.4,5.6)]); print('   %d exponents in (0.4,5.6):'%len(E[-1]),' '.join('%.4f'%z for z in E[-1]))
            print('   smallest singular value at n=k divided by its value at k+0.05:',' '.join('%d: %.0e;'%(k,smin(C,k)/smin(C,k+0.05)) for k in range(1,6))); print('   n=1 with Gam^(1/2)S1=const: smallest singular values',' '.join('%.1e'%z for z in kernel_one(o)))
        both=[z for z in E[1] if min(abs(z-y) for y in E[0])<1e-3]; print('found at both N: %d;'%len(both),'nearest to 1..5 (without n=1 itself):',' '.join('%d: %.4f;'%(k,min((z for z in both if z!=1.0),key=lambda z:abs(z-k))) for k in range(1,6)))
    else:
        for N in (20,28,36): solve(N)
