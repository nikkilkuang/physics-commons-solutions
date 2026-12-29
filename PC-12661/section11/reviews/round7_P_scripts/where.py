import numpy as np, sys
import geom as G, solve as S
for mf,sf,T in ((sys.argv[1],sys.argv[2],float(sys.argv[3])),):
    s=S.Dom(mf); par=S.params(T=T); d=np.load(sf); f,rho,logN=d['f'],d['rho'],d['logN']; N=np.exp(logN[s.t].mean(1)); g=s.grad(f); S2=N**2/s.e2c*(g**2).sum(1); S2[~s.tin]=0
    o=np.argsort(-S2)[:6]; hel=np.sqrt(s.a)
    for j in o: print('S=%.3f at (%.4f,%.4f) d1=%.4f d2=%.4f dc=%.4f b=%.4f h=%.4f f=%s bn=%s'%(np.sqrt(S2[j]),*s.c[j],G.d1(s.c[j:j+1])[0],G.d2(s.c[j:j+1])[0],G.dc(s.c[j:j+1])[0],s.bc[j],hel[j],np.round(f[s.t[j]],4),np.round(s.bn[s.t[j]],4)))
    ds=np.minimum(G.d1(s.c),G.d2(s.c))
    for a,b_ in ((0,.02),(.02,.05),(.05,.1),(.1,.2),(.2,.4),(.4,1),(1,30)):
        k=(ds>=a)&(ds<b_)&s.tin
        if k.any(): print('  dist to Sigma in [%.2f,%.2f): max S = %.3f   median S = %.3f'%(a,b_,np.sqrt(S2[k].max()),np.sqrt(np.median(S2[k]))))
