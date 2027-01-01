"""picks among the solutions st/PREFIX_*.npz of search.py (n=1) the one with a given ratio max Gamma/min Gamma (tolerance 0.002), turns it if necessary (w -> -w) so that Gamma(w=1)-Gamma(w=-1) has the given sign, and writes st/NAME.npz: pick.py PREFIX ratio sign NAME"""
import sys,glob; from br import *
for f in sorted(glob.glob('st/%s_*.npz'%sys.argv[1])):
    d,B=load(f); U=d['U']; b=float(d['b']); I=B.info(U)
    if abs(I['Gmax']/I['Gmin']-float(sys.argv[2]))<2e-3:
        if (I['ax0']-I['ax1'])*float(sys.argv[3])<0: U=np.concatenate([B.interp(q,B.R,np.pi-B.A) for q in B.split(U)]+([-U[-1:]] if B.mul else [])); U,b,nd,k,_,_=newton(B,U,b); print('turned: it %d %.0e'%(k,nd))
        save('tmp',0,B,U,b); os.replace('st/tmp_000.npz','st/%s.npz'%sys.argv[4]); print(f,fmt(B.info(U))); sys.exit(0)
print('no solution with this ratio'); sys.exit(1)
