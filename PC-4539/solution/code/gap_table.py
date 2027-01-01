"""Gap between the active state and the localised trajectories at the transition (solution.md 5.5); markdown.
 log rho~(0+;T): best value of the event chain at e=0 (make_tables.best);  log rho~_loc=log Lambda(N/2) from localised_slope.py: largest population, and extrapolated linearly in 1/M (both have a downward population bias).
usage: gap_table.py [T ...]   (default: inf and 1)        gap_table.py lambda   (log Lambda(alpha) from local_exponent.json, folded with the exact symmetry alpha -> 1-alpha)"""
import sys,json,os,numpy as np, make_tables as mt
D=mt.D; w=sys.argv[1:]
def loc():
    R=json.load(open(os.path.join(D,'localised_slope.json'))); o={}
    for L in sorted({r['L'] for r in R}):
        Ms=sorted({r['M'] for r in R if r['L']==L}); m=[];e=[]
        for M in Ms: v=[r for r in R if r['L']==L and r['M']==M]; l=np.array([r['lnL'] for r in v]); m.append(l.mean()); e.append(max(np.sqrt(np.sum([r['err']**2 for r in v]))/len(v),l.std(ddof=1)/len(l)**.5 if len(l)>1 else 0))
        o[L]=dict(M=Ms,l=m,e=e)
        if len(Ms)>1: k=Ms[-2]/Ms[-1]; o[L]['x']=(m[-1]-k*m[-2])/(1-k); o[L]['ex']=np.hypot(e[-1],k*e[-2])/(1-k)
        else: o[L]['x'],o[L]['ex']=m[-1],e[-1]
    return o
if __name__!='__main__': pass
elif w[:1]==['lambda']:
    R=json.load(open(os.path.join(D,'local_exponent.json'))); Ls=sorted({r['L'] for r in R}); al=sorted({r['alpha'] for r in R}); print('| α | '+' | '.join('log Λ(αN), L = %d'%L for L in Ls)+' |'); print('|'+'---|'*(1+len(Ls)))
    for a in al:
        c=[]
        for L in Ls: v=np.array([[r['lnL'],r['err']] for r in R if r['L']==L and r['alpha']==a and r['rc']==0]); c.append('%.4f(%.0f)'%(v[:,0].mean(),1e4*max(np.sqrt((v[:,1]**2).sum())/len(v),v[:,0].std(ddof=1)/len(v)**.5 if len(v)>1 else 0)) if len(v) else '')
        print('| %.2f | '%a+' | '.join(c)+' |')
else:
    S=mt.load(*mt.SC); o=loc(); TT=[None if x=='inf' else float(x) for x in w] or [None,1.0]
    print('| L | log ρ̃_loc (largest M) | log ρ̃_loc (M → ∞) | '+' | '.join('log ρ̃(0⁺), T = %s | gap'%mt.f(T) for T in TT)+' |'); print('|'+'---|'*(3+2*len(TT)))
    for L,q in o.items():
        c=[]
        for T in TT:
            b=mt.best(S,T,L,0); c.append('%.4f(%.0f) | **%.3f(%.0f)**'%(b['l'],max(1,1e4*b['e']),b['l']-q['x'],max(1,1e3*np.hypot(b['e'],q['ex']))) if b else ' | ')
        print('| %d | %.4f(%.0f) | %.4f(%.0f) | '%(L,q['l'][-1],max(1,1e4*q['e'][-1]),q['x'],max(1,1e4*q['ex']))+' | '.join(c)+' |')
