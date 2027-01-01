"""Where does the rise of chi2 come from when the relations (A)-(D) are imposed (Section 1, last column of the main table), and what do the constants of the flow do near close packing (Sections 4.2, 5.3)?
(1) all fugacities: reference fit with free deviations and with (A)-(D) imposed; largest residual of a level in units of 3e-7 (the assumed error), largest |amplitude-mean|/prior width, and the parts of chi2 that belong to the data and to the priors.
(2) xi<=.1: the same two fits with the constant r6 of du/dt (T Tbar coupling) varied, r6=0...-35, all other constants exact: which value do the dimer data prefer?  The exact value is -17.10 (ttbar7.py).
(3) xi<=.2: the same two fits with the prior width of gamma(20), .1 in the reference, multiplied by 3 and 10.
(4) xi<=.1: the same two fits with the flow of g, x_p and u cut at lower orders:  a: k5,r4 (through g^5 in g, g^4 in x_p and u);  b: a and r6;  c: all constants (reference).
(5) xi<=.6: the same two fits with the prior width 2 instead of 10 for the g^6 amplitude of x_t (at7.nuis).
Every fit is started from the stored result of record7.py and, for (2) and (4), also from the neighbouring value and from the starting points of record7.py;  the converged fit with the highest evidence is kept.  Result: data/record7/kside.json.    usage: kside7.py nproc"""
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import record7 as rec,at7,numpy as np
from at7 import load_diag,load_row,DATA,fit,from_result,START,K5,K6,K7,R6,R8
from multiprocessing import Pool
from atdata import XIALL as XALL
R6S=(0.,-5.,-10.,-15.,-20.,-25.,-30.,-35.); CUT=dict(a=(K5,0.,0.,0.,0.),b=(K5,0.,0.,R6,0.),c=at7.FLOW); AT=('s','t','pl','c'); D=R=None
def ld():
    global D,R
    if D is None: D,R=load_diag(),load_row()
def old(xi,f): return json.load(open(os.path.join(DATA,f'record7/xi_{xi:g}.json')))['AT imposed' if f=='AT' else 'ref']
def parts(a):
    xi,f=a; ld(); q=fit(D,R,xi,start=dict(START)|{xi:from_result(old(xi,f))},full=True,**rec.VAR['AT imposed' if f=='AT' else 'ref']); d=sorted(((v/3e-7,'%s %d %s'%t) for t,v in q['res']),key=lambda t:-abs(t[0])); p=sorted((((t[0]-t[2])/t[3],n) for n,t in q['p'].items() if t[3]>1e-11),key=lambda t:-abs(t[0]))
    return dict(xi=xi,fix=f,chi=float(q['chi']),stored=old(xi,f)['chi'],conv=bool(q['conv']),data=float(sum(v*v for v,_ in d)),prior=float(sum(v*v for v,_ in p)),res=[(float(v),n) for v,n in d[:4]],pull=[(float(v),n) for v,n in p[:4]],ndata=len(d),npull=len(p))
def gwidth(a):
    xi,f,m=a; ld(); q=fit(D,R,xi,start=dict(START)|{xi:from_result(old(xi,f))},nit=60,gamw=m,**rec.VAR['AT imposed' if f=='AT' else 'ref'])
    return dict(xi=xi,fix=f,width=.1*m,chi=float(q['chi']),conv=bool(q['conv']),rt=[float(v) for v in q['rt']],rp=[float(v) for v in q['rp']],gam=[float(q['P'][2]),float(q['err'][2])])
def best(xi,f,con,S):
    b=None
    for s in S:
        try: q=fit(D,R,xi,start=dict(START)|{xi:tuple(s)},nit=60,k5=con,**rec.VAR['AT imposed' if f=='AT' else 'ref'])
        except Exception: continue
        if b is None or (q['conv'],q['ev'])>(b['conv'],b['ev']): b=q
    return b,dict(xi=xi,fix=f,chi=float(b['chi']),ev=float(b['ev']),conv=bool(b['conv']),rt=[float(v) for v in b['rt']],rp=[float(v) for v in b['rp']])
def chain(a):
    xi,f=a; ld(); o=[]; last=from_result(old(xi,f)); S0=[last]+rec.starts(xi)[:3]
    for r in R6S: b,d=best(xi,f,(K5,K6,K7,r,R8),[last]+S0); last=from_result(b); o.append(dict(d,r6=r))
    return o
def cuts(a): xi,f,c=a; ld(); return dict(best(xi,f,CUT[c],[from_result(old(xi,f))]+rec.starts(xi))[1],cut=c)
N0=at7.nuis
def nuis2(kind,g,k,*a): return [(n,v,m,w/5 if (n=='g6' and kind=='m' and k=='t') else w) for n,v,m,w in N0(kind,g,k,*a)]
def six(a):
    xi,f=a; ld(); at7.nuis=nuis2
    try: return best(xi,f,at7.FLOW,[from_result(old(xi,f))]+rec.starts(xi)[:3])[1]
    finally: at7.nuis=N0
def parab(k,v):
    """maximum and width of ln E(r6) from the three highest points"""
    i=min(max(int(np.argmax(v)),1),len(v)-2); c=np.polyfit(k[i-1:i+2],v[i-1:i+2],2); return float(-c[1]/(2*c[0])),float((-2*c[0])**-.5)
