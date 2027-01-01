#!/usr/bin/env python3
"""results of the skewness method (output files of rhojoint.py) -> solution/tables/headline_slow.json for the placeholders @@N:slow.d4.alpha:4@@ and the figure. keys d2, d3, d4 (main version), d4s35, d4s70 (other slow exponents), d4k6, d4b4 (blocks >= 4), d4e6 (evaporation 1/64 only)"""
import re,json
W='./data/an/'; F={'d2':'rj2_2w','d3':'rj3_2w','d3b4':'rj3_4w','d3b6':'rj3_6w','d4':'r4_2w','d4b4':'r4_4w','d4k6':'r4_2w_k6','d4s35':'r4_s35','d4s70':'r4_s70','d4s100':'r4_s100','d4e6':'r4_e6','d4all':'r4_all4'}; PUB={2:(.3869,.0004),3:(.3135,.0015),4:(.2537,.0008)}; O={}
for k,f in F.items():
    t=open(W+f+'.txt').read(); D=int(k[1]); r={}
    for lab,key in (('S only','S'),('P only','P'),('S and P','J')):
        m=re.search(rf'{lab}\s+rho ([-+.\d]+)\(([.\d]+)\)\s+b_pure ([-+.\d]+)\(([.\d]+)\)\s+alpha ([.\d]+)\(([.\d]+)\)',t); r[key]=[float(x) for x in m.groups()]
    a,e=r['J'][4:]; p,q=PUB[D]; O[k]=dict(bS=r['S'][2],ebS=r['S'][3],bP=r['P'][2],ebP=r['P'][3],b=r['J'][2],eb=r['J'][3],alpha=a,err=e,dev=round((a-1/D)/e,2),upper95=round(a+1.645*e,4),pub_dev=round((p-a)/(e*e+q*q)**.5,2),file=f+'.txt',first=t.split('\n')[0][:300])
json.dump(O,open('./solution/tables/headline_slow.json','w'),indent=1); print({k:(v['bS'],v['ebS'],v['b'],v['eb'],v['alpha'],v['err'],v['dev'],v['pub_dev']) for k,v in O.items()})
