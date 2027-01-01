"""Exact A1 resonances of the four-sphere system (d/R=6) from the vector figure Abb19.ps in the source of arXiv:chao-dyn/9701018
(Henseler, Wirzba, Guhr).  usage: python3 -I digitize_henseler.py <Abb19.ps> <out.json>"""
import sys, json, re
P=[]
for line in open(sys.argv[1],errors='replace'):
    m=re.fullmatch(r'(\d+) (\d+) D',line.strip())
    if m: P.append((int(m[1]),int(m[2])))
P=[p for p in P if p!=(6474,4676)]          # legend symbol
# axis ticks in the file: Re k=0 at x=1200, 20 at x=6897; Im k=-1.8 at y=501, 0 at y=4939
z=[[(x-1200)*20/(6897-1200),-1.8+(y-501)*1.8/(4939-501)] for x,y in P]
json.dump(dict(source='arXiv:chao-dyn/9701018, Abb19.ps',resolution=[20/5697,1.8/4438],z=z),open(sys.argv[2],'w')); print(len(z),'poles; Re k',min(a for a,b in z),'to',max(a for a,b in z),'; Im k',min(b for a,b in z),'to',max(b for a,b in z))
