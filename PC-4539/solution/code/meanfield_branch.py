"""Mean-field version: activity against the distance e = T(psi/r0+1) to the transition (solution.md, 5.2): how does k approach its finite limit k(s*-)?
For ln rho~ = ln rho~(0+) - x the maximum of the saddle point (5.3) gives e and T k/r0.   usage: meanfield_branch.py out.json nproc T [T ...]  (inf allowed)   |   meanfield_branch.py table out.json"""
import os,sys,json; os.environ.setdefault('OMP_NUM_THREADS','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, meanfield as mf
from multiprocessing import Pool
Q=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/meanfield.json'))); J2=Q['J2']
def job(a):
    T,x=a; q=[r for r in Q['rows'] if r['T']==T][0]; rho=np.exp(q['lnrho']-x); e,D,_=mf.emax(rho,T,J2); f,lam,o=mf.phi(rho,D,T,J2); ev,k,d2,P0=o.top(rho,lam,True); return dict(T=T,x=x,e=float(e),kT=float(k),D=float(D))
def table(R):
    print('| T | e | T k/r₀ | e/[κ(κ−κ₀)], κ = T k/r₀ |'); print('|---|---|---|---|')
    for T in sorted({r['T'] for r in R},key=lambda t:t or 1e9):
        v=sorted([r for r in R if r['T']==T],key=lambda r:r['x']); k0=v[0]['kT']
        for r in v: print('| %s | %.4f | %.4f | %s |'%('∞' if T is None else '%g'%T,max(r['e'],0) if r['x'] else 0,r['kT'],'%.2f'%(r['e']/(r['kT']*(r['kT']-k0))) if r['x'] else ''))
if __name__=='__main__':
    if sys.argv[1]=='table': table(json.load(open(sys.argv[2]))); sys.exit()
    Ts=[None if a=='inf' else float(a) for a in sys.argv[3:]]; J=[(T,x) for T in Ts for x in (0.,.005,.01,.02,.04,.08,.12)]; R=[]
    with Pool(int(sys.argv[2])) as p:
        for r in p.imap_unordered(job,J,chunksize=1): R.append(r); json.dump(R,open(sys.argv[1],'w'))
    table(R)
