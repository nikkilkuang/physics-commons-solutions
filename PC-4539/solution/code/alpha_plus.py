"""Exponent of the slow algebraic freezing at finite time (solution.md, 5.3).  ln Lambda(alpha N) of the scale-invariant chain for alpha < 1/2 (local_exponent.job) -> alpha_-(rho) from Lambda(alpha_- N)=rho, and by the symmetry
Lambda(a)=Lambda(N-a) (5.5; a = exponent on the departing state = guide exponent + 1) alpha_+ = 1-alpha_-.  Weight of the frozen histories: Z_fr e^{N r0 t} ~ (r0 t)^{-alpha_+ N}.
usage: alpha_plus.py out.json nproc nseed L [L ...]   |   alpha_plus.py table out.json"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, local_exponent as le
from multiprocessing import Pool
AL=(.04,.10,.16,.22,.28,.34,.40,.46); le.SZ.update({6:(1200,60),8:(1000,50),12:(600,36)})
def table(f):
    R=json.load(open(f)); import make_tables as mt; S=mt.load(*mt.SC); print('| L | '+' | '.join('α₋ → α₊, T = %s'%mt.f(T) for T in (.3,.5,1.,2.,None))+' |'); print('|'+'---|'*6)
    for L in sorted({r['L'] for r in R}):
        a=sorted({r['alpha'] for r in R if r['L']==L}); y=np.array([np.mean([r['lnL'] for r in R if r['L']==L and r['alpha']==q]) for q in a]); x=np.array(a)+1/L**2; c=np.polyfit(np.concatenate([x,1-x]),np.concatenate([y,y]),6); g=np.linspace(x[0],.5,2000); v=np.polyval(c,g); o=[]
        for T in (.3,.5,1.,2.,None): b=mt.best(S,T,L,0); o.append('%.2f → %.2f'%((lambda q:(q,1-q))(g[np.argmin(abs(v-b['l']))])) if b and v[0]>b['l'] else '< %.2f'%x[0] if b else '')
        print('| %d | '%L+' | '.join(o)+' |'); print('<!-- L=%d ln Lambda: %s -->'%(L,', '.join('%.2f: %.4f'%(p,q) for p,q in zip(x,y))))
if __name__=='__main__':
    if sys.argv[1]=='table': table(sys.argv[2]); sys.exit()
    out,npr,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); Ls=[int(v) for v in sys.argv[4:]]; [epm.G2(L,64,'OBc') for L in Ls]; J=[(L,al,777*L+10*i+r) for L in Ls for r in range(ns) for i,al in enumerate(AL)]; R=[]
    with Pool(npr) as p:
        for r in p.imap_unordered(le.job,J): R.append(r); print(r,flush=True); json.dump(R,open(out,'w'))
    table(out)
