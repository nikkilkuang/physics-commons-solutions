"""the one-U(1) horizon H_6 at xi=1 (K-invariant) with the same code, same format as the solution with broken K"""
import pickle
from at1 import *
D=pickle.load(open('kb_n6_K32.pkl','rb')); r=D['rec']; k=min(range(len(r)),key=lambda i:abs(r[i][0]-1)); print('start from xi=%.5f'%r[k][0]); u=r[k][1]; K0=D['K']; B0=B3(6,K0,4,0,D['a']); z=np.r_[u]; assert len(z)==B0.N; m0=modes_of(B0); xi=1.0
for K in (K0,48,64):
    B=B3(6,K,4,0,D['a']); mB=modes_of(B); z=transfer(m0,z,mB,B.N); B.precond(B.part(z,0),xi); z,nb,it=B.newton_fix(z,xi,rtol=1e-2,it=15,maxgm=60); I=B.info(z,xi); m0=mB
    print('H_6: xi=1 K=%d unknowns %d |r| %.1e it %d maxres %.2e DeT %.1e  Vol %.10f <G> %.10f <|A|^2> %.10f Gam [%.6f,%.6f] |A|max^2 %.5f'%(K,B.N,nb,it,I['maxres'],I['DeT'],I['Vol'],I['meanG'],I['meanA2'],I['Gmin'],I['Gmax'],I['Amax2'])); sys.stdout.flush()
np.savez('H6_K64.npz',z=z,n=6,K=64,j=4,Sm=0,a=D['a'],xi=xi)
