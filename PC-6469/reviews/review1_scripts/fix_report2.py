import subprocess
p='reviews/review1.md'; t=open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
rep('is already in `check_thin_ring.py`, l. 28-37.','is already in `check_thin_ring.py`, l. 25-32.')
rep('* M=10 (1412.5680, micro figure), A_num/A_leading','* M=10 (1412.5680, Fig. 9), A_num/A_leading')
rep('This covers every ring hotter than the hole, in particular r₀→0.','This covers every ring hotter than the hole, in particular r₀→0 (checked: positive for all 52541 scan Saturns with |Ω_{c,i}| ≤ 1 and T_r ≥ T_c).')
rep('At a fixed hole, M_r/J_r has a maximum along the equilibrium curve in every case I tried:','At a fixed hole, M_r/J_r (independent of r₀) has a maximum along the equilibrium curve in every case I tried, also with your own `saturns()`:')
rep('So S_ring<S*_K for all fat rings cannot be settled near (κ,Ω)=(2,1) by numerics with a fixed margin. It needs this limit analytically.',
    'Both limits stay below 1, which supports your conclusion, but S_ring<S*_K cannot be settled near (κ,Ω)=(2,1) by numerics with a fixed margin. It needs this limit analytically.')
now=subprocess.run(['date','-u','+%Y-%m-%dT%H:%M:%SZ'],capture_output=True,text=True).stdout.strip()
i=t.index('Written '); j=t.index(' by a fresh-context referee'); t=t[:i]+t[i:j]+' (last edit '+now+')'+t[j:]
open(p,'w',encoding='utf-8').write(t)
