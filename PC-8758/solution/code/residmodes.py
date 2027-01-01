# d=4, L=24..128 (and 192): fit of all modes (n0=1000) with the two higher cubic terms; where is the excess of chi^2? whitened residuals cannot be assigned to modes, so for every mode the slope residual between L=96 and 128 is used
import sys,numpy as np; sys.path.insert(0,'./src'); from gls import Data,Fit
LX=int(sys.argv[1]) if len(sys.argv)>1 else 128
X=Data(4,['1','0'],[L for L in (24,32,48,64,96,128,192) if L<=LX],n0=1000.); qh=['q~.3','h~.3']; SD=(.0025,.005,.0075,.01,.015,.02)
# fit with the limited selection, then predict ln P(128)/P(96) for every mode (s_n cancels; d_n neglected: its effect is (16/96)^1.5-(16/128)^1.5=.024 times .0075)
F=Fit(X,X.select(kmax=.8,Lmin=24)); o=F.run(['i2','i4~.05','cw','c4~.3','iw~.1','i0.5~.3']+qh,sds=SD); w=o['w']; P=dict(zip(o['nm'],o['p'])); print('limited: alpha',round(o['alpha'],4),'chi2',round(o['c2']),o['nd'])
def f(m,n2,K4,K6,L):
    k=2*np.pi*np.sqrt(n2)/L; g=lambda t: P[f'{t}[{m}]']
    return 2*o['alpha']*np.log(L/16)+g('i2')*k**2+g('i4')*k**4+g('cw')*K4*k**w+g('c4')*K4*k**4+g('iw')*k**w+g('i0.5')*k**.5+g('q')*K4**2*k**(2*w)+g('h')*K6*k**4
pairs=[(96,128)]+([(128,192)] if LX>=192 else [])
for L1,L2 in pairs:
    for m in ('1','0'):
        if (m,L2) not in X.sets: continue
        a={i:j for j,i in enumerate(X.idx[(m,L1)])}; b={i:j for j,i in enumerate(X.idx[(m,L2)])}; I=np.array([i for i in a if i in b and 2*np.pi*np.sqrt(X.n2[i])/L1<=.8001]); n2,K4,K6=X.n2[I],X.K4[I],X.K6[I]; mx=np.array([max(X.orbs[i]) for i in I])
        ja=[a[i] for i in I]; jb=[b[i] for i in I]; d=X.y[(m,L2)][jb]-X.y[(m,L1)][ja]-(f(m,n2,K4,K6,L2)-f(m,n2,K4,K6,L1)); e=np.sqrt(X.e[(m,L2)][jb]**2+X.e[(m,L1)][ja]**2); z=d/e
        print(f'\nm={m} {L1}->{L2}: {len(I)} modes; mean residual in % and chi2/n (errors of single modes) by class')
        def show(nm,M): 
            if M.sum()>2: W=1/e[M]**2; print(f"  {nm:26s} n={M.sum():3d} weighted mean {100*(d[M]*W).sum()/W.sum():+.3f} % (single-mode error of the mean, uncorrelated {100/np.sqrt(W.sum()):.3f}), chi2/n {np.mean(z[M]**2):.2f}, about its mean {np.mean(((d[M]-(d[M]*W).sum()/W.sum())/e[M])**2):.2f}, typical error {100*np.median(e[M]):.2f} %")
        for lo,hi in ((0,16),(16,36),(36,66.5),(66.5,100),(100,125),(125,150)): show(f'{lo}<|n|^2<={hi}',(n2>lo)&(n2<=hi))
        big=n2>66.5
        for lo,hi in ((0,6),(6,8),(8,10),(10,13)): show(f'|n|^2>66, {lo}<max n_i<={hi}',big&(mx>lo)&(mx<=hi))
        for lo,hi in ((-.3,-.15),(-.15,-.05),(-.05,.05),(.05,.2),(.2,.6)): show(f'|n|^2>66, {lo}<K4<={hi}',big&(K4>lo)&(K4<=hi))
