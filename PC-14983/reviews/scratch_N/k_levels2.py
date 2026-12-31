import mpmath as mp, random, sys
import importlib.util
spec=importlib.util.spec_from_file_location('kl','reviews/scratch_N/k_levels.py'); kl=importlib.util.module_from_spec(spec); spec.loader.exec_module(kl)
mp.mp.dps=1200
import types
def test(l,eta,delta,seed,nturn=2):
    rnd=random.Random(seed)
    th={k:mp.mpf(rnd.uniform(-delta,delta)) for k in ['M','S1','I','Ip','S2','Mp']}
    consts={}
    for v,cs in dict(I=['f12','f1','out','f23'],Ip=['f23','f12','out','f2'],S1=['f1','f12'],S2=['f23','f2'],M=['f1'],Mp=['f2']).items():
        for c in cs: consts[(v,c)]=mp.mpf(rnd.uniform(0.3,3))
    w,w2,wp,wp2,geo=kl.run(l,eta,th,consts)
    n=6*nturn+2
    a=kl.follows(w[:n],kl.cyc_g) and len(w)>=n
    ds=[o[1]-geo['x1'] for o in w[:n] if o not in(None,'hit') and o[0]=='S2Ip']
    a2=len(ds)>=2 and all(ds[i+1]<ds[i] for i in range(len(ds)-1)) and all(q>0 for q in ds)
    b=all(o not in(None,'hit') and o[0]==['IS2','S2Ip','IpI'][i%3] for i,o in enumerate(w2[:3*4])) and len(w2)>=12
    c=kl.follows(wp[:n],kl.cyc_gp_b) and len(wp)>=n
    dsp=[geo['wS1']-0+o[1]-geo['wS1'] if False else o[1] for o in wp[:n] if o not in(None,'hit') and o[0]=='IS1']
    d=all(o not in(None,'hit') and o[0]==['S1Ip','IS1','IpI'][i%3] for i,o in enumerate(wp2[:12])) and len(wp2)>=12
    return a and a2,b,c,d
print('l=(3,1,4)',test((3,1,4),60,0.0,1))
rnd=random.Random(5)
bad=0;n=0;import time;t0=time.time()
while time.time()-t0<35:
    while True:
        l=[mp.e**mp.mpf(rnd.uniform(-1.0,1.0)) for _ in range(3)]
        if l[2]**2>1.1*l[0]*l[1] and l[0]**2>1.1*l[1]*l[2]: break
    r=test(l,150,0.001,n); n+=1
    if not all(r): bad+=1; print('BAD',[mp.nstr(v,6) for v in l],r, 'coeffs',[mp.nstr(v,4) for v in (l[2]/l[1]-1,l[2]**2/(l[0]*l[1])-1,l[0]/l[1]-1,l[0]**2/(l[1]*l[2])-1)])
print('tests',n,'bad',bad)
for l in [(3,1,mp.mpf('1.6')),(mp.mpf('1.6'),1,3),(1,2,mp.mpf('1.2')),(mp.mpf('0.7'),1,mp.mpf('0.8')),(mp.mpf(1),mp.mpf('0.99'),mp.mpf('0.98'))]:
    print('outside Lambda',[mp.nstr(mp.mpf(v),4) for v in l],test(l,150,0.0,7), 'A1,A2:',mp.nstr(mp.log(l[2]**2/(mp.mpf(l[0])*l[1])),4),mp.nstr(mp.log(l[0]**2/(mp.mpf(l[1])*l[2])),4))
