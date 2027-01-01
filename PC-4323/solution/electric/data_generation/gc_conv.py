"""convergence in N for several reference metrics.  usage: gc_conv.py start.npz sgn beta c,kappa1/kappa2/... N1:P1,N2:P2 tag"""
import sys; from gsolc import *
V=np.load('simplex_%s.npy'%sys.argv[2]); bt=float(sys.argv[3]); c,ks=sys.argv[4].split(','); c=float(c); ks=[float(k) for k in ks.split('/')]; t0=time.time(); f=sys.argv[1]; first=True
for a in sys.argv[5].split(','):
    N,P=[int(x) for x in a.split(':')]; B=GSC('simplex',N,P); z=B.embed_file(f)
    for k in (ks if first else ks[-1:]): B.setref_peaks(V,k,c); z,_,nb,it,rn=newton(B,z,pot_beta,bt,tol=1e-11,it=14)
    first=False; print('N %d c %.1f kappa %.2f it %d %.0e |R| %.3e'%(N,c,k,it,nb,rn),fmt(B.info(z,pot_beta(bt))),'t=%.0f'%(time.time()-t0)); print('    ',B.spec(z),flush=True); f='gc_%s_N%d.npz'%(sys.argv[6],N); np.savez(f,z=z,s=bt,N=N,group='simplex',kap=k,c=c,cached=1)
