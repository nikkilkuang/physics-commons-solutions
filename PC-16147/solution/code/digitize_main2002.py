"""Exact and semiclassical (cycle expansion) A1 resonances of the four-sphere system (d/R=6) from the vector figure fig1a.eps in the source of arXiv:nlin/0209032
(Main, Wunner, Atilgan, Taylor, Dando).  usage: python3 -I digitize_main2002.py <fig1a.eps> <out.json>"""
import sys, json, re
P={'Box':[],'Crs':[]}
for line in open(sys.argv[1],errors='replace'):
    m=re.fullmatch(r'(\d+) (\d+) (Box|Crs)',line.strip())
    if m and int(m[1])!=6348: P[m[3]].append((int(m[1]),int(m[2])))          # x=6348: symbols of the legend
# axis ticks in the file: Re k=0 at x=1020, 50 at x=6860; Im k=-1 at y=982, 0 at y=4800
f=lambda L:[[(x-1020)*50/5840,(y-4800)/3818] for x,y in L]
json.dump(dict(source='arXiv:nlin/0209032, fig1a.eps',resolution=[50/5840,1/3818],exact=f(P['Box']),cycle_expansion=f(P['Crs'])),open(sys.argv[2],'w')); print(len(P['Box']),'exact,',len(P['Crs']),'semiclassical poles')
