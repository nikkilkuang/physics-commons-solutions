"""which free amplitudes dominate the error?  Every group of amplitudes (same name, all levels and geometries) is fixed at its prior mean in turn and the reference fit is repeated.   usage: ATDATA=... dominant7.py xi[,xi]"""
import sys,os,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,at7
from at7 import *
from record7 import from_result
D=load_diag(); R=load_row(); NM=set(); grp=lambda n:re.sub(r'^A_(diag_|row_)?(s|p|t|pl|c)_','',n)
for x in [float(a) for a in sys.argv[1].split(',')]:
    r0=json.load(open(os.path.join(DATA,f'record7/xi_{x:g}.json')))['ref']; S=dict(START)|{x:from_result(r0)}; NM.clear()
    HOOK[0]=lambda pri:NM.update(grp(n) for n in pri if n[:2]!='d_' and n!='f'); q=fit(D,R,x,start=S,nit=60); S[x]=from_result(json.loads(json.dumps(q))); b=q['rt'][1],q['d']['s'][1],q['d']['c'][1],q['rp'][1]
    print(f"xi={x} all: rt {q['rt'][0]:.6f} err {b[0]:.6f} xs {.125+q['d']['s'][0]:.6f} err {b[1]:.6f} c err {b[2]:.6f} rp err {b[3]:.6f} chi2 {q['chi']:.1f} lnE {q['ev']:.1f} (stored: rt {r0['rt'][0]:.6f} {r0['rt'][1]:.6f} xs err {r0['d']['s'][1]:.6f} chi2 {r0['chi']:.1f} lnE {r0['ev']:.1f})",flush=True); out=[]
    for n in sorted(NM):
        def h(pri,n=n):
            for m in pri:
                if grp(m)==n: pri[m]=(pri[m][0],1e-12)
        HOOK[0]=h
        try: q=fit(D,R,x,start=S,nit=40); out.append((min(q['rt'][1]/b[0],q['d']['s'][1]/b[1],q['d']['c'][1]/b[2],q['rp'][1]/b[3]),n,q['rt'][1]/b[0],q['d']['s'][1]/b[1],q['d']['c'][1]/b[2],q['rp'][1]/b[3],q['rt'][0],q['chi']))
        except Exception as e: print(n,'failed',e)
    for t in sorted(out)[:9]: print('   without %-5s: errors x_t/4x_p x %.2f, x_s x %.2f, c x %.2f, 4x_p x_pl x %.2f;  rt %.5f chi2 %.1f'%t[1:],flush=True)
