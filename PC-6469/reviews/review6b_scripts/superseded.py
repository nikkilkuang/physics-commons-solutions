"""solutions that the tables do not use (superseded/, unattached runs, CHECK runs): estimate S/S* from the nearest used solution (trapezoidal first law over the small distance) and look for values above the quoted maxima"""
import sys,os,json,glob,re; sys.path.insert(0,'reviews/review6b_scripts'); sys.argv=['x','scratch/review6/solution/data']; from own import *
W='scratch/r6b/'; U={'ring':[dict(r,t=t) for t,L in json.load(open(W+'rings_own.json')).items() for r in L],'sat':[dict(r,t=t) for t,L in json.load(open(W+'sats_own.json')).items() for r in L]}
X={k:np.array([x(r) for r in v]) for k,v in U.items()}; used={k:{(round(r['S'],8),round(r['J1'],8)) for r in v} for k,v in U.items()}
files=sorted(glob.glob(D+'/superseded/*.jsonl'))+[D+'/'+t+'.jsonl' for t in tags if t not in LIM+STR]; out=[]; n=[0,0,0,0]
for f in files:
    for l in open(f):
        try: r=json.loads(l)
        except Exception: continue
        if not all(k in r for k in('S','J1','kap','O1','kerr','xi2')) or r.get('O1',0)<=1 or 'L' in r: continue
        r.setdefault('O2',0.); r.setdefault('J2',0.); fam='sat' if 'Sc' in r else 'ring'; n[0]+=1
        if (round(r['S'],8),round(r['J1'],8)) in used[fam]: continue
        n[1]+=1; zz=r['xi2']*min(1,r['S']**(2/3)); good=r['kerr']<1e-3 and zz<.01 and max(r.get('axes',[0]))<5e-3
        if not (r['kerr']<5e-3 and zz<1. and max(r.get('axes',[0]))<2e-2): continue
        d=np.linalg.norm(X[fam]-x(r),axis=1); i=int(d.argmin()); u=U[fam][i]
        if d[i]>.35: n[2]+=1; continue
        dk=(r['kap']-u['kap'])/(2*pi); Phi=u['Phi']-(r['S']+u['S'])/2*dk-np.sqrt(r['J1']*u['J1'])*(r['O1']-u['O1'])-(r['J2']+u['J2'])/2*(r['O2']-u['O2'])
        dl=Phi+r['kap']/(2*pi)*r['S']+(r['O1']-1)*r['J1']+(r['O2']-1)*r['J2']
        if dl<=0: continue
        s,p=sstar(dl,r['J1'],r['J2']); out.append((r['S']/s,fam,os.path.relpath(f,D)[:-6],r['kap'],r['O1'],r['O2'],r['kerr'],zz,max(r.get('axes',[np.nan])),float(d[i]),u['ratio'],u['t'],good)); n[3]+=1
print('records',n[0],'not used',n[1],'too far from a used solution',n[2],'evaluated',n[3]); 
for fam in ('ring','sat'):
    for g in (True,False):
        q=sorted([o for o in out if o[1]==fam and o[-1]==g],reverse=True); print(fam,'inside the strict cut' if g else 'outside (kerr<5e-3, z<1)',len(q)); [print('   ratio %.4f %s %s (%.4f,%.4f,%.3f) kerr %.0e z %.0e axes %.0e dist %.3f nearest used %.4f %s'%o[:-1]) for o in q[:14]]
