"""Independent test of the parity argument for the lower bound in (4.11) on a cubical complex.
Cells of a box n x n x h are unit cubes; X_sigma = box, S_sigma = bottom squares, Y = {0<=z<Yh}, T' = its top (a random height function
is used so that T' is not flat).  Omega: random subset of Y, F_0: random subset of X_sigma, Gamma_0 is DEFINED by dF_0 = Gflat + Gamma_0 where
Gflat = Dflat + C, C = random subset of the faces of W = boundary(Omega) in int Y and Dflat = random subset of S_sigma; D# := D + Dflat.
(Only the mod-2 algebra and the inequality P_11(f) >= |Gamma_0 + dF| are tested; both hold for every such choice.)
f: random integer valued function; m_f = N0*Gamma_0 + Df is computed face by face with orientation (N0 = direction out of F_0)."""
import numpy as np
rng=np.random.default_rng(5)
n,h=7,8
def bd(U):
    """mod-2 boundary of a set U of cubes in the closed box, only faces that matter: x-faces, y-faces (periodic in x,y), z-faces z=0..h-1 (z=0: S_sigma); top of the box is never reached"""
    U=U.astype(int)
    fx=(U+np.roll(U,-1,0))%2; fy=(U+np.roll(U,-1,1))%2
    fz=np.zeros((n,n,h),int); fz[:,:,0]=U[:,:,0]; fz[:,:,1:]=(U[:,:,1:]+U[:,:,:-1])%2
    return np.stack([fx,fy,fz])
area=lambda c:int(c.sum())
S=np.zeros((3,n,n,h),int); S[2,:,:,0]=1
worst=10**9; cnt=0
for trial in range(4000):
    H=rng.integers(3,h-2,size=(n,n)); zz=np.arange(h)[None,None,:]
    Y=(zz<H[:,:,None])
    Om=Y&(rng.random((n,n,h))<rng.choice([.05,.2,.5]))
    dY,dO=bd(Y),bd(Om)
    Tp=(dY+S)%2                               # T' = dY + S_sigma
    D=np.zeros_like(S); D[2,:,:,0]=dO[2,:,:,0]
    TO=Tp*dO                                  # T' cap dOmega
    W=(dO+D+TO)%2                             # walls in int Y
    C=W*(rng.random(W.shape)<.5)
    Df=np.zeros_like(S); Df[2,:,:,0]=rng.integers(0,2,size=(n,n))
    Dsh=(D+Df)%2
    Gfl=(Df+C)%2
    F0=(zz<h-1)&(rng.random((n,n,h))<rng.choice([.05,.3]))
    G0=(bd(F0)+Gfl)%2
    Gsh=((Tp*(1-dO))%2+(W+C)+Dsh)%2           # (T' minus dOmega)+(W minus C)+D#
    # integer function f, bounded support (zero in the top layer)
    f=rng.integers(-2,3,size=(n,n,h))*(rng.random((n,n,h))<rng.choice([.1,.4,1.])); f[:,:,-1]=0
    F=(f%2)==1
    dF=bd(F)
    lhs=(G0+dF+Gsh)%2
    rhs=(S+bd((Y.astype(int)+Om+F0+F)%2==1))%2
    assert (lhs==rhs).all(), "mod-2 identity fails"
    # the identity Gflat+Gsharp = T'+dOmega
    assert (((Gfl+Gsh)%2)==((Tp+dO)%2)).all()
    # P_11(f): sign choices of N0 on Gamma_0 are arbitrary (+-1): test the inequality for random co-orientations
    sg=rng.choice([-1,1],size=G0.shape)
    jx=np.roll(f,-1,0)-f; jy=np.roll(f,-1,1)-f; jz=np.zeros_like(f); jz[:,:,1:]=f[:,:,1:]-f[:,:,:-1]
    J=np.stack([jx,jy,jz])
    G0i=G0.copy(); G0i[2,:,:,0]=0            # Gamma_0 lies in int X_sigma in the text; here its part in S_sigma (if any) is dropped from m_f ...
    P=np.abs(sg*G0i+J).sum()+np.abs(f[:,:,0]).sum()
    X_=(G0+dF)%2; X_[2,:,:,0]=(dF)[2,:,:,0]  # ... and from Gamma_0+dF
    worst=min(worst,P-area(X_)); cnt+=1
    # the comparison surface S + dB is the boundary of N_sigma u B: count its area directly
    B=((Y.astype(int)+Om+F0+F)%2==1); b=bd(B); ar=area(b)-int(b[2,:,:,0].sum())+int((1-B[:,:,0].astype(int)).sum())
    assert ar==area(rhs)
print("trials:",cnt," min of P_11(f)-|Gamma_0+dF| =",worst,"(must be >= 0)")
assert worst>=0
print("ALL OK")
