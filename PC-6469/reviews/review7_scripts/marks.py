import json,re,numpy as np
D='scratch/review7/solution/data/'
T=open('scratch/review7/solution/solution.md').read()
def load(f): d=json.load(open(D+f)); return d['rows'],d['loops']
z=lambda r:r['xi2']*min(1,r['S']**(2/3))
R,l=load('rows_rings.json'); S,ls=load('rows_saturns.json')
def lines(R,cut=.01):
    G={}
    for t,q in R.items():
        for r in q:
            if z(r)<cut: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(dict(r,tag=t))
    return G
def mark(L):
    L=sorted(L,key=lambda r:r['kap']); i=int(np.argmax([r['ratio'] for r in L])); m=L[i]; c=L[0]
    # coldest: same kappa within rounding
    if m['kap']<=c['kap']*(1+1e-4): mk='>='
    elif c['ratio']>m['ratio']*.99: mk='~'
    else: mk=''
    return mk,m,c,L
if __name__=='__main__':
    G=lines(R); W=lines(R,.1)
    # table of 6.4
    tab={}
    sec=T[T.index('### 6.4'):T.index('### 6.5')]
    for row in re.findall(r'^\| ([\d.]+) \| (0: .*?) \| ([\d.–]+) \|$',sec,re.M):
        for it in row[1].split(';'):
            m=re.match(r'\s*([\d.]+): (≥ |~ )?([\d.]+) \(([\d.]+)\)',it); tab[(float(row[0]),float(m[1]))]=((m[2] or '').strip().replace('≥','>='),float(m[3]),float(m[4]))
    print(len(tab),'entries in the table of 6.4')
    for k,(mk,v,kp) in tab.items():
        L=G.get(k)
        if not L: print(k,'NO DATA'); continue
        a,m,c,LL=mark(L); wa,wm,wc,_=mark(W[k])
        flag='' if (a==mk and abs(m['ratio']-v)<6e-4 and abs(m['kap']-kp)<6e-3) else '   <<<<<< MISMATCH'
        print(k,'text',mk,v,kp,'| data',a,'%.4f (%.3f) %s'%(m['ratio'],m['kap'],m['tag']),'coldest %.4f (%.3f) n=%d'%(c['ratio'],c['kap'],len(L)),'| with z<.1: %s %.4f (%.3f), coldest %.4f (%.3f)'%(wa,wm['ratio'],wm['kap'],wc['ratio'],wc['kap']),flag)
    E=lambda r:r['delta']+r['J1']+r['J2']
    print()
    # lines in data not in table
    for k,L in sorted(G.items()):
        q=sorted({round(r['kap'],4) for r in L})
        if k not in tab and len(q)>=4 and q[-1]/q[0]>=1.25: a,m,c,_=mark(L); print('not in table 6.4:',k,a,'%.4f (%.3f)'%(m['ratio'],m['kap']),'E=%.3g'%E(m),'n',len(L))
    # E ranges
    for o in sorted({k[0] for k in tab}): e=[E(mark(G[k])[1]) for k in tab if k[0]==o]; print(o,'E at maxima %.4g - %.4g'%(min(e),max(e)))
    print('\nSaturns'); H=lines(S); HW=lines(S,.1)
    sec=T[T.index('### 6.5'):T.index('### 6.6')]
    for row in re.findall(r'^\| ([\d.]+) \| ([\d.]+) \| ([\d.]+)–([\d.]+) \| ([\d.]+) \| ([\d.]+) \| (≥ |~ )?([\d.]+) \| ([\d.]+) \|$',sec,re.M):
        k=(float(row[0]),float(row[1])); L=H[k]; a,m,c,LL=mark(L); mk=(row[6] or '').strip().replace('≥','>=')
        flag='' if a==mk and abs(m['ratio']-float(row[7]))<6e-4 and abs(m['kap']-float(row[4]))<6e-4 and abs(m['share']-float(row[8]))<6e-3 and abs(LL[0]['kap']-float(row[2]))<6e-3 and abs(LL[-1]['kap']-float(row[3]))<6e-3 else '  <<<<< MISMATCH'
        print(k,'text',mk,row[7],row[4],'| data',a,'%.4f (%.3f) E=%.3g share %.3f'%(m['ratio'],m['kap'],E(m),m['share']),'coldest %.4f (%.3f) hottest %.3f n=%d'%(c['ratio'],c['kap'],LL[-1]['kap'],len(L)),flag)
    for k,L in sorted(H.items()):
        q=sorted({round(r['kap'],4) for r in L})
        if len(q)>=3 : a,m,c,_=mark(L); print('   data line',k,a,'%.4f (%.3f)'%(m['ratio'],m['kap']),'n',len(q),'%.2f-%.2f'%(q[0],q[-1]))
    print('\n6.3 table')
    sec=T[T.index('### 6.3'):T.index('*The fold.*')]
    for row in re.findall(r'^\| ([\d.]+) \| ([\d.]+) \| ([\d.]+)–([\d.]+) \| ([\d.]+) \| ([\d.]+) \| (≥ |~ )?([\d.]+) \|$',sec,re.M):
        k=(float(row[0]),float(row[1])); L=G[k]; a,m,c,LL=mark(L); mk=(row[6] or '').strip().replace('≥','>=')
        flag='' if a==mk and abs(m['ratio']-float(row[7]))<6e-4 and abs(m['kap']-float(row[4]))<6e-4 and abs(LL[0]['kap']-float(row[2]))<6e-3 and abs(LL[-1]['kap']-float(row[3]))<6e-3 else '  <<<<< MISMATCH'
        print(k,'text',mk,row[7],row[4],'| data',a,'%.4f (%.3f) E=%.3g'%(m['ratio'],m['kap'],E(m)),'coldest %.4f (%.3f) hottest %.3f n=%d'%(c['ratio'],c['kap'],LL[-1]['kap'],len(L)),flag)
