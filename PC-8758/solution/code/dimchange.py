#!/usr/bin/env python3
"""change of the isotropic correction of every model between a reference dimension (alpha known) and other dimensions, for given values of alpha there: I_m(k; D) - I_m(k; D0), relative to k0 = 0.8 (the constant A_m is free in both fits).
 usage: dimchange.py models Dref:Lmin:alpha:err D:Lmin:alpha:err:label ...   ; alpha = 'fit': protocol fit of tables/headline_d{D}.json; models without data in one of the two dimensions are left out there. k values: env K (default 0.1,0.2,0.3)"""
import sys,os,json,numpy as np
A=sys.argv[1:]; allm=A[0].split(','); ref=A[1].split(':'); k0=.8; K=[float(v) for v in os.environ.get('K','0.1,0.2,0.3').split(',')]
src=open('./src/transfer3.py').read(); head=src[:src.index("R=[reference(")]
def have(D,m,L0): return sum(os.path.exists(f'./data/red/d{D}m{m}_L{L}.npz') for L in (12,16,24,32,48,64,96,128,192,256) if L>=int(L0))>=2
def fit(D,L0,al,e0,ms):
    import io,contextlib
    sys.argv=['x',str(D),','.join(ms),'0','0','1','2:32:0.3869:0.0004']; g={}
    exec(head,g)
    with contextlib.redirect_stdout(io.StringIO()): r=g['reference'](int(D),int(L0),float(al),float(e0))
    return r
print('| d | assumed alpha(d) | k | '+' | '.join(f'change of I, m = {m}' for m in allm)+' | mean over the models | standard deviation between the models |\n|---|---|---|'+'---|'*(len(allm)+2)); C={}
for a in A[2:]:
    D,L0,al,e0,lab=a.split(':')
    if al=='fit': al=f"{json.load(open(f'./solution/tables/headline_d{D}.json'))['protocol']['alpha']:.4f}"
    ms=[m for m in allm if have(D,m,L0) and have(ref[0],m,ref[1])]; key=tuple(ms)
    if len(ms)<2: continue
    if key not in C: C[key]=fit(*ref,ms)
    c0,S0,nm=C[key]; c1,S1,nm1=fit(D,L0,al,e0,ms); assert nm==nm1
    J=lambda m,k: np.array([(k**float(n[1:n.index('[')])-k0**float(n[1:n.index('[')]))*(n.endswith(f'[{m}]')) for n in nm])
    for k in K:
        G=np.array([J(m,k) for m in ms]); d=G@(c1-c0); V=G@(S0+S1)@G.T; u=np.ones(len(ms))/len(ms); f=dict(zip(ms,[f'{x:+.3f}({np.sqrt(v):.3f})' for x,v in zip(d,np.diag(V))])); print(f'| {D} | {al} ({lab}) | {k} | '+' | '.join(f.get(m,'-') for m in allm)+f' | {u@d:+.3f}({np.sqrt(u@V@u):.3f}) | {d.std(ddof=1):.3f} |',flush=True)
