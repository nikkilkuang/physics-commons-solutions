#!/usr/bin/env python3
"""alpha of the models with weak evaporation, fitted alone, against the models without evaporation: form (a), form (b2), and free amplitudes of all fast terms (k^2, k^4, k^(2-2alpha), with the two higher cubic terms); same window for all.
 -> solution/tables/evtab.txt and headline_ev.json (keys d2, d3, d4e6, d4e5, d5: a, ea, c2a, b2, eb2, c2b2, ff, eff, c2ff; pa, epa, pb2, epb2 for the models without evaporation). usage: evtab.py [N processes]"""
import sys,json; from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'./src')
C=[('d2',2,'1/32','0e5,1e5',32),('d3',3,'1/32','0e5,1e5',24),('d4e6',4,'1/64','0e6,1e6',16),('d4e5',4,'1/32','0e5,1e5',16),('d5',5,'1/64','0e6,1e6',12)]
PT=['i2','i4~.05','cw','c4~.3','iw~.1']; FF=['i2','i4','cw','c4~.3','iw','q~.3','h~.3']; SD=(.0025,.005,.0075,.01,.015,.02,.03,.05,.07,.1,.14)
def one(c):
    from gls import Data,Fit
    k,D,p,ms,Lm=c; X=Data(D,ms.split(','),[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=.8,Lmin=Lm)); r={}
    for n,T in (('a',PT),('b2',PT+['i0.5~.3']),('ff',FF)): o=F.run(T,sds=SD); r.update({n:float(o['alpha']),'e'+n:float(o['err']),'c2'+n:round(float(o['c2']),1),'nd'+n:int(o['nd'])})
    return k,r
if __name__=='__main__':
    T='./solution/tables/'; REF={2:'0.3869(4)',3:'0.3135(15)',4:'',5:''}
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv)>1 else 2) as ex: O=dict(ex.map(one,C))
    f=lambda a,e: f'{a:.4f}({1e4*float(format(e,".4f")):.0f})'; L=['| d | p- | (a), without evaporation | (a), with evaporation | (b2), without | (b2), with evaporation | fast terms free, with evaporation | known or published |','|---|---|---|---|---|---|---|---|']
    for k,D,p,ms,Lm in C:
        h=json.load(open(T+f'headline_d{D}.json')); r=O[k]; r.update(pa=h['protocol']['alpha'],epa=h['protocol']['err'],pb2=h['k05_03']['alpha'],epb2=h['k05_03']['err'],Lmin=Lm)
        L.append(f"| {D} | {p} | {f(r['pa'],r['epa'])} | {f(r['a'],r['ea'])}; {r['c2a']:.0f}/{r['nda']} | {f(r['pb2'],r['epb2'])} | {f(r['b2'],r['eb2'])}; {r['c2b2']:.0f}/{r['ndb2']} | {f(r['ff'],r['eff'])}; {r['c2ff']:.0f}/{r['ndff']} | {REF[D]} |")
    open(T+'evtab.txt','w').write('\n'.join(L)+'\n'); json.dump(O,open(T+'headline_ev.json','w'),indent=1); print('\n'.join(L))
