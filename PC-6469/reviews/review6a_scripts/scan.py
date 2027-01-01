import json,glob,os,numpy as np
B='scratch/review6/solution/data/'; L=[]
for f in glob.glob(B+'*.jsonl'):
    for l in open(f):
        r=json.loads(l)
        if 'Se' in r: L.append((r['ratio'],os.path.basename(f)[:-6],round(r['kap'],4),round(r['O2'],4),r['kerr'],r['xi2'],r['n']))
print(len(L),'limit strings in all files')
fmt=lambda c:[('%.4f'%x[0],x[1],x[2],x[3],'%.1e'%x[4],'%.1e'%x[5],x[6]) for x in c]
print('kerr<1e-3:',*fmt(sorted([x for x in L if x[4]<1e-3],reverse=True)[:5]),sep='\n  ')
print('kerr<1e-3, xi2<.01:',*fmt(sorted([x for x in L if x[4]<1e-3 and x[5]<.01],reverse=True)[:5]),sep='\n  ')
print('same, Omega2=0:',*fmt(sorted([x for x in L if x[4]<1e-3 and x[5]<.01 and x[3]==0],reverse=True)[:3]),sep='\n  ')
print('kerr<4e-3:',*fmt(sorted([x for x in L if x[4]<4e-3],reverse=True)[:5]),sep='\n  ')
# linear continuation to kappa=0 of the lines marked >= in 6.4
q=[(t,r) for t,M in json.load(open(B+'rows_rings.json'))['rows'].items() for r in M]
ok=lambda r:r['kerr']<1e-3 and r['xi2']*min(1,r['S']**(1/3))**2<.01
for o1,o2 in ((1.03,1.25),(1.05,1.25),(1.05,1.3),(1.07,1.3),(1.1,1.3),(1.3,1.4),(1.2,1.4)):
    c=sorted({round(r['kap'],4):r['ratio'] for t,r in q if ok(r) and abs(r['O1']-o1)<6e-4 and abs(r['O2']-o2)<1e-4}.items())
    if len(c)<4: print(o1,o2,len(c)); continue
    k=np.array([x[0] for x in c]); y=np.array([x[1] for x in c]); e=[float(np.polyval(np.polyfit(k[:n],y[:n],1),0)) for n in (3,5,8) if n<=len(k)]; print((o1,o2),'coldest kappa %.3f ratio %.4f; linear to kappa=0 from 3,5,8 points:'%(k[0],y[0]),[round(v,3) for v in e])
