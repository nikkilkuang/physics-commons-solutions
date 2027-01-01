"""Pointwise test of the bounds in the proof of Lemma 15.8: Q = E(U^+u)-E(U^)-DE(U^)u with the exact nonlinear map of exact_map.py (linear part by a complex step), against the pointwise form of the bounds,
for random polynomial perturbations u of degree <= 6 and all combinations of the fields (h,f,a). All quotients must be <= 1 (some bounds are attained; rounding of Q: about 1e-3 relative for the smallest terms).
usage: test_quadratic.py [amplitude]"""
from exact_map import *; from galerkin import MAIN
amp=float(sys.argv[1]) if len(sys.argv)>1 else 1e-3; D=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data.npz')); rng=np.random.default_rng(3); B=UB(MAIN,6,11); G=CGrid.quad(44,nmax=D['Y'].n); p=Point(D,G,slice(None)); Y=p.Y.f; Gm,dG,gi,_=p.bg['conn']; fr=lambda x: np.sqrt((x**2).reshape(-1,x.shape[-1]).sum(0))
u=[jet(F,G,slice(None)) for F in random_fields(B,rng.standard_normal(B.N))]; h,f,a,q=p.fields(u); up=lambda t,k: es(','.join('%s%sN'%('ijkl'[m],'abcd'[m]) for m in range(k))+','+'abcd'[:k]+'N->'+'ijkl'[:k]+'N',*[Y]*k,t)      # components in the frame e_i
def cov2(t):
    n=t.d-es('dabN,dcN->abcN',Gm,t.f)-es('dacN,bdN->abcN',Gm,t.f); dn=t.dd-es('edabN,dcN->eabcN',dG,t.f)-es('dabN,edcN->eabcN',Gm,t.d)-es('edacN,bdN->eabcN',dG,t.f)-es('dacN,ebdN->eabcN',Gm,t.d)
    return n,dn-es('deaN,dbcN->eabcN',Gm,n)-es('debN,adcN->eabcN',Gm,n)-es('decN,abdN->eabcN',Gm,n)
hess=lambda s: s.dd-es('cabN,cN->abN',Gm,s.d); nab1=lambda t: t.d-es('cabN,cN->abN',Gm,t.f)
nh,nnh=cov2(h); h0=fr(up(h.f,2)); h1=fr(up(nh,3)); h2=fr(up(nnh,4)); f0=abs(f.f); f1=fr(up(f.d,1)); f2=fr(up(hess(f),2)); a0=fr(up(a.f,1)); a1=fr(up(nab1(a),2)); top=1/(h0**2+16*f0**2)**.5      # normalised: |T|=1 at every point
zero=p.zero; z=p.z.f; z2=z*z; xi=up(p.ph.d,1); x=fr(xi); A_=up(p.A.f,1); A=fr(A_); F_=up(hess(p.ph),2); Fo=abs(np.linalg.eigvalsh(np.moveaxis(F_,2,0))).max(1); DA=up(nab1(p.A),2); Gs=.5*(DA+np.swapaxes(DA,0,1))-xi[:,None]*A_[None]-A_[:,None]*xi[None]; g3=fr(Gs)
def frame(R): r1,r2,r3,r4=R; return up(r1,2),r2,up(r3,1),r4
null=lambda t: J(0*t.f,0*t.d,0*t.dd); base=frame(nonlinear(p.g,p.ph,p.A,zero,p.bg)); Ric=base[0]+1.5*xi[:,None]*xi[None]+(2*z**3-1.5*z**4)*I3[:,:,None]-6*z2*A_[:,None]*A_[None]; ev=np.linalg.eigvalsh(np.moveaxis(Ric,2,0)); K=abs(.5*ev.sum(1)[:,None]-ev).max(1); rR=fr(base[0]); r3=fr(base[2])
print('points %d; size of the residual at the points: Ric %.1e, curl %.1e'%(len(z),rR.max(),r3.max())); worst=0.
for ch,cf,ca in ((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)):
    e=amp/np.max(1/top); H,f_,a_=h*(e*ch),f*(e*cf),a*(e*ca); q_=q*(e*ca); k=1e-30; c=lambda t: J(1j*k*t.f,1j*k*t.d,1j*k*t.dd)
    full=frame(nonlinear(p.g+H,p.ph+f_,p.A+a_,q_,p.bg)); lin=frame([r.imag/k for r in nonlinear(p.g+c(H),p.ph+c(f_),p.A+c(a_),c(q_),p.bg)]); Q=[s-b-l for s,b,l in zip(full,base,lin)]
    n0,n1,n2=[e*ch*v for v in (h0,h1,h2)]; g0,g1,g2=[e*cf*v for v in (f0,f1,f2)]; b0,b1=[e*ca*v for v in (a0,a1)]; o=1/(1-n0); e2=np.exp(2*g0); e4=np.exp(4*g0)-1; V1=abs(-6*z**3+6*z**4); V2=abs(18*z**3-24*z**4)+e4*(18*z**3+24*z**4); T2=abs(18*z**3-32*z**4)+e4*(18*z**3+32*z**4); q2,q3=2**.5,3**.5
    B1=.5*n0*o*n2+4*K*n0**2*o+2.25*o**2*n1**2+1.5*(g0*x*n1+2*g0*Fo*n0+2*g1*n0*x)+1.5*g1**2+q3/2*g0**2*V2+g0*(V1+g0*V2)*n0+6*z2*(2*g0**2*e2*A**2+4*g0*e2*A*b0+e2*b0**2)+6.5*rR*n0
    B2=.5*n0**2*o*Fo+.5*n0*o*g2+1.5*g0*x*g1+.25*g0**2*T2+2*z2*(2*g0**2*e2*A**2+2*g0*e2*(2*A*b0+n0*A**2)+e2*o*(b0**2+2*n0*A*b0+n0**2*A**2))
    B3=1.6*n0**2*2*z2*A+1.87*n0*q2*b1+2*z2*(2*g0**2*e2*A+2*g0*e2*b0)+1.87*n0*r3; B4=o*n0*b1+n0**2*o*g3+1.33*n1*b0+2.9*n0*n1*A+2*o*(g1*b0+n0*x*b0+n0*g1*A)
    out=[]
    for Qk,b in zip(Q,(B1,B2,B3,B4)): v=fr(Qk); m=b>1e-12; out.append((v[m]/b[m]).max() if m.any() else 0.)
    print('(h,f,a) switched on: %s   largest |Q|/bound: Ric %.3f  phi %.3f  curl %.3f  div %.3f'%((ch,cf,ca),*out)); worst=max(worst,*out)
print('largest quotient %.4f'%worst)
