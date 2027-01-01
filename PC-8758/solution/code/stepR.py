#!/usr/bin/env python3
"""Step R complete: runs src/rhojoint.py for every row of the table in section 10c (N processes at a time), writes data/an/<name>.txt, then solution/tables/stepR.txt and solution/tables/headline_slow.json.
 rows '..._df' (added at 19:49:52 UTC by the clock, third look, finding A4): slow amplitude Delta of the models with evaporation from the fits with free fast terms (tables/slowev.txt, weighted mean of both models) instead of those with narrow priors.
 usage: stepR.py N [regular expression of row names; 'none': only the tables]"""
import sys,re,json,subprocess,os
from concurrent.futures import ThreadPoolExecutor
W='./data/an/'; T='./solution/tables/'; Q='2,3,4,6,8,12'; E='0,1 0e5,1e5'
A3=lambda b,s,f,k='.5',D='-.32',L=24,pu=E,x='': f'3 {pu} {D} {Q} {b} {s} {f} {L} {k}{x} -f=.89,1.11'
A4=lambda b,s,D='-.49',k='.8',f='.96,1.04',pu=E: f'4 {pu} {D} {Q} {b} {s} 1.51 24 {k} -f={f}'
A2=lambda b,D='-.19': f'2 {E} {D} {Q} {b} .77 1.226 32 .8 -f=.89,1.11 -wavg=1.226,.15 -red=./data/red_d2s'
w3=' -wavg=1.39,.15'; w4=' -wavg=1.51,.15'
# name of the output file, key in the json file, columns of the table, arguments
ROWS=[('rj3_2w','d3','3 | >= 2 | 0.63 | 1.39 +- 0.15',A3(2,.63,1.39)+w3),('rj3_4w','d3b4','3 | >= 4 | 0.63 | 1.39 +- 0.15',A3(4,.63,1.39)+w3),('rj3_6w','d3b6','3 | >= 6 | 0.63 | 1.39 +- 0.15',A3(6,.63,1.39)+w3),
('rj3_2','d3f139','3 | >= 2 | 0.63 | 1.39',A3(2,.63,1.39)),('rj3_f12','d3f120','3 | >= 2 | 0.63 | 1.2',A3(2,.63,1.2)),('rj3_f16','d3f160','3 | >= 2 | 0.63 | 1.6',A3(2,.63,1.6)),('rj3_s31w','d3s31','3 | >= 2 | 0.31 | 1.39 +- 0.15',A3(2,.31,1.39,D='-.33')+w3),('rj3_s10w','d3s100','3 | >= 2 | 1.0 | 1.39 +- 0.15',A3(2,1.0,1.39,D='-.425')+w3),
('rj3_iw0','d3iw0','3, k^(2 - 2 alpha) without prior | >= 2 | 0.63 | 1.39 +- 0.15',A3(2,.63,1.39)+w3+' -iw=0'),('rj3_SK','d3SK','3, with kurtosis | >= 2 | 0.63 | 1.39 +- 0.15',A3(2,.63,1.39,x=' SK')+w3),('rj3_df','d3df','3, evaporation amplitude -0.70 | >= 2 | 0.63 | 1.39 +- 0.15',A3(2,.63,1.39,D='-.70')+w3),('rj3_7m','d3m7','3, seven models | >= 2 | 0.63 | 1.39 +- 0.15',A3(2,.63,1.39,L=16,pu='0,1,3,0f2q8,0f3q16,1f2q8,1f3q16 0e5,1e5')+w3),
('r4_2w','d4','4 | >= 2 | 0.5 | 1.51 +- 0.15',A4(2,.5)+w4),('r4_4w','d4b4','4 | >= 4 | 0.5 | 1.51 +- 0.15',A4(4,.5)+w4),('r4_2w_k6','d4k6','4, k <= 0.6 | >= 2 | 0.5 | 1.51 +- 0.15',A4(2,.5,k='.6')+w4),('r4_s20','d4s20','4 | >= 2 | 0.2 | 1.51 +- 0.15',A4(2,.2,D='-.76',f='.94,1.06')+w4),('r4_s35','d4s35','4 | >= 2 | 0.35 | 1.51 +- 0.15',A4(2,.35,D='-.55',f='.95,1.05')+w4),('r4_s70','d4s70','4 | >= 2 | 0.7 | 1.51 +- 0.15',A4(2,.7,D='-.487',f='.97,1.03')+w4),('r4_s100','d4s100','4 | >= 2 | 1.0 | 1.51 +- 0.15',A4(2,1.0,D='-.487',f='.97,1.03')+w4),
('r4_iw3','d4iw3','4, k^(2 - 2 alpha) prior 0.3 | >= 2 | 0.5 | 1.51 +- 0.15',A4(2,.5)+w4+' -iw=.3'),('r4_iw0','d4iw0','4, k^(2 - 2 alpha) without prior | >= 2 | 0.5 | 1.51 +- 0.15',A4(2,.5)+w4+' -iw=0'),('r4_all4','d4all','4, with p- = 1/64 in addition | >= 2 | 0.5 | 1.51 +- 0.15',A4(2,.5,f='.96,1.04,.40,.52',pu='0,1 0e5,1e5,0e6,1e6')+w4),('r4_e6','d4e6','4, p- = 1/64 only | >= 2 | 0.5 | 1.51 +- 0.15',A4(2,.5,D='-.227',f='.87,1.13',pu='0,1 0e6,1e6')+w4),('r4_df','d4df','4, evaporation amplitude -0.68 | >= 2 | 0.5 | 1.51 +- 0.15',A4(2,.5,D='-.68')+w4),('r4_2_fixed','d4f','4 | >= 2 | 0.5 | 1.51',A4(2,.5,f='1,1')),('r4_4_fixed','d4b4f','4 | >= 4 | 0.5 | 1.51',A4(4,.5,f='1,1')),
('rj2_2w','d2','2 | >= 2 | 0.77 | 1.226 +- 0.15',A2(2)),('rj2_4w','d2b4','2 | >= 4 | 0.77 | 1.226 +- 0.15',A2(4)),('rj2_df','d2df','2, evaporation amplitude -0.52 | >= 2 | 0.77 | 1.226 +- 0.15',A2(2,'-.52'))]
def run(r): subprocess.run(f'python3 src/rhojoint.py {r[3]} > data/an/{r[0]}.txt',shell=True,check=True,cwd='./',env=dict(os.environ,OMP_NUM_THREADS='1'))
rx=sys.argv[2] if len(sys.argv)>2 else '.'; todo=[r for r in ROWS if re.search(rx,r[0])]
with ThreadPoolExecutor(int(sys.argv[1])) as ex: list(ex.map(run,todo))
PUB={2:(.3869,.0004),3:(.3135,.0015),4:(.2537,.0008)}; O={}; out=[]
for name,key,lab,_ in ROWS:
    if not os.path.exists(W+name+'.txt'): continue
    t=open(W+name+'.txt').read(); D=int(key[1]); r={}
    for l,k in (('S only','S'),('P only','P'),('S and P','J'),('moving w, full likelihood:','M')):
        m=re.search(rf'{l}\s+rho ([-+.\d]+)\(([.\d]+)\)\s+b_pure ([-+.\d]+)\(([.\d]+)\)\s+alpha ([.\d]+)\(([.\d]+)\)',t); r[k]=[float(x) for x in m.groups()] if m else [float('nan')]*6
    a,e=r['J'][4:]; p,q=PUB[D]; O[key]=dict(bS=r['S'][2],ebS=r['S'][3],bP=r['P'][2],ebP=r['P'][3],b=r['J'][2],eb=r['J'][3],alpha=a,err=e,dev=round((a-1/D)/e,2),upper95=round(a+1.645*e,4),pub_dev=round((p-a)/(e*e+q*q)**.5,2),bM=r['M'][2],alphaM=r['M'][4],errM=r['M'][5],file=name+'.txt',first=t.split('\n')[0][:330])
    f=lambda b,e: f'{b:+.3f}({1000*e:.0f})'; out.append(f'| {lab} | {f(*r["S"][2:4])} | {f(*r["J"][2:4])} | {a:.4f}({1e4*e:.0f}) | {r["M"][4]:.4f}({1e4*r["M"][5]:.0f}) |')
json.dump(O,open(T+'headline_slow.json','w'),indent=1); open(T+'stepR.txt','w').write('| d | blocks | slow exponent | fast exponent | b_pure from the skewness | from skewness and powers | alpha | alpha, full likelihood with moving exponent |\n|---|---|---|---|---|---|---|---|\n'+'\n'.join(out)+'\n'); print(open(T+'stepR.txt').read())
