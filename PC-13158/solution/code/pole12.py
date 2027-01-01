"""Second-order term g12^2 of the (1,2) operator with the constant residues used until version 10 ('old', option p12=False) and with the complete pole terms ('new', function DS12 of at7.py): reference fits, free and with (A)-(D) imposed,
with the reference widths and (xi>=.05) with the narrowest prior choice of chiat7.py (s=.1, kG=1).  One start per fit: at xi=.02, where the free fit has two minima, chiat7.py is decisive.  Test: a shift delta of the coefficient S12 of x_t (+ row, - diagonal geometry) as a free parameter; its value and error follow from the evidence at delta=-.5, 0, .5 (or further out, until the maximum is bracketed).
usage: pole12.py nproc [xi,xi,...]  (nproc=0: only print the stored results)  -> data/record7/pole12.json, pole12.txt (output)"""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math,at7
from multiprocessing import Pool
OUT=os.path.join(at7.DATA,'record7'); XS=(.001,.005,.02,.05,.1,.15,.2,.3,.4,.6); PRI=dict(reference={},narrow=dict(s=.1,kG=1.)); FIX=('s','t','pl','c'); S0=at7.S12; XLO=at7.X12LO; DEL=(-4.,-3.,-2.,-1.,0.,1.,2.)
def task(a):
    xi,new,pr,imp,d=a; D=at7.load_diag(); R=at7.load_row(); S=dict(at7.START); o=json.load(open(f'{OUT}/xi_{xi:g}.json')); r=o.get('AT imposed') if imp else o['ref']; S[xi]=at7.from_result(r or o['ref'])
    at7.X12LO=XLO if new else .262      # version 10: no second-order coefficient below x_p=.262 (xi=.6)
    at7.S12=lambda g,j,x:S0(g,j,x)+((d if g=='row' else -d) if j=='t' and x>=at7.X12LO else 0.)
    q=at7.fit(D,R,xi,start=S,fix=FIX if imp else (),full=True,opt=dict(p12=bool(new)),**PRI[pr]); return a,dict(chi=q['chi'],ev=q['ev'],conv=q['conv'],n=q['n'],rt=q['rt'],rp=q['rp'],s=q['d']['s'],c=q['d']['c'],P=[float(v) for v in q['P']],kind=q['kind'])
def missing(q):
    """pole terms that were missing in version 10 (the second one before the l^-4 term is subtracted), in units of g12(20)^2, row geometry"""
    x=at7.th.xp_of(q['kind'],q['P'][0]); g=q['P'][6]**2; L=math.log(22*2**.5/20); xl=x; f3=x+1/x-3; return dict(x=x,one={j:(at7._rho(j,x)-at7._rho(j,at7._x0[0]))/f3 for j in ('p','t','pl')},two={j:at7._r4(j,at7._x0[1])/(x+1/x-4) for j in ('p','t','pl')})
if __name__=='__main__':
    X=tuple(float(a) for a in sys.argv[2].split(',')) if len(sys.argv)>2 else XS; T=[(x,n,p,i,0.) for x in X for n in (0,1) for p in PRI for i in (0,1) if p=='reference' or x>=.05]+[(x,n,'narrow',1,d) for x in X if x>=.05 for n in (0,1) for d in DEL if d]
    if sys.argv[1:2]==['0']: X=()      # only print the stored results
    with Pool(max(int(sys.argv[1]),1) if len(sys.argv)>1 else 4) as P: R=dict(P.imap_unordered(task,sorted([t for t in T if t[0] in X],key=lambda t:t[0]),chunksize=1))
    O=[]
    for x in X:
        r=dict(xi=x,missing=missing(R[x,1,'reference',0,0.]))
        for n,k in ((0,'old'),(1,'new')): r[k]={p:dict(free=R[x,n,p,0,0.],imp=R[x,n,p,1,0.]) for p in PRI if p=='reference' or x>=.05}
        for n,k in ((0,'old'),(1,'new')):
            if x<.05: continue
            e={d:R[x,n,'narrow',1,d]['ev'] for d in DEL if R[x,n,'narrow',1,d]['conv']}; m=max(e,key=e.get); y=sorted(e); i=y.index(m)
            if 0<i<len(y)-1: a,b,c=e[y[i-1]],e[m],e[y[i+1]]; h=y[i+1]-m; k2=(a+c-2*b)/h**2; r[k]['delta']=(m+(a-c)/(2*(a+c-2*b))*h,1/math.sqrt(-k2)) if k2<0 else None
            else: r[k]['delta']=None
        O.append(r)
    if X: json.dump(O,open(f'{OUT}/pole12.json','w'))
    O=json.load(open(f'{OUT}/pole12.json')); u=lambda v,e:f"{1e5*v:+.2f}({1e5*e:.2f})"
    R=at7._R12; x0=at7._x0; print('residues of S12 (spin-4 part) at x+1/x=3, in brackets -(5/8 T_j+5/48 W_j): '+', '.join(f'{j} {R[j,0][0]:+.5f} [{-at7._rho(j,x0[0]):+.5f}]' for j in at7.ALL)); print('at x+1/x=4, in brackets from the zero modes of the dimension-6 operators (fitted to p and t): '+', '.join(f'{j} {R[j,0][1]:+.5f} [{at7._r4(j,x0[1]):+.5f}]' for j in ('p','t','pl'))); print('at 2/x-2x=6 (scalar part): '+', '.join(f'{j} {R[j,1][2]:+.5f}' for j in ('p','s')))
    for r in O:
        m=r['missing']; print(f"xi={r['xi']:g}  x_p(20)={m['x']:.4f}  missing part of S12 (row), (1) pole at x+1/x=3: "+' '.join(f"{j} {v:+.3f}" for j,v in m['one'].items())+"; (2) pole term at x+1/x=4: "+' '.join(f"{j} {v:+.3f}" for j,v in m['two'].items()))
        for p in [p for p in PRI if p in r['old']]:
            for k in ('old','new'): f,i=r[k][p]['free'],r[k][p]['imp']; print(f"    {p:9s} {k}: chi2/{f['n']} free {f['chi']:5.1f} imposed {i['chi']:5.1f} rise {i['chi']-f['chi']:5.1f}  lnE {f['ev']:.1f} {i['ev']:.1f}  1e5*(x_t/4x_p-1) {u(f['rt'][0]-1,f['rt'][1])} (4x_p x_plaq-1) {u(f['rp'][0]-1,f['rp'][1])} (x_s-1/8) {u(*f['s'])} (c-1) {u(*f['c'])}"+('' if f['conv'] and i['conv'] else ' (not converged)'))
        if r['old'].get('delta') or r['new'].get('delta'): print('    shift of S12 of x_t preferred by the data (narrow, imposed): '+', '.join(f"{k} {r[k]['delta'][0]:+.2f}({r[k]['delta'][1]:.2f})" if r[k].get('delta') else f'{k} no maximum' for k in ('old','new')))
