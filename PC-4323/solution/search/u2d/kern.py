"""small branches near beta_k in the class D_n: kern.py n k delta ntry : solves at beta_k-+delta from random directions in the kernel; prints the distinct solutions; the not rotationally symmetric ones are stored in st/k{k}n{n}m_*.npz (beta < beta_k) and st/k{k}n{n}p_*.npz (beta > beta_k)"""
import sys; from auto import *
n,k0,dl,nt_=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); B=U2(n,24,20,.6); b0=k0*(k0+2)/2; U0=B.round(); J=B.jac(U0,b0); s=np.abs(J).max(1); uu,ss,vt=sl.svd(J/s[:,None]); nk=int((ss<1e-9).sum()); K=vt[-nk:]; K=K/np.abs(K[:,B.N:2*B.N]).max(1)[:,None]; print('n=%d k=%d: kernel dimension %d, next singular value %.1e'%(n,k0,nk,ss[-nk-1])); rng=np.random.default_rng(0); sols=[]; cnt={-1:0,1:0}
for sg in (-1,1):
    b=b0+sg*dl
    for j in range(nt_):
        c=rng.standard_normal(nk); c/=np.linalg.norm(c); 
        if nk==1: c=np.array([(-1.)**j])
        a=dl*rng.uniform(.05,1.2)/b0**.5 if k0%2==0 else np.sqrt(dl)*rng.uniform(.1,.8); U,_,nd,it,_,_=newton(B,U0+a*(c@K),b,it=12)
        if nd<1e-8:
            I=B.info(U); G=np.exp(B.split(U)[1])
            if I['Gmax']/I['Gmin']>1.003 and I['Gmax']/I['Gmin']<2 and not any(abs(I['V']-q[1]['V'])<1e-9 and (abs(I['ax0']-q[1]['ax0'])<1e-6 or abs(I['ax0']-q[1]['ax1'])<1e-6) and q[0]==sg for q in sols): sols.append((sg,I,U,b)); y=np.array([1.]); rad=np.ptp(U[:B.N].reshape(B.Nr,B.Na),1).max()<1e-7; print('  beta %.3f'%b,fmt(I),'radial' if rad else 'not radial',flush=True); cnt[sg]+=not rad; rad or save('k%dn%d%s'%(k0,n,'m' if sg<0 else 'p'),cnt[sg]-1,B,U,b)
