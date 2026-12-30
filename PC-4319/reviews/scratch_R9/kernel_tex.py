"""Search all local TeX files for statements on the kernel / infinitesimal rigidity on Schwarzschild. Data only."""
import re,sys,pathlib
root=pathlib.Path(sys.argv[1])
pat=re.compile(r'(infinitesimal(ly)? (rigid|deform|Einstein)|linear(ly)? (stab|rigid|unique)|zero modes?|static perturbation|stationary perturbation|kernel[^.]{0,120}Schwarzschild|Schwarzschild[^.]{0,120}kernel|integrab(le|ility)[^.]{0,80}(gravitational instanton|Schwarzschild|Kerr))',re.I|re.S)
for f in sorted(root.rglob('*.tex')):
    t=f.read_text(encoding='utf-8',errors='replace')
    hits=[]
    for m in pat.finditer(t):
        l=t.count('\n',0,m.start())+1
        a=max(0,m.start()-60);b=min(len(t),m.end()+100)
        hits.append((l,re.sub(r'\s+',' ',t[a:b])))
    if hits:
        print('##',f.relative_to(root),len(hits))
        last=-10
        for l,s in hits:
            if l-last<4: continue
            last=l
            print('  l.%d: %s'%(l,s[:260]))
