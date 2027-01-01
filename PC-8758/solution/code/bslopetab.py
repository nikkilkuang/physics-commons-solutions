#!/usr/bin/env python3
"""alpha as a function of a given slow amplitude b (the same in both models), for every dimension -> solution/tables/bslope.txt (markdown), solution/tables/headline_bs.json
 The term b k^p is subtracted from ln P with a fixed b, then form (a) is fitted. p as in the measurement of b (section 10c): 0.77 (d=2), 0.63 (d=3), 0.5 (d>=4); other exponents for d>=4 only in the json file (keys d4s35, d4s70, ...).
 dl: change of -2 ln L (restricted likelihood) against b = 0 with the exponent w and the width of the random mode term d_n of the fit with b = 0 (full review, O10: chi^2 jumps when the width changes on its grid). need: amplitude that the published value (or 1/d) requires. measured: tables/headline_slow.json. usage: bslopetab.py"""
import sys,os,json,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
T='./solution/tables/'; PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14); BS=(-.1,0,.05,.1,.2,.3,.4)
CFG={2:('1,0',32,(.77,),(.3869,.0004)),3:('1,0',24,(.63,),(.3135,.0015)),4:('1,0',24,(.5,.35,.7),(.2537,.0008)),5:('1,0',16,(.5,.35,.7),(.232,.007)),6:('1,0',12,(.5,.35,.7),(.197,.008))}
slow=json.load(open(T+'headline_slow.json')); r={}; rows=[]
for D,(ms,Lm,ps,pub) in CFG.items():
    if D==6 and not os.path.exists(T+'headline_d6.json'): continue
    X=Data(D,ms.split(','),[8,12,16,24,32,48,64,96,128,192,256]); R=X.select(kmax=.8,Lmin=Lm); F=Fit(X,R); y0=F.y.copy()
    for ip,p in enumerate(ps):
        q=[]
        for b in (BS if ip==0 else (0,.1,.3)): F.y=y0-b*F.k**p; F.yw=F.Q@F.y; o=F.run(PT,sds=SD); q.append((o['alpha'],o['err'],o['c2'],o['w'],o['sd']))
        q=np.array(q); w0,sd0=q[list(BS if ip==0 else (0,.1,.3)).index(0),3:5]; dl=[]
        for b in (BS if ip==0 else (0,.1,.3)): F.y=y0-b*F.k**p; F.yw=F.Q@F.y; dl.append(F.run(PT,w=float(w0),sds=(float(sd0),))['reml'])
        dl=np.array(dl); bs=np.array(BS if ip==0 else (0,.1,.3)); s,c=np.polyfit(bs,q[:,0],1); i0,i1=list(bs).index(0),list(bs).index(.1); e=q[i0,1]; a1=q[i1,0]
        z=dict(p=p,a0=round(q[i0,0],5),e0=round(e,5),slope=round(s,4),a1=round(a1,5),e1=round(q[i1,1],5),dev1=round((a1-1/D)/q[i1,1],2),pub1=round((pub[0]-a1)/np.hypot(pub[1],q[i1,1]),2),need_pub=round((pub[0]-c)/s,3),eneed_pub=round(float(np.hypot(pub[1],e)/s),3),need_bound=round((1/D-c)/s,3),eneed_bound=round(e/s,3),c2=[round(v,1) for v in q[:,2]],dl=[round(float(v-dl[i0]),1) for v in dl]); r[f'd{D}'+('' if ip==0 else f's{round(100*p)}')]=z
        if ip: continue
        m=slow.get(f'd{D}'); meas=f"{m['b']:+.3f}({1000*m['eb']:.0f})" if m else 'not measured'
        rows.append(f"| {D} | {p} | {q[1,0]:.4f} + {s:.3f} b, error {e:.4f} | {z['dl'][2]:+.1f}, {z['dl'][3]:+.1f}, {z['dl'][4]:+.1f}, {z['dl'][5]:+.1f} | {pub[0]}({round(pub[1]*10**len(str(pub[0]).split('.')[1])):.0f}): b = {z['need_pub']:+.3f}({1000*z['eneed_pub']:.0f}) | "+(f"b = {z['need_bound']:+.3f}({1000*z['eneed_bound']:.0f})" if D>3 else '-')+f" | {meas} |")
open(T+'bslope.txt','w').write('| d | exponent of the slow term | alpha for given b | change of -2 ln L for b = 0.05, 0.1, 0.2, 0.3 (w and the width of d_n fixed) | amplitude needed for the published value | amplitude at which alpha = 1/d | measured amplitude (skewness and powers) |\n|---|---|---|---|---|---|---|\n'+'\n'.join(rows)+'\n'); json.dump(r,open(T+'headline_bs.json','w'),indent=1); print(open(T+'bslope.txt').read()); print({k:(v['need_pub'],v['eneed_pub'],v['a1'],v['e1']) for k,v in r.items()})
