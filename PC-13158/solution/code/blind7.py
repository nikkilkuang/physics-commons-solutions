"""Comparison of the rows L=24 and of the partner levels with N=21 with the predictions that were written before these spectra existed: data/blind/pred3.json (version 5, 16:46 UTC), data/blind/pred6a.json (version 6, 18:24 UTC); pred7.json (predict7.py).
-> data/record7/check_blind24.json.   The fits are not repeated: the data are evaluated at the stored T_c of the prediction.   usage: blind7.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json
from at7 import *
from predtools import value
D=load_diag(); R=load_row(); O={}
for f in ('pred3','pred6a'):
    P=json.load(open(os.path.join(DATA,f'blind/{f}.json'))); O[f]=dict(time=P['time'],rows=[(p['xi'],g,n,k,(value(D,R if g=='row' else D,p['xi'],g,n,k,p['Tc'],p['f0'])-a)/e,value(D,R if g=='row' else D,p['xi'],g,n,k,p['Tc'],p['f0'])-a,e,value(D,R if g=='row' else D,p['xi'],g,n,k,p['Tc'],p['f0'])-b) for p in P['pred'] for g,n,k,a,e,b in p['rows'] if (p['xi'],n) in (R if g=='row' else D)])
f=os.path.join(DATA,'blind/pred7.json')      # partner levels with N=21
if os.path.exists(f):
    from predict7 import yval,M
    P=json.load(open(f)); K=M*M/np.pi; O['pred7']=dict(time=P['time'],rows=[(p['xi'],'odd',M,k,(yval(ODDDATA[p['xi'],M],k,p['Tc'])-a)/e,-(yval(ODDDATA[p['xi'],M],k,p['Tc'])-a)*K,e*K,-(yval(ODDDATA[p['xi'],M],k,p['Tc'])-b)*K) for p in P['pred'] for k,a,e,b in p['rows'] if (p['xi'],M) in ODDDATA])      # differences in units of the scaling dimension
json.dump(O,open(os.path.join(DATA,'record7/check_blind24.json'),'w'))
for f,o in O.items():
    r=[q for q in o['rows'] if q[6]<1e-4]; print(f,o['time'],len(r),'numbers, rms pull %.2f'%np.sqrt(np.mean([q[4]**2 for q in r])),'largest',max(r,key=lambda q:abs(q[4]))[:5]); c=[q for q in r if q[3]=='c']; print('   c:',' '.join(f'{q[0]}:{q[4]:+.1f}' for q in c)) if c else print('   '+'; '.join(f'{k}: '+' '.join(f'{q[0]}:{q[4]:+.1f}' for q in r if q[3]==k) for k in ODD)); print('   without c: rms %.2f'%np.sqrt(np.mean([q[4]**2 for q in r if q[3]!='c'])),'median |difference| %.1e, polynomial %.1e'%(np.median([abs(q[5]) for q in r]),np.median([abs(q[7]) for q in r])))