if __name__=='__main__':
    out=os.path.join(DATA,'record7/kside.json'); X=[x for x in XALL if x<=.1]
    with Pool(int(sys.argv[1])) as P:
        r=P.map_async(parts,[(x,f) for x in XALL for f in ('free','AT')],chunksize=1); s=P.map_async(chain,[(x,f) for x in X for f in ('free','AT')],chunksize=1); w=P.map_async(gwidth,[(x,f,m) for x in XALL if x<=.2 for f in ('free','AT') for m in (1.,3.,10.)],chunksize=1); c=P.map_async(cuts,[(x,f,c) for x in X for f in ('free','AT') for c in CUT],chunksize=1)
        d=P.map_async(six,[(x,f) for x in XALL if x<=.6 for f in ('free','AT')],chunksize=1); A=r.get(); S=[q for o in s.get() for q in o]; W=w.get(); C=c.get(); H6=d.get()
    g={(q['xi'],q['fix'],q['r6']):q for q in S}; opt={f:parab(R6S,[sum(g[x,f,k]['ev'] for x in X) for k in R6S]) for f in ('free','AT')}; oneby={f'{x:g} {f}':parab(R6S,[g[x,f,k]['ev'] for k in R6S]) for x in X for f in ('free','AT')}
    json.dump(dict(parts=A,r6=S,r6opt=opt,r6one=oneby,gam=W,cut=C,six=H6),open(out,'w'))
    for q in A: print(f"xi={q['xi']:<5} {q['fix']:<4} chi2 {q['chi']:.1f} (stored {q['stored']:.1f}){'' if q['conv'] else '*'} = data {q['data']:.1f} + priors {q['prior']:.1f}; largest residuals/3e-7: "+', '.join(f'{n} {v:+.2f}' for v,n in q['res'][:3])+'; largest (amplitude-mean)/width: '+', '.join(f'{n} {v:+.2f}' for v,n in q['pull'][:3]))
    print('r6   : '+' '.join(f'{k:+7.1f}' for k in R6S))
    for x in X:
        for f in ('free','AT'): print(f'xi={x:<5} {f:<4} chi2 '+' '.join(f"{g[x,f,k]['chi']:6.1f}{' ' if g[x,f,k]['conv'] else '*'}" for k in R6S)+f"   r6 of highest evidence {oneby[f'{x:g} {f}'][0]:+.1f}({oneby[f'{x:g} {f}'][1]:.1f})")
        print(f'xi={x:<5} x_t/4x_p-1 [1e-5] '+' '.join(f"{1e5*(g[x,'free',k]['rt'][0]-1):+.1f}({1e5*g[x,'free',k]['rt'][1]:.1f})" for k in R6S))
    for f in ('free','AT'): print(f'{f:<4} sum over xi: ln E relative to r6=0: '+' '.join(f"{sum(g[x,f,k]['ev']-g[x,f,0.]['ev'] for x in X):+6.1f}" for k in R6S)+f'   -> r6 = {opt[f][0]:.1f} +- {opt[f][1]:.1f}   (exact {R6:.2f})')
    print('constants of the flow (a: k5,r4; b: + r6; c: all):')
    h={(q['xi'],q['fix'],q['cut']):q for q in C}
    for x in X: print(f'xi={x:<5} '+' | '.join(f"{k}: x_t/4x_p-1 {1e5*(h[x,'free',k]['rt'][0]-1):+.1f}({1e5*h[x,'free',k]['rt'][1]:.1f})e-5, chi2 {h[x,'free',k]['chi']:.1f} -> {h[x,'AT',k]['chi']:.1f}{'' if h[x,'free',k]['conv'] and h[x,'AT',k]['conv'] else '*'}" for k in CUT))
    print('prior width 2 instead of 10 of the g^6 amplitude of x_t:'); h={(q['xi'],q['fix']):q for q in H6}
    for x in XALL:
        if x<=.6: a,b=h[x,'free'],h[x,'AT']; print(f"xi={x:<5} x_t/4x_p-1 {1e5*(a['rt'][0]-1):+.1f}({1e5*a['rt'][1]:.1f})e-5, chi2 {a['chi']:.1f} -> {b['chi']:.1f}{'' if a['conv'] and b['conv'] else '*'}   (width 10: {1e5*(old(x,'free')['rt'][0]-1):+.1f}({1e5*old(x,'free')['rt'][1]:.1f})e-5, {old(x,'free')['chi']:.1f} -> {old(x,'AT')['chi']:.1f})")
    print('prior width of gamma(20):')
    for q in W: print(f"xi={q['xi']:<5} {q['fix']:<4} width {q['width']:.1f}  chi2 {q['chi']:5.1f}{' ' if q['conv'] else '*'} gamma {q['gam'][0]:+.4f}({q['gam'][1]*1e4:.0f})"+(f"  x_t/4x_p-1 {1e5*(q['rt'][0]-1):+.1f}({1e5*q['rt'][1]:.1f})e-5  4x_p*x_plaq-1 {1e5*(q['rp'][0]-1):+.1f}({1e5*q['rp'][1]:.1f})e-5" if q['fix']=='free' else ''))
