"""solution with broken K at xi=1 exactly, on a sequence of resolutions.  usage: at1.py br_file xi K1,Sm1 K2,Sm2 ...   (start: interpolation of the branch to xi)"""
import pickle
from b3 import *
def modes_of(B):
    out={0:{}}
    for f in FIELDS:
        a=B.S.off[f][0]
        for i,m in enumerate(B.S.modes[f]): out[0][(f,)+m]=a+i
    for s in range(1,B.Sm+1):
        T,M=tables(B.S,B.j*s,B.K); d={}
        for f,c in CF:
            a=B.off[s][f][0]
            for i,m in enumerate(M[c]): d[(f,)+m]=B.st[s]+a+i
        out[s]=d
    return out
def transfer(mA,z,mB,N):
    r=np.zeros(N)
    for s in mA:
        if s in mB:
            for k,i in mA[s].items():
                if k in mB[s]: r[mB[s][k]]=z[i]
    return r
def invs(B,z,xi):
    I=B.info(z,xi); return I
if __name__=='__main__':
    D=pickle.load(open(sys.argv[1],'rb')); xi=float(sys.argv[2]); t0=time.time(); o=D['out']; k=[i for i in range(1,len(o)) if (o[i-1][1]-xi)*(o[i][1]-xi)<=0][0]; w=(xi-o[k-1][1])/(o[k][1]-o[k-1][1]); z=o[k-1][2]*(1-w)+w*o[k][2]
    B0=B3(D['n'],D['K'],D['j'],D['Sm'],D['a']); m0=modes_of(B0); tag=sys.argv[1].replace('.pkl','')
    for spec in sys.argv[3:]:
        K,Sm=map(int,spec.split(',')); B=B3(D['n'],K,D['j'],Sm,D['a']); mB=modes_of(B); z=transfer(m0,z,mB,B.N); B.precond(B.part(z,0),xi); t1=time.time(); z,nb,it=B.newton_fix(z,xi,rtol=1e-2,it=15,maxgm=120); I=B.info(z,xi)
        print('n=%d j=%d xi=%.4f K=%d Sm=%d unknowns %d points %dx%d |r| %.1e it %d maxres %.2e DeT %.1e  Vol %.9f <G> %.9f <|A|^2> %.9f Gam [%.6f,%.6f] |A|max^2 %.5f amps %s  t=%.0f'%(D['n'],D['j'],xi,K,Sm,B.N,B.S.N,B.Np,nb,it,I['maxres'],I['DeT'],I['Vol'],I['meanG'],I['meanA2'],I['Gmin'],I['Gmax'],I['Amax2'],' '.join('%.1e'%x for x in I['amps']),time.time()-t0)); sys.stdout.flush()
        np.savez('nosym_%s_K%d_S%d.npz'%(tag,K,Sm),z=z,n=D['n'],K=K,j=D['j'],Sm=Sm,a=D['a'],xi=xi); B0,m0=B,mB
