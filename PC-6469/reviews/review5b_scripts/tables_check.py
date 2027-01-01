"""Every entry of the tables of Secs. 6.3 (lines), 6.4 (maxima) and 6.5 (lines) against the stored rows (my own extraction)."""
import json,re,numpy as np
D='scratch/review5/solution/'; T=open(D+'solution.md').read(); z={n:json.load(open(D+'data/rows_%s.json'%n))['rows'] for n in ('rings','saturns')}
A={n:[dict(r,tag=t,E=r['delta']+r['J1']+r['J2']) for t in z[n] for r in z[n][t]] for n in z}
def line(n,o1,o2,tol1=6e-3,tol2=6e-3):
    L=[r for r in A[n] if abs(r['O1']-o1)<tol1 and abs(r['O2']-o2)<tol2]
    # the line proper: the most frequent (Omega1,Omega2) pair
    c={}
    for r in L: c.setdefault((round(r['O1'],4),round(r['O2'],4)),[]).append(r)
    k=max(c,key=lambda k:len(c[k])); return k,sorted(c[k],key=lambda r:r['kap'])
bad=0; n=0
s=T.index('### 6.3 Singly'); e=T.index('*The fold.*'); print('--- table 6.3')
for l in T[s:e].splitlines():
    m=re.match(r'\| ([\d.]+) \| ([\d.]+) \| ([\d.]+)–([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| (\w+) \|',l)
    if m:
        o1,o2,k0,k1,km,E,q=map(float,m.groups()[:7]); k,L=line('rings',o1,o2); r=max(L,key=lambda r:r['ratio']); ok=abs(r['ratio']-q)<6e-4 and abs(r['kap']-km)<1e-3 and abs(r['E']/E-1)<6e-3 and abs(L[0]['kap']-k0)<6e-3 and abs(L[-1]['kap']-k1)<6e-3 and (m.group(8)=='interior')==(r['kap']>L[0]['kap']*1.02 and r['kap']<L[-1]['kap']/1.02); n+=1; bad+=not ok
        if not ok: print(' differs:',l,' data: kap %.3f-%.3f max %.4f at %.3f E %.4g'%(L[0]['kap'],L[-1]['kap'],r['ratio'],r['kap'],r['E']))
print('   lines',n,'differ',bad)
print('--- table 6.4'); s=T.index('*Maxima.*'); e=T.index('For Ω₁ ≥ 1.4 the maximum hardly'); n=bad=0
for l in T[s:e].splitlines():
    m=re.match(r'\| ([\d.]+) \| (.*) \| ([\d.]+)–?([\d.]*) \|',l)
    if m:
        o1=float(m.group(1)); Es=[]
        for x in m.group(2).split(';'):
            v=re.match(r'\s*([\d.]+): (≥ )?([\d.]+) \(([\d.]+)\)',x); o2,q,km=float(v.group(1)),float(v.group(3)),float(v.group(4)); k,L=line('rings',o1,o2); r=max(L,key=lambda r:r['ratio']); cold=r['kap']<L[0]['kap']*1.02; Es.append(r['E']); ok=abs(r['ratio']-q)<6e-4 and abs(r['kap']-km)<6e-3 and cold==bool(v.group(2)); n+=1; bad+=not ok
            if not ok: print('   differs: Omega1=%.2f Omega2=%.2f text %s%.3f (%.2f); data %.4f (%.3f) coldest %.3f ratio there %.4f, n=%d'%(o1,o2,v.group(2) or '',q,km,r['ratio'],r['kap'],L[0]['kap'],L[0]['ratio'],len(L)))
        print('  Omega1=%.2f E range text %s-%s data %.4g-%.4g'%(o1,m.group(3),m.group(4),min(Es),max(Es)))
print('   entries',n,'differ',bad)
print('--- table 6.5'); s=T.index('### 6.5 Black Saturns'); e=T.index('The fold at fixed E from a fit as in 6.3'); n=bad=0
for l in T[s:e].splitlines():
    m=re.match(r'\| ([\d.]+) \| ([\d.]+) \| ([\d.]+)–([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| (\w+) \| ([\d.]+) \|',l)
    if m:
        o1,o2,k0,k1,km,E,q=map(float,m.groups()[:7]); k,L=line('saturns',o1,o2,7e-3); r=max(L,key=lambda r:r['ratio']); cold=r['kap']<L[0]['kap']*1.02; ok=abs(r['ratio']-q)<6e-4 and abs(r['kap']-km)<1e-3 and abs(r['E']/E-1)<6e-3 and (m.group(8)=='coldest')==cold and abs(r['share']-float(m.group(9)))<6e-3; n+=1; bad+=not ok
        print('   Omega1 in text %.2f, in the data %.4f'%(o1,k[0]) if abs(k[0]-o1)>1e-6 else '',end=''); 
        if not ok: print(' differs:',l,' data: kap %.3f-%.3f max %.4f at %.3f E %.4g share %.2f'%(L[0]['kap'],L[-1]['kap'],r['ratio'],r['kap'],r['E'],r['share']))
print('\n   lines',n,'differ',bad)
# (Omega1-1)^2 J1 of Saturns
for kq in (1.6,3.0):
    o=[]
    for o1 in (1.4,1.2,1.12,1.075,1.055):
        L=[r for r in A['saturns'] if abs(r['O1']-o1)<1e-4 and r['O2']==0]; L=sorted({round(r['kap'],5):r for r in L}.values(),key=lambda r:r['kap']); from scipy.interpolate import CubicSpline; k=np.array([r['kap'] for r in L]); J=np.array([r['J1'] for r in L]); f=CubicSpline(np.log(k),np.log(J)); o.append((o1-1)**2*np.exp(f(np.log(kq))) if k[0]<=kq<=k[-1] else np.nan)
    print('kappa=%.1f: (Omega1-1)^2 J1 on the Saturn lines 1.4,1.2,1.12,1.075,1.055:'%kq,np.round(o,4))
