#!/usr/bin/env python3
"""collects every variation of the fits WITH a k^2 term whose alpha lies at least 1.7 errors above 1/d (d = 4, 5, 6) from the tables and headline files, so that the text cannot name too few of them (finding 1 of the second check and of the last check).
 Left out: fits with one correction power other than k^2 alone, the models with weak evaporation, other observables (width, relaxation times), the transfer estimates (appendix, section 9h), synthetic data, effective exponents, and the fits of other authors or referees. Writes solution/tables/headline_ab.json: per dimension max (largest distance), n2, n3 (number of variations beyond 2 and 3 errors), m2, mmax (the same with the modes of the main fits and one change at a time). usage: above.py [limit]"""
import json,re,sys,os
T='./solution/tables/'; J=lambda n: json.load(open(T+f'headline_{n}.json')) if os.path.exists(T+f'headline_{n}.json') else {}; LIM=float(sys.argv[1]) if len(sys.argv)>1 else 1.7; R=[]
def add(D,a,e,lab,where,kind='one'):
    if a is not None and e and e<.3: R.append((D,(a-1/D)/e,a,e,lab,where,kind))
FL={'protocol':'form (a)','kw_free':'(a), free amplitude of k^(2 - 2 alpha)','k1_03':'form (b)','k1_01':'form (b), prior width 0.1','k1_free':'form (b), free amplitude','k05_03':'form (b2)','k14_03':'(a) and k^1.4','k05_015':'(b2), prior width 0.15','k05_06':'(b2), prior width 0.6','k05_free':'(b2), no prior on b','k05_common':'common b, prior width 0.3','k05_common01':'common b, prior width 0.1','k05_commonfree':'common b, no prior','k035_03':'(b2) with k^0.35','k07_03':'(b2) with k^0.7','k05_iwfree':'(b2), free amplitude of k^(2 - 2 alpha)','k05_iw03':'(b2), prior width 0.3 for k^(2 - 2 alpha)','iw03':'(a), prior width 0.3 for k^(2 - 2 alpha)','k05_bothfree':'(b2), neither prior'}
SF={'_qh':', two higher cubic terms','_k06':', k <= 0.6','_k10':', k <= 1','_Lup':', smallest size left out','_Ldown':', one smaller size added','_Lmaxdown':', largest size left out','_m1':', m = 1 alone','_m0':', m = 0 alone'}
def lab(k):
    for s,t in SF.items():
        if k.endswith(s) and k[:-len(s)] in FL: return FL[k[:-len(s)]]+t
    return FL.get(k)
for D in (4,5,6):
    for k,v in J(f'd{D}').items():
        if isinstance(v,dict) and 'alpha' in v and lab(k): add(D,v['alpha'],v['err'],lab(k),f'main text {D+1}')
    for k,v in J('lm').items():
        if k.startswith(f'd{D}L'): L=k.split('L')[1]; add(D,v['a'],v['ea'],f'form (a), sizes up to {L}','appendix 12'); add(D,v['b'],v['eb'],f'form (b2), sizes up to {L}','appendix 12')
    i=J('iwc').get(f'd{D}',{})
    for k,t in (('m02','-0.2 in both models'),('m01','-0.1 in both models'),('p01','+0.1 in both models'),('m02a','-0.2 for m = 1 only'),('m02b','-0.2 for m = 0 only')):
        if k in i: add(D,i[k],i['e'+k],f'(b2), prior of k^(2 - 2 alpha) centred at {t}','main text 5')
    for k,t in (('a','form (a)'),('b2','form (b2)'),('aq','form (a), two higher cubic terms'),('b2q','form (b2), two higher cubic terms')):
        v=J('w').get(f'd{D}{k}')
        if v: add(D,v['atied'],v['eatied'],t+', w tied to alpha in the likelihood','main text 5'); add(D,v['afree'],v['eafree'],t+', w free','main text 5')
    for q,v in J(f'tq{D}').items(): add(D,v['tied'],v['etied'],f'(b2) with k^{q}, w tied to alpha in the likelihood','only here')
    for k,q in ((f'd{D}','0.5'),(f'd{D}s35','0.35'),(f'd{D}s70','0.7')):
        v=J('bs').get(k)
        if v: add(D,v['a1'],v['e1'],f'form (a), slow term 0.1 k^{q} fixed in both models','main text 4')
for k,v in J('mw').items():
    m=re.match(r'(all|main)(\d+)k(\d+)\.(\w+)',k); t={'a':'form (a)','afree':'(a), free amplitude of k^(2 - 2 alpha)','b2':'form (b2)','b2qh':'form (b2), two higher cubic terms','bc':'common b, no prior','bcqh':'common b, no prior, two higher cubic terms'}[m.group(4)]
    if m.group(1)=='all': add(4,v['alpha'],v['err'],f"{t}; all modes, k <= {int(m.group(3))/100:g}, n0 = {m.group(2)}",'appendix 6c','all')
for k,v in J('cb').items():
    m=re.match(r'(all|main)(\d+)c(\d+)',k)
    if m.group(1)=='all' and m.group(3)!='0': add(4,v['alpha'],v['err'],f"(b2); all modes, n0 = {m.group(2)}, and prior of k^(2 - 2 alpha) centred at -{int(m.group(3))/100:g} in both models",'only here','two')
pm=re.compile(r'(0\.\d{3,4})\((0\.\d+|\d+)\)')
def val(s):
    m=pm.search(s)
    if not m: return None,None
    e=m.group(2); return float(m.group(1)),(float(e) if '.' in e else float(e)*10**-(len(m.group(1))-2))
