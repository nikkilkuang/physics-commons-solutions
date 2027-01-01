"""own maxima of the lines of constant (O1,O2) from rings_own.json / sats_own.json and comparison with the tables of Secs. 6.3, 6.4, 6.5 parsed from solution.md"""
import json,sys,re,numpy as np
OUT,MD=sys.argv[1],sys.argv[2]
Q=json.load(open(OUT+'/rings_own.json')); A=[dict(r,t=t) for t in Q for r in Q[t] if r['z']<.01 and not (t=='L13' and abs(r['O1']-1.18123)<1e-9)]
one=[r for r in A if r['O2']==0 and not re.match(r'(S|K|Z)\d{3}|X(10|07|12|R|L)',r['t'])]; dsz=[r for r in A if r['O2']==0 and re.match(r'(S|K|Z)\d{3}|X(10|07|12|R|L)',r['t'])]; two=[r for r in A if r['O2']>0]
dist=lambda L:len({(round(np.log(r['kap']),4),round(np.log(r['O1']-1),4),round(r['O2'],4)) for r in L})
def summ(L,n): 
    a=max(L,key=lambda r:r['ratio']); print('%s: %d (distinct %d) kappa %.3f-%.3f O1 %.4f-%.4f O2max %.3f E %.4g-%.4g  max ratio %.4f at (%.4f,%.4f,%.2f) E=%.4g run %s; max over all ratio<1: %s'%(n,len(L),dist(L),min(r['kap'] for r in L),max(r['kap'] for r in L),min(r['O1'] for r in L),max(r['O1'] for r in L),max(r['O2'] for r in L),min(r['E'] for r in L),max(r['E'] for r in L),a['ratio'],a['kap'],a['O1'],a['O2'],a['E'],a['t'],all(r['ratio']<1 for r in L)))
summ(one,'one spin'); print('O2=0 solutions inside two-spin runs',len(dsz)); summ(two,'two spins')
print('total ring',len(A),'distinct overall',dist(A))
W=[r for t in Q for r in Q[t]]; print('weak cut: one',sum(r['O2']==0 for r in W),'two',sum(r['O2']>0 for r in W),'max ratio weak one %.4f two %.4f'%(max(r['ratio'] for r in W if r['O2']==0),max(r['ratio'] for r in W if r['O2']>0)))
def lines(L):
    G={}
    for r in L: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    return G
G=lines(one+two+dsz)
txt=open(MD).read()
def ent(o1,o2):
    L=sorted(G.get((o1,o2),[]),key=lambda r:r['kap']); return L
print('\nSec 6.3 table'); s=txt[txt.index('### 6.3'):txt.index('*The fold.*')]
for l in s.splitlines():
    m=re.match(r'\| ([\d.]+) \| 0 \| ([\d.]+)–([\d.]+) \| ([\d.]+) \| ([\d.]+) \| (\S*\s?)([\d.]+) \|',l)
    if m:
        o,k0,k1,km,E,mk,ra=m.groups(); L=ent(float(o),0.); L1=[r for r in L if r in one]; a=max(L,key=lambda r:r['ratio']); bad=abs(a['ratio']-float(ra))>6e-4 or abs(a['kap']-float(km))>1e-3 or abs(a['E']/float(E)-1)>6e-3 or abs(L[0]['kap']-float(k0))>6e-3 or abs(L[-1]['kap']-float(k1))>6e-3
        print('%s text k %s-%s kmax %s E %s r %s%s | own %.3f-%.3f %.3f %.4g %.4f  n=%d cold-end ratio %.4f %s'%(o,k0,k1,km,E,mk,ra,L[0]['kap'],L[-1]['kap'],a['kap'],a['E'],a['ratio'],len(L),L[0]['ratio'],'<<<<' if bad else ''))
print('\nSec 6.4 table'); s=txt[txt.index('*Maxima.*'):txt.index('For Ω₁ ≥ 1.4 the maximum hardly')]
for l in s.splitlines():
    m=re.match(r'\| ([\d.]+) \| (.*) \| ([\d.–]+) \|$',l)
    if not m: continue
    o=float(m[1]); Es=[]; 
    for q in m[2].split(';'):
        q=q.strip(); c=re.match(r'([\d.]+): (≥ |~ )?([\d.]+) \(([\d.]+)\)',q); o2,mk,ra,km=float(c[1]),(c[2] or '').strip(),float(c[3]),float(c[4]); L=ent(o,o2); a=max(L,key=lambda r:r['ratio']); cold=L[0]; Es.append(a['E'])
        mark='≥' if a['kap']<cold['kap']*1.005 else '~' if cold['ratio']>.99*a['ratio'] else ''
        # local slope at cold end
        bad=abs(a['ratio']-ra)>6e-4 or abs(a['kap']-km)>6e-3 or mark!=mk
        print('O1 %.2f O2 %.2f text %s %.3f (%.2f) | own %s %.4f (%.3f) E %.4g ; coldest %.3f ratio %.4f n=%d kerr %.1e z %.1e %s'%(o,o2,mk,ra,km,mark,a['ratio'],a['kap'],a['E'],cold['kap'],cold['ratio'],len(L),a['kerr'],a['z'],'<<<<' if bad else ''))
    print('     E range text %s own %.4g–%.4g'%(m[3],min(Es),max(Es)))
