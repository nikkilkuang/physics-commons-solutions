"""Limit Omega1 -> 1 of the singly spinning rings (Sec. 6.6 of solution.md): one joint fit of all stored solutions with e=Omega1-1 < emax,
    e Phi(kappa,e) = sum_ij c_ij T_i(t) e^j ,  t = log kappa scaled to [-1,1],   S = -2 pi dPhi/dkappa,   J1 = -dPhi/de,
by linear least squares in the relative errors of Phi, S and J1.  In the limit e Phi -> f(kappa), e^2 J1 -> f, e S -> -2 pi f' and, since S*(q) -> pi (E-J1),
    S/S* -> 2|f'|/(2 f + kappa |f'|).
usage: limit.py [emax nk ne]    prints fit quality, hold-out tests and the limit table"""
import sys,warnings; warnings.filterwarnings('ignore'); from tables6 import *
C=np.polynomial.chebyshev; KR=(.58,4.7)
def tt(k): return (2*np.log(np.asarray(k)/KR[0])/np.log(KR[1]/KR[0])-1)
DT=2/np.log(KR[1]/KR[0])
def design(k,e,nk,ne):
    """rows for Phi, S, J1"""
    T=C.chebvander(tt(k),nk); dT=np.stack([C.chebval(tt(k),C.chebder(np.eye(nk+1)[i])) if i else 0*np.asarray(k,float) for i in range(nk+1)],-1)*DT; j=np.arange(ne+1); E=np.asarray(e)[:,None]**(j-1.); dE=(j-1)*np.asarray(e)[:,None]**(j-2.)
    k=np.asarray(k)[:,None]; m=lambda A,B:np.einsum('ni,nj->nij',A,B).reshape(len(A),-1); return m(T,E),-2*pi/k*m(dT,E),-m(T,dE)
def fit(D,nk,ne):
    A=np.concatenate([a/d[:,None] for a,d in zip(design(D[:,0],D[:,1],nk,ne),D[:,2:5].T)]); return np.linalg.lstsq(A,np.ones(len(A)),rcond=1e-13)[0]
def test(D,c,nk,ne): return [(a@c)/d-1 for a,d in zip(design(D[:,0],D[:,1],nk,ne),D[:,2:5].T)]
def lim(k,c,nk,ne):
    k=np.asarray(k,float); f=C.chebval(tt(k),c.reshape(nk+1,ne+1)[:,0]); g=C.chebval(tt(k),C.chebder(c.reshape(nk+1,ne+1)[:,0]))*DT/k; return f,-2*pi*g,2*abs(g)/(2*f+k*abs(g))
def data_(emax,kmax=4e-4,xmax=2.):
    R,l=ring_rows(); D=np.array([(r['kap'],r['O1']-1,r['Phi'],r['S'],r['J1'],r['kerr'],r['xi2'],r['ratio']) for t in R for r in R[t] if r['O2']==0 and t not in DS and r['O1']-1<emax and KR[0]<r['kap']<KR[1] and r['kerr']<kmax and r['xi2']<xmax]); return np.unique(np.round(D,12),axis=0)
if __name__=='__main__':
    emax,nk,ne=(float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (.35,12,4); D=data_(emax); c=fit(D,nk,ne); q=lambda r:' '.join('%s median %.0e 95%% %.0e max %.0e;'%(n,np.median(abs(v)),np.quantile(abs(v),.95),abs(v).max()) for n,v in zip(('Phi','S','J1'),r))
    print('%d solutions with Omega1-1<%.2f, kappa %.2f..%.2f, smallest Omega1-1 %.4f; %d coefficients; relative residuals: %s'%(len(D),emax,D[:,0].min(),D[:,0].max(),D[:,1].min(),len(c),q(test(D,c,nk,ne))))
    for cut in (.06,.09): h=D[:,1]<cut; c2=fit(D[~h],nk,ne); print('  fit without the %d solutions with Omega1-1<%.2f predicts them with: %s'%(h.sum(),cut,q(test(D[h],c2,nk,ne))))
    ks=np.array([.7,.8,.9,1.,1.1,1.2,1.3,1.5,1.7,1.9,2.1,2.3,2.6,3.,3.6,4.5]); alt=[(fit(D[D[:,1]<em],a,b),a,b) for em,a,b in ((emax,10,3),(emax,12,3),(emax,14,4),(emax,14,5),(.25,12,3),(.25,12,4))]; V=np.array([lim(ks,*z) for z in [(c,nk,ne)]+alt]); s=V.max(0)-V.min(0)
    print('|  κ  | f | e S → | S/S* → | spread of S/S* over 7 fits | membrane: f_K | membrane: S/S* |')
    for i,k in enumerate(ks): print('| %.2f | %.4f | %.4f | %.3f | %.3f | %s |'%(k,V[0,0,i],V[0,1,i],V[0,2,i],s[2,i],'%.4f | %.3f'%(pi*(1-k*k/4)**2/16,4*k/(4+k*k)) if k<2 else '– | –'))
    kk=np.linspace(.62,4.5,400); L=lim(kk,c,nk,ne)[2]; print('largest limit value %.3f at kappa=%.2f'%(L.max(),kk[L.argmax()]))
    from limit_table import line; Z=[r for r in line(0.) if 1.05<r['kap']<4.4]; k=np.array([r['kap'] for r in Z]); F,Se,_=lim(k,c,nk,ne)          # against the direct solutions of the limit problem
    print('extrapolation of the finite rings against the direct limit solutions (nullsolve.py):'); [print('   kappa %.3f: f %.5f / %.5f (%+.1e), Se %.5f / %.5f (%+.1e)'%(a,x,r['fI'],x/r['fI']-1,y,r['Se'],y/r['Se']-1)) for a,x,y,r in zip(k,F,Se,Z)]