def rows(f):
    if not os.path.exists(T+f): return
    h=None
    for l in open(T+f):
        if not l.startswith('|'): h=None; continue
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if h is None: h=c; continue
        if set(l.strip())<=set('|-: '): continue
        yield h,c
for h,c in rows('stepR.txt'): # slow amplitude from the skewness and the powers
    if c[0][0] in '456':
        for j,t in ((6,'simple calculation'),(7,'full likelihood')): a,e=val(c[j]); add(int(c[0][0]),a,e,f"slow term k^{c[2]}, amplitude from skewness and powers ({t}); fast exponent {c[3]}, blocks {c[1]}"+c[0][1:],'appendix 9')
for D in (4,5,6):
    for f,w in ((f'd{D}_win.txt','appendix 6i'),(f'd{D}_slowp.txt',f'appendix {D+2}'),(f'd{D}_tfix.txt','appendix 6i'),('d4_top192.txt' if D==4 else 'd5_top64.txt' if D==5 else 'd6_top48.txt','appendix 12')):
        for h,c in rows(f):
            for j in range(1,len(c)):
                if f.endswith('win.txt') and h[j].startswith('b'): continue
                a,e=val(c[j]); col=re.sub(r'[:;]? ?(alpha)?; ?chi\^2/ndf','',h[j])
                if f.endswith('tfix.txt'): add(D,a,e,f"{h[j]}, w = {c[1]} fixed, prior of k^w {c[0]}",w)
                elif f.endswith('slowp.txt'): add(D,a,e,f"(a) and {c[0]}, {h[j]}",w)
                else: add(D,a,e,f'{col}, {c[0]}',w)
    p=T+f'd{D}_protocol.txt'
    if os.path.exists(p):
        for l in open(p):
            m=re.match(r'(.{30,35}?)\s*alpha=([0-9.]+) \+- ([0-9.]+)',l)
            if m: add(D,float(m.group(2)),float(m.group(3)),'k^2 and the cubic term k^(2 - 2 alpha) alone' if m.group(1).startswith('terms i2,cw only') else 'form (a), '+re.sub(r'(\|n\||k)>?(<?)=?',lambda q:q.group(1).replace('|','\\|')+(' <= ' if q.group(2) else ' >= '),m.group(1).strip()) if re.match(r'(\|n\||k)[<>]=',m.group(1)) else 'form (a), '+m.group(1).strip(),f'appendix {D+2}a')
    for h,c in rows(f'd{D}_forms.txt'):
        if c[0].startswith('k^2 only') or not re.search(r'only|one power|no k\^2',c[0]): a,e=val(c[1]); add(D,a,e,c[0],f'appendix {D+2}')
    for h,c in rows(f'd{D}_qh.txt'):
        if c[0].startswith('k^2 only') or not re.search(r'only|one power',c[0]): a,e=val(c[1]); add(D,a,e,c[0],f'appendix {D+2}'); a,e=val(c[3]); add(D,a,e,c[0]+', two higher cubic terms',f'appendix {D+2}')
    for f in sorted(x for x in os.listdir(T) if re.match(rf'd{D}_test\d+b?\.txt$',x)): # fits to the smaller sizes, made for the forecasts
        L0=re.search(r'fit of L = ([0-9, ]+),',open(T+f).readline()).group(1).split(',')[-1].strip()
        for h,c in rows(f):
            if re.match(r'\((a|b|b2)\)|k\^2 ',c[0]): a,e=val(c[1]); add(D,a,e,f"{c[0]}, only sizes up to {L0} (fit behind a forecast)",f'appendix {D+2}')
for k,v in J('k2s').items():
    D=int(k[1]); w,f=k[3:].split('.')
    if f!='a': add(D,v['alpha'],v['err'],{'c1':'k^2 and one cubic term','c2':'k^2 and two cubic terms'}[f]+f", k <= {int(w)/100:g}",'main text 7' if D==6 else 'only here','one' if w=='80' else 'two')
for k,v in J('ms').items():
    if k.startswith('n36'): add(4,v['alpha'],v['err'],f"|n|^2 <= 36, {k}",'appendix 6c')
seen=set(); O={}; print(f'| d | errors above 1/d | alpha | variation | section |\n|---|---|---|---|---|')
for D in (4,5,6):
    q=[]
    for r in sorted((r for r in R if r[0]==D),key=lambda r:-r[1]):
        key=(D,f'{r[2]:.4f}',f'{r[3]:.4f}') # the same fit in two tables is listed once
        if key in seen: continue
        seen.add(key); q.append(r)
    one=[r for r in q if r[6]=='one']; O[f'd{D}']=dict(n=len(q),max=round(q[0][1],2),maxlab=q[0][4],n2=sum(round(r[1],1)>=2 for r in q),n3=sum(r[1]>3 for r in q),mmax=round(one[0][1],2),mmaxlab=one[0][4],m2=sum(round(r[1],1)>=2 for r in one),m3=sum(r[1]>3 for r in one),amax=max([round(r[1],2) for r in q if r[6]=='all'] or [0]))
    for r in q:
        if round(r[1],1)>=LIM: print(f"| {D} | {r[1]:+.1f} | {r[2]:.4f}({r[3]*1e4:.0f}) | {r[4]} | {r[5]} |")
json.dump(O,open(T+'headline_ab.json','w'),indent=1)
