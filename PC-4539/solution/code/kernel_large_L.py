"""Kernel properties (K0)-(K4) of solution.md 3.1 for EVERY L >= 257, from the values at L = 512 and explicit bounds of the discretisation error.
(Every L from 6 to 256 is done directly by kernel_all_L.py.)  usage: kernel_large_L.py

G^psi_m = T_m(psi)/S(psi),  T_m = (1/4L^2) sum_q Ghat(R_psi q) F(q) cos(2q.m),  S = -(1/4L^2) sum_q Ghat(R_psi q),  F=(1+cos q_x)(1+cos q_y),  q on the grid h Z^2 in the square [-pi,pi]^2, h=pi/L.
These sums are composite trapezoidal rules (F=0 on the boundary; for S opposite boundary points have equal values).  For a C^2 function the error of one cell is <= h^2 (h^2/12) (max_cell|f_xx| + max_cell|f_yy|), the two maxima taken separately;
the four cells at the origin, where f is only bounded, contribute <= 7 h^2 sup|f|.  In polar coordinates Ghat = g(rho,theta) is smooth down to rho=0, and R_psi only shifts theta, so
 f = d_theta^j g * W,  W = F cos(2q.m):   max|f_xx|+max|f_yy| <= A2_j(rho) max|W|/rho^2 + 2 A1_j(rho)(max|W_x|+max|W_y|)/rho + A0_j(rho)(max|W_xx|+max|W_yy|),
 A0_j = sup |d_theta^j g|,  A1_j = sup |(rho d_rho, d_theta) d_theta^j g|,  A2_j = sup of 2 rho^2 max(|lambda_1|,|lambda_2|) of the Hessian (each second derivative is bounded by the norm of the Hessian, for every orientation psi);  sup over theta, increasing envelope in rho.
The sum over cells is bounded by the explicit lattice sum of 1/rho^2 near the origin (|q_x|,|q_y| < pi/16) and by box maxima (256 x 256 boxes, enlarged by 2pi/257, 5 x 5 points per box, allowance 5 %) elsewhere.  Nothing here uses interval arithmetic; the margins are large."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, kernel
from numpy.polynomial import chebyshev as Ch
pi=np.pi; R=np.sqrt(2)*pi; NR=4000; nt=256; nr=61; B=[(0,0),(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2)]; L1=257; REF=512
# ---- derivatives of g(rho,theta): Chebyshev interpolation in rho, Fourier in theta (both converged to 1e-15)
Sx=lambda a:np.sinc(a/(2*pi))**2
def g(r,t):
    c,s=np.cos(t),np.sin(t); A,C=Sx(r*c),Sx(r*s); return -4*c*c*s*s*A*C/(c*c*A+s*s*C)**2
x=np.cos(pi*(np.arange(nr)+.5)/nr); t=2*pi*np.arange(nt)/nt; CC=Ch.chebfit(x,g(R*x[:,None],t[None,:]),nr-1); rr=np.linspace(0,1,NR+1); rho=(R*rr)[:,None]; n=np.fft.fftfreq(nt,1/nt); D=[]
for k in range(3):
    f=np.fft.fft(Ch.chebval(rr,CC if k==0 else Ch.chebder(CC,k)/R**k).T,axis=1); D.append([np.fft.ifft((1j*n)**j*f,axis=1).real for j in range(5)])
def nrm2(a,b,c): m=(a+c)/2; d=np.sqrt(((a-c)/2)**2+b*b); return 2*np.maximum(np.abs(m+d),np.abs(m-d))          # 2 x norm of the symmetric matrix (a b; b c)
env=lambda A:np.maximum.accumulate(np.array(A),axis=1)*1.05          # 1.05: allowance for the finite sampling of theta and rho (256 x 4001 points)
E0=env([np.abs(D[0][j]).max(1) for j in range(3)]); E1=env([np.sqrt((rho*D[1][j])**2+D[0][j+1]**2).max(1) for j in range(3)]); E2=env([nrm2(rho**2*D[2][j],rho*D[1][j+1]-D[0][j+1],rho*D[1][j]+D[0][j+2]).max(1) for j in range(3)])
at=lambda E,r:E[...,np.minimum(np.ceil(np.asarray(r)/R*NR).astype(int),NR)]
# ---- box maxima
nb=256; d=2*pi/nb; e=-pi+d*np.arange(nb); h0=2*pi/L1; rho0=pi/16; lo=np.maximum(0,np.where(e>=-1e-12,e,np.where(e+d<=1e-12,-(e+d),0))-h0); hi=np.minimum(pi,np.maximum(abs(e),abs(e+d))+h0)
rmin=np.sqrt(lo[:,None]**2+lo[None,:]**2); rmax=np.minimum(np.sqrt(hi[:,None]**2+hi[None,:]**2),R); ins=(abs(e)<=rho0+1e-9)&(abs(e+d)<=rho0+1e-9); use=~(ins[:,None]&ins[None,:]); rmin[~use]=1
px=np.clip(e[:,None]+np.linspace(-h0,d+h0,5)[None,:],-pi,pi); xa,xb=px[:,None,:,None],px[None,:,None,:]; cx,cy,sx,sy=1+np.cos(xa),1+np.cos(xb),np.sin(xa),np.sin(xb); Fm=1.05*(cx*cy).max((2,3)); Fx,Fy=1.05*abs(sx*cy).max((2,3)),1.05*abs(cx*sy).max((2,3)); gF=Fx+Fy
W1,W2=[],[]
for m in B:
    p=2*(m[0]*xa+m[1]*xb); c,s=np.cos(p),np.sin(p); W=cx*cy*c; W1.append(1.05*(abs(sx*cy*c+2*m[0]*cx*cy*s).max((2,3))+abs(cx*sy*c+2*m[1]*cx*cy*s).max((2,3))))
    W2.append(1.05*(abs((1-cx)*cy*c+4*m[0]*sx*cy*s-4*m[0]**2*W).max((2,3))+abs((1-cy)*cx*c+4*m[1]*cx*sy*s-4*m[1]**2*W).max((2,3))))
def bounds(L):
    """e[j,k]: bound of |d_psi^j (T_m,L - T_m,infinity)|, k=index of m in B; last column: S"""
    h=pi/L; n0=rho0/h+1; s2=4*(pi**2/3+.5+pi/2*np.log(np.sqrt(2)*n0)); s1=4*h*(2*(1+np.log(n0))+2*np.log(1+np.sqrt(2))*n0); o=np.zeros((3,8)); r0=np.sqrt(2)*(rho0+h0)
    for j in range(3):
        a0,a1,a2=at(E0[j],rmax),at(E1[j],rmax),at(E2[j],rmax); b0,b1,b2=at(E0[j],r0),at(E1[j],r0),at(E2[j],r0)
        for k in range(8):
            w0,w1,w2=(4,W1[k],W2[k]) if k<7 else (1,0*Fm,0*Fm); far=(d*d*(a2*(Fm if k<7 else 1)/rmin**2+2*a1*w1/rmin+a0*w2))[use].sum(); near=b2*w0*s2+2*b1*w1[~use].max()*s1+b0*w2[~use].max()*4*(h*n0)**2
            o[j,k]=((h*h/12)*(far+near)+7*h*h*b0*w0)/(4*pi**2)
        o[j,7]+=h*h*2*E0[j][-1]/(4*pi**2)      # corners of the square
    return o
def main():
    print('sup over rho<=%.3f | rho<=sqrt2 pi:'%(np.sqrt(2)*rho0)); [print('  j=%d: A0 %.2f | %.2f   A1 %.2f | %.2f   A2 %.1f | %.1f'%(j,at(E0[j],np.sqrt(2)*rho0),E0[j][-1],at(E1[j],np.sqrt(2)*rho0),E1[j][-1],at(E2[j],np.sqrt(2)*rho0),E2[j][-1])) for j in range(3)]
    b=bounds(L1)+bounds(REF); print('bounds of |T_L-T_512| for L>=257 (columns m in B, last S; rows: value, first, second psi-derivative)\n',np.round(b,5)); eT,eS=b[:,:7],b[:,7]
    # consistency: the true differences at a few L must be below the bounds
    NP=128; P=np.linspace(0,pi/2,NP+1)[:-1]; nn=np.fft.fftfreq(NP,1/NP); keep=abs(nn)<50; fine=(np.arange(1<<13)+.5)*(pi/2)/(1<<13); E=np.exp(4j*fine[:,None]*nn[None,keep])
    def curves(L):
        q=pi*np.r_[np.arange(0,L+1),np.arange(-L+1,0)]/L; X,Y=np.meshgrid(q,q,indexing='ij'); F=(1+np.cos(X))*(1+np.cos(Y)); cs=[F*np.cos(2*(m[0]*X+m[1]*Y)) for m in B]; V=np.zeros((NP,8))
        for i,p in enumerate(P): gh=kernel.ghat(X,Y,p); V[i,:7]=[(gh*c).mean() for c in cs]; V[i,7]=-gh.mean()
        f=np.fft.fft(V,axis=0)[keep]/NP; return [(E@((4j*nn[keep,None])**j*f)).real for j in range(3)]
    ref=curves(REF); chk=curves(L1); print('largest true difference / bound at L=257:',np.round(max((abs(chk[j]-ref[j]).max(0)/(bounds(L1)+bounds(REF))[j]).max() for j in range(3)),3))
    T=[r[:,:7] for r in ref]; S=[r[:,7:] for r in ref]; G=[T[0]/S[0]]; G.append((T[1]-G[0]*S[1])/S[0]); G.append((T[2]-2*G[1]*S[1]-G[0]*S[2])/S[0]); Sm=S[0]-eS[0]
    d0=(eT[0]+abs(G[0])*eS[0])/Sm; d1=(eT[1]+(abs(G[0])+d0)*eS[1]+d0*abs(S[1])+abs(G[1])*eS[0])/Sm; d2=(eT[2]+2*((abs(G[1])+d1)*eS[1]+d1*abs(S[1]))+(abs(G[0])+d0)*eS[2]+d0*abs(S[2])+abs(G[2])*eS[0])/Sm
    nr_=np.linalg.norm; N0,N1,N2=[nr_(v,axis=1) for v in G]; e0,e1,e2=[nr_(v,axis=1) for v in (d0,d1,d2)]; kap=np.sqrt(np.maximum((N0*N1)**2-(G[0]*G[1]).sum(1)**2,0)); al=-G[0][:,0]; step=(pi/2)/(1<<13)/2     # distance to the nearest psi node
    print('|delta gamma| <= %.4f, |delta gamma\'| <= %.4f, |delta gamma\'\'| <= %.3f; rounding of psi: kappa changes by < %.4f between nodes'%(e0.max(),e1.max(),e2.max(),step*((N0*N2).max())))
    print('(K1) alpha in [%.4f,%.4f] for every L>=257'%((al-d0[:,0]).min(),(al+d0[:,0]).max()))
    kl=(kap-(e0*N1+N0*e1+e0*e1)).min()-step*(N0*N2).max(); print('(K2) kappa >= %.4f, Gamma <= %.3f'%(kl,max((N0+e0).max(),(N1+e1).max(),(N2+e2).max())))
    z=abs(1-al)<=d0[:,0]*1.0001+step*N1.max(); near=np.flatnonzero(z); arcs=1+(np.diff(near)>1).sum()-(1 if z[0] and z[-1] else 0); print('(K3) 1-alpha can vanish only on %d arcs; there |alpha\'| >= %.3f, so there are exactly two simple zeros'%(arcs,(abs(G[1][:,0])-d1[:,0])[z].min()))
    # (K0)
    a_lo=al.mean()-d0[:,0].mean(); da=d0[:,0].max(); rel=(eS[0]/Sm).max()
    Np=64; ps=(np.arange(Np)+.5)*pi/2/Np; Sp=np.interp(ps,fine,S[0][:,0]); u=np.r_[np.geomspace(1e-4,.1,30),np.linspace(.1,np.pi/np.sqrt(2),200)[1:]]; th=np.linspace(0,pi/4,91); U,TH=np.meshgrid(u,th,indexing='ij'); qx,qy=U*np.cos(TH),U*np.sin(TH); ok=qx<=pi/2+1e-9; gb=np.zeros_like(U)
    for p,sp in zip(ps,Sp):
        for a in (0,1):
            for b_ in (0,1): X=(qx+pi*a+pi)%(2*pi)-pi; Y=(qy+pi*b_+pi)%(2*pi)-pi; gb+=.25*(1+np.cos(X))*(1+np.cos(Y))*kernel.ghat(X,Y,p)/sp/Np
    nG=abs(gb+al.mean())[ok].max()+rel*abs(gb)[ok].max()+da
    ref_g2=np.mean([(kernel.ob_kernel(REF,p)**2).sum() for p in P[::4]])
    # |g|^2 = (h^2/pi^2) sum over the coarse zone of ghat_c^2, ghat_c=(1/4S) sum over 4 aliases of P=Ghat F.  max|f_xx|+max|f_yy| <= 2|ghat_c|(...)+2(max|ghat_c,x|^2+max|ghat_c,y|^2)
    def g2err(L):
        h=pi/L; n0=rho0/h+1; s2=4*(pi**2/3+.5+pi/2*np.log(np.sqrt(2)*n0)); s1=4*h*(2*(1+np.log(n0))+2*np.log(1+np.sqrt(2))*n0); r0=np.sqrt(2)*(rho0+h0); a0,a1,a2=[at(EE[0],rmax) for EE in (E0,E1,E2)]; b0,b1,b2=[at(EE[0],r0) for EE in (E0,E1,E2)]; S0=Sm.min()
        h2=(d*d*(a2*Fm/rmin**2+2*a1*W1[0]/rmin+a0*W2[0]))[use].sum()+b2*4*s2+2*b1*W1[0][~use].max()*s1+b0*W2[0][~use].max()*4*(h*n0)**2
        g1=(d*d*((a1*Fm/rmin+a0*Fx)**2+(a1*Fm/rmin+a0*Fy)**2))[use].sum()+2*(2*(4*b1)**2*s2+b0**2*(Fx[~use].max()**2+Fy[~use].max()**2)*4*(h*n0)**2); sup=1/S0
        return ((h*h/12)*(2*sup*h2/4/S0+.5*g1/S0**2)+7*h*h*sup**2)/pi**2
    g2=ref_g2*(1+2*rel)+g2err(L1)+g2err(REF); print('(K0) <alpha> >= %.4f, <|g|^2> <= %.4f (L=512: %.4f), ||Gbar|| <= %.4f: c >= %.4f'%(a_lo,g2,ref_g2,nG,2*a_lo-g2-2*nG))
    # (K4): U_m = G_m(psi=0)-G_m(pi/4).  With w=4-2cos x-2cos y, phi=-3+4(cos x+cos y)-6cos x cos y+(cos 2x+cos 2y)/2, |phi|<=2w (x=2 pi m_x/L, ...):  fraction of m with U_m != 0  >=  F^2/(4 sum_n |Lap_n Uhat(n)|^2),  F = sum_m U_m phi(m)
    v=np.linspace(-pi,pi,1001); X,Y=np.meshgrid(v,v); w=4-2*np.cos(X)-2*np.cos(Y); ph=-3+4*(np.cos(X)+np.cos(Y))-6*np.cos(X)*np.cos(Y)+.5*(np.cos(2*X)+np.cos(2*Y)); print('(K4) max |phi|/w = %.4f'%(abs(ph)/np.maximum(w,1e-9))[w>1e-6].max())
    for L in (64,128,256,512):
        Uh=np.fft.fft2(kernel.ob_kernel(L,0.)-kernel.ob_kernel(L,pi/4)).real; lap=4*Uh-sum(np.roll(Uh,s,ax) for s in (1,-1) for ax in (0,1)); FF=-3*Uh[0,0]+4*(Uh[1,0]+Uh[0,1])-3*(Uh[1,1]+Uh[1,-1])+.5*(Uh[2,0]+Uh[0,2]); print('   L=%d: F=%.3f, sum|Lap Uhat|^2=%.1f, fraction >= %.3f'%(L,FF,(lap**2).sum(),FF**2/4/(lap**2).sum()))
    Uo=lambda nx,ny:np.where(nx*nx+ny*ny>0,-np.sin(2*np.arctan2(ny,nx))**2/S0v+np.cos(2*np.arctan2(ny,nx))**2/S1v,0.)          # limit L->infinity of Uhat(n)=ghat_n(psi=0)-ghat_n(pi/4)
    S0v,S1v=S[0][[0,len(S[0])//2],0]; n1=10; r1=2*(n1+1)*np.sqrt(2)*pi/L1; c2=.5*abs(D[2][0][rho[:,0]<=r1]).max()+.55; eps=lambda nx,ny,L:(1/S0v+1/S1v)*(c2*(pi/L)**2*(nx*nx+ny*ny)+rel)          # |Uhat_L(n)-Uhat_inf(n)|
    nn_=np.arange(-n1,n1+1); NX,NY=np.meshgrid(nn_,nn_,indexing='ij'); sh=((1,0),(-1,0),(0,1),(0,-1)); lapI=4*Uo(NX,NY)-sum(Uo(NX+a,NY+b_) for a,b_ in sh); el=4*eps(NX,NY,L1)+sum(eps(NX+a,NY+b_,L1) for a,b_ in sh); small=((abs(lapI)+el)**2).sum()
    h=pi/L1; iS=(1/Sm.min()); M=np.arange(-int(rho0/h)-2,int(rho0/h)+3); MX,MY=np.meshgrid(M,M,indexing='ij'); out_=np.maximum(abs(MX),abs(MY))>n1; rn=np.sqrt(MX**2+MY**2)[out_]-1; r0=np.sqrt(2)*(rho0+4*h)
    # near zone |n|_inf > n1, |q|_inf <= pi/16: one singular alias (Ghat F/4) + three regular ones (second derivatives < 3 in sum).  Term of n: a_n+b_n, a_n ~ 1/(|n|-1)^2 independent of L, b_n ~ h/(|n|-1) and h^2.
    # For every L>=257: sum (a+b)^2 <= (|a|_2+|b|_2)^2 with |a|_2 over all n (n up to 600 and tail) and |b|_2 at L=257 (it decreases with L, like h sqrt(log 1/h))
    Ma=np.arange(-600,601); AX,AY=np.meshgrid(Ma,Ma,indexing='ij'); q_=np.maximum(abs(AX),abs(AY))>n1; ra=np.sqrt(AX**2+AY**2)[q_]-1; sa=(2*iS*at(E2[0],r0))**2*((1/ra**4).sum()+pi/598.**2); bn=2*iS*(h*at(E1[0],r0)*1.3*gF[~use].max()/2/rn+h*h*(at(E0[0],r0)*W2[0][~use].max()/4+3)); mid=(sa**.5+(bn**2).sum()**.5)**2
    b2=at(E2[0],rmax)*Fm/rmin**2+2*at(E1[0],rmax)*gF/rmin+at(E0[0],rmax)*W2[0]; far=h*h*(2*iS)**2*.25*(d*d*b2**2)[use].sum()
    FI=4*(Uo(1,0)+Uo(0,1))-3*(Uo(1,1)+Uo(1,-1))+.5*(Uo(2,0)+Uo(0,2)); eF=8*eps(1,0,L1)+6*eps(1,1,L1)+eps(2,0,L1)
    print('   all L>=257: F >= %.3f-%.3f, sum |Lap Uhat|^2 <= %.1f (|n|<=%d) + %.1f + %.1f, fraction >= %.3f'%(FI,eF,small,n1,mid,far,(FI-eF)**2/4/(small+mid+far)))
if __name__=='__main__': main()
