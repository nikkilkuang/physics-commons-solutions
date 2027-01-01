#!/usr/bin/env python3
"""independent check of src/s1s2.py: at fixed exponent w and fixed width sd of d_n, T follows from two fits with gls.Fit: T = chi2(b free) + (alpha1 - ref)^2/(e1^2 + err^2) - chi2(b = 0), because the model is linear. usage: s1s2_check.py"""
import sys,numpy as np; sys.path.insert(0,'./src'); from gls import Data,Fit
src=open('./src/s1s2.py').read().split('\np=P(X)\n')[0]
for D,Lm,ref,er,q in ((4,24,.2537,.0008,'0.5'),(5,16,.232,.007,'0.5'),(3,24,.3135,.0015,'0.63')):
    sys.argv=['s1s2.py',str(D),'1,0',str(Lm),'0.8',str(ref),str(er),f'q={q}']+(['lo=.066','hi=.026','na=60'] if D==5 else ['lo=.03','hi=.02','na=60']); g={}; exec(compile(src,'s1s2','exec'),g)
    X=g['X']; F=Fit(X,X.select(kmax=.8,Lmin=Lm))
    for w in (1.3,1.5,1.6):
        for sd in (.006,.01,.02):
            g['SD']=(sd,); g['W']=np.array([w-.025,w,w+.025]); p=g['P'](X); T2=p.test(w,2)['T']; o0=F.run(g['T'],w=w,sds=(sd,)); o1=F.run(g['T']+[f'Mi{q}'],w=w,sds=(sd,)); T1=o1['c2']+(o1['alpha']-ref)**2/(o1['err']**2+er**2)-o0['c2']; print(f'd={D} w={w} sd={sd}: T from s1s2.py {T2:+.3f}, from two gls fits {T1:+.3f}')
