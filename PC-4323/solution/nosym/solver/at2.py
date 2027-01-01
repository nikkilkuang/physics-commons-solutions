"""continue the solution with broken K at fixed xi to higher resolution.  usage: at2.py start.npz K1,Sm1 K2,Sm2 ..."""
from at1 import *
D=np.load(sys.argv[1]); t0=time.time(); g=lambda k:int(D[k]); z=D['z']; xi=float(D['xi']); B0=B3(g('n'),g('K'),g('j'),g('Sm'),float(D['a'])); m0=modes_of(B0); tag=sys.argv[1].split('_K')[0].replace('nosym_','')+'_K32_j4_1'
del B0
for spec in sys.argv[2:]:
    K,Sm=map(int,spec.split(',')); B=B3(g('n'),K,g('j'),Sm,float(D['a'])); mB=modes_of(B); z=transfer(m0,z,mB,B.N); B.precond(B.part(z,0),xi); print('set up %.0f s'%(time.time()-t0)); sys.stdout.flush(); z,nb,it=B.newton_fix(z,xi,rtol=1e-2,it=15,maxgm=120); I=B.info(z,xi)
    print('n=%d j=%d xi=%.4f K=%d Sm=%d unknowns %d points %dx%d |r| %.1e it %d maxres %.2e DeT %.1e  Vol %.10f <G> %.10f <|A|^2> %.10f Gam [%.6f,%.6f] |A|max^2 %.5f amps %s  t=%.0f'%(g('n'),g('j'),xi,K,Sm,B.N,B.S.N,B.Np,nb,it,I['maxres'],I['DeT'],I['Vol'],I['meanG'],I['meanA2'],I['Gmin'],I['Gmax'],I['Amax2'],' '.join('%.1e'%x for x in I['amps']),time.time()-t0)); sys.stdout.flush()
    np.savez('nosym_%s_K%d_S%d.npz'%('n%d_j%d'%(g('n'),g('j')),K,Sm),z=z,n=g('n'),K=K,j=g('j'),Sm=Sm,a=float(D['a']),xi=xi); m0=mB; del B
