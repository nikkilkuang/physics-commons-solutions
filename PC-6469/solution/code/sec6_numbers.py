"""Numbers quoted in Sec. 6 of solution.md that are not in the tables: counts, margins of Lemma 4 for kappa>=2 Omega1, range of validity of Lemma 5, Saturns against rings at equal (kappa,Omega1)."""
import sys,warnings; warnings.filterwarnings('ignore'); from tables6 import *; import foldline as fl; from gg_entropy import sstar_d
jhat=lambda d:(lambda y:pi*y*y/4)((-3+np.sqrt(9+4*4*8*d/pi/4))/2*0+np.array([np.roots([4*pi/8,3*pi/8-d,-d]).max() for d in np.atleast_1d(d)]))      # delta=pi y(3+a)/8, a=y/(1+y): pi y(3+4y)=8 delta(1+y)
def main():
    R,_=ring_rows(); T,_=sat_rows(); rs=[r for t in R if t not in DS for r in R[t]]; rd=[r for t in R if t in DS for r in R[t]]; ss=[r for t in T for r in T[t]]
    for n,L in (('singly spinning rings',rs),('doubly spinning rings',rd),('equilibrium Saturns',ss)):
        A={k:np.array([r[k] for r in L]) for k in ('kap','O1','O2','S','J1','J2','Phi','delta','ratio','m','Sst')}; lim=np.where(A['O2']==0,2*A['O1'],A['O1']); hot=A['kap']>=lim; print('%-24s %d; min Omega1 %.4f; min Phi %.4f; max S/S* %.4f; min J1/Jhat(delta) %.4f'%(n,len(L),A['O1'].min(),A['Phi'].min(),A['ratio'].max(),(A['J1']/jhat(A['delta'])).min()))
        print('    kappa >= 2 Omega1 (Omega1 if J2>0): %d solutions, smallest margin m of Lemma 4: %.4f, largest S/S* there %.3f; kappa below: %d solutions, largest S/S* %.3f, smallest (S*-S)/S* %.3f'%(hot.sum(),A['m'][hot].min() if hot.any() else np.nan,A['ratio'][hot].max() if hot.any() else np.nan,(~hot).sum(),A['ratio'][~hot].max(),1-A['ratio'][~hot].max()))
    saturn_ring(T)
def saturn_ring(T):
    """Saturn against ring at equal (kappa,Omega1), the ring taken from a global fit; largest S/S* on lines of constant Omega1"""
    fl.setrange(.7,4.); n=(12,6); D,L=fl.alldata(),fl.limit_data(); c,res=fl.fit(D,L,n); print('ring fit for the comparison: %d solutions, residual median %.1e, max %.1e'%(len(D),np.median(np.abs(res)),np.abs(res).max())); q=[]; M={}
    for t in T:
        if t in SDS: continue
        for r in T[t]:
            w=r['kap']/r['O1']; M.setdefault(round(r['O1'],3),[]).append(r)
            if .75<w<3.8: P,S,J,E=fl.state(c,n,r['kap'],r['O1']); q.append((r['Phi']/P,r['S']/S,r['Phi'],P,r['kap'],r['O1'],r['share'],r['J1']/J))
    q=np.array(q); i=q[:,0].argmin(); print('Saturns against rings at equal (kappa,Omega1): %d cases, Phi_Saturn/Phi_ring between %.3f and %.3f (smallest at kappa=%.2f, Omega1=%.3f), S_Saturn/S_ring between %.3f and %.3f, J_Saturn/J_ring between %.3f and %.3f'%(len(q),q[:,0].min(),q[:,0].max(),q[i,4],q[i,5],q[:,1].min(),q[:,1].max(),q[:,7].min(),q[:,7].max()))
    m=[]
    for o,l in sorted(M.items()):                                                       # lines on which S/S* passes its maximum
        k=[r['kap'] for r in l]; a=max(l,key=lambda r:r['ratio'])
        if len(l)<5 or max(k)/min(k)<1.3 or a['kap']<min(k)*1.02: continue
        z=max(fl.state(c,n,w*o,o)[1]/fl.Sst(fl.state(c,n,w*o,o)[3],fl.state(c,n,w*o,o)[2]) for w in np.linspace(.72,1.3,60)); m.append((o,a['ratio'],z,a['ratio']/z))
    print('largest S/S* on lines of constant Omega1: Omega1, Saturn, ring, quotient:',' '.join('(%.2f %.3f %.3f %.3f)'%x for x in m)); return q,m
if __name__=='__main__': main()
