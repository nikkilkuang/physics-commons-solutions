#!/usr/bin/env python3
"""numbers of solution/tables/d4_pubtab.txt for the text of section 11a -> headline_d4w.json: keys p<Lmin> (published form), s<Lmin> (with short-scale part), model m=1; M... for m=0"""
import re,json
T='./solution/tables/'; r={}
for l in open(T+'d4_pubtab.txt'):
    c=[x.strip() for x in l.split('|')[1:-1]]
    if len(c)<8 or c[0]!='4' or 'stable' in c[4]: continue
    m=re.match(r'([\d.]+)\(([\d.]+)\)',c[4]); k=('' if c[1]=='m=1' else 'M')+('p' if c[3].startswith('published') else 's')+c[2].split('-')[0]; r[k]=dict(alpha=float(m.group(1)),err=float(m.group(2)),e4=round(1e4*float(m.group(2))),chi2=c[5],omega=c[6],C=c[7])
json.dump(r,open(T+'headline_d4w.json','w'),indent=1); print(json.dumps(r)[:600])
