import re
t=open('scratch/review9d/solution/data/checks/cold_weak.txt').read().split('Saturns: line')[0]
for l in t.split('\n'):
    m=re.match(r'\s+\(([\d.]+),([\d.]+)\): ([\d.]+), ([\d.]+) \| (.*)',l)
    if m:
        pts=[(float(m[3]),float(m[4]))]+[(float(a),float(b)) for a,b in re.findall(r'([\d.]+) (0\.\d+) \(',m[5])]
        if len(pts)>1:
            (k1,r1),(k2,r2)=pts[-2],pts[-1]; (k0,r0)=pts[0]
            s=(r2-r1)/(k1-k2) if k1!=k2 else 0; s0=(r2-r0)/(k0-k2)
            print(m[1],m[2],'last two -> 0: %.3f ; first-last -> 0: %.3f'%(r2+s*k2,r2+s0*k2))
