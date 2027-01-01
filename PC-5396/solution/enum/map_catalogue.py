"""Type numbers: compare the catalogue of Boege, Bolt and Studeny (1319 vectors, numbers 1..1319; as redistributed in github.com/unbowedgod/openrsi-physics-submissions,
commit cb35e202, PC-5395/submission/search/dl/rays_all.json; third-party data, not included here) with my orbit list and with type_numbers.txt.
usage: python3 -I map_catalogue.py rays_all.json orbits.json [--write]     --write: write type_numbers.txt instead of checking it"""
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shannon import *
cat=json.load(open(sys.argv[1])); reps=json.load(open(sys.argv[2])); F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'type_numbers.txt')
key={tuple(r['h']):k for k,r in enumerate(reps)}; used={}
for n,v in cat.items():
    h=[0]*32
    for m,x in zip(CARDLEX,v): h[m]=x
    c=canon(h); assert c in key,('catalogue vector not in my list',n); k=key[c]; assert k not in used; used[k]=int(n)
rest=[k for k in range(len(reps)) if k not in used]; assert sorted(used.values())==list(range(1,1320)) and len(rest)==1
print('catalogue types',len(cat),'all matched to distinct orbits; my only orbit not in the catalogue:',rest[0],reps[rest[0]]['h'])
lines=['%d %s'%(k,used.get(k,'-')) for k in range(len(reps))]
if '--write' in sys.argv[3:]:
    with open(F,'w') as f: f.write('# orbit number (order of enum/orbits.py) and number of the type in the catalogue of Boege, Bolt and Studeny (arXiv:2402.14053); - for the modular orbit\n# written and checked by map_catalogue.py\n'+'\n'.join(lines)+'\n'); print('type_numbers.txt written')
else: assert [l.strip() for l in open(F) if l[0]!='#']==lines; print('type_numbers.txt agrees with the catalogue for all',len(used),'types')
