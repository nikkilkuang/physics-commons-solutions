"""Markdown tables from windows_scalar_*.json (or windows_tensor_*.json): for each window the guide exponent with the largest mean ln rho~.
usage: windows_table.py file.json [file.json ...]"""
import sys,json,numpy as np
R=sum([json.load(open(f)) for f in sys.argv[1:]],[]); f=lambda T:'∞' if T is None else '%g'%T
def best(L,T,x):
    g={}
    for r in R:
        if r['L']==L and r['T']==T and r['xc']==x and r['rc']==0: g.setdefault((r['M'],r['alpha']),[]).append(r)
    if not g: return None
    o=[]
    for (M,a),v in g.items(): l=np.array([r['lnrho'] for r in v]); o.append((l.mean(),max(np.mean([r['err'] for r in v])/len(v)**.5,l.std(ddof=1)/len(l)**.5 if len(l)>1 else 0),a,M))
    return max(o)
if __name__=='__main__':
    for T in sorted({r['T'] for r in R},key=lambda t:(t is not None,-(t or 0))):
        Ls=sorted({r['L'] for r in R if r['T']==T}); xs=sorted({r['xc'] for r in R if r['T']==T and r['rc']==0},reverse=True); print('\nT = %s\n'%f(T)); print('| u | '+' | '.join('log ρ̃(u), L = %d'%L for L in Ls)+' |'); print('|'+'---|'*(1+len(Ls)))
        for x in xs: b=[best(L,T,x) for L in Ls]; print('| %s | '%('→ 0' if x==0 else '%g'%x)+' | '.join('%.4f(%.0f)'%(q[0],max(1,1e4*q[1])) if q else '' for q in b)+' |')
