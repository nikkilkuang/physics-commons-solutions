"""Spatial correlations of the active phase at the transition (solution.md, 5.5): event chain at e = 0, improved proposals and adapted guide (as scan_guided.py).
c_i = T(r_i/r0-1) (T = inf: 1-(1-|sigma_i|)_+^{3/2}) is the local cost = excess escape rate of site i in units of r0/T.  From the structure factor S(q) = <|c_q|^2>/N of the guided population:
correlation function C(r) = <c_i c_{i+r}>_c/<c_i^2>_c along the axis and the diagonal (the mean is subtracted in each configuration, so sites without correlation give -1/(N-1)), and S(q)/<c^2>_c at the smallest wave vectors (number of correlated sites).
usage: corr_length.py out.json nproc L:M:T:alpha:u0 [...]   (T = inf allowed)   |   corr_length.py table out.json"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
def cost(W,T): v=1-np.clip(1-np.abs(W),0,None)**1.5; return v if T is None else T*np.expm1(v/T)
def job(a):
    import scan_guided as sg, guide2 as g2
    L,M,T,al,u0,seed=a; N=L*L; mode=0 if T is None else 1; TT=T or 1.0; rng=np.random.default_rng(seed); t0=time.time(); W=sg.start(L,mode,TT,u0,M,rng,'OBc'); g2.load_q(T); S=np.zeros((L,L)); k=[]; ln=[]
    for p in range(10):
        o=g2.gchain2(L,mode,TT,0.0,W,2*N,8,int(rng.integers(1<<62)),al*N,x0=0.0,lam=1.0,nc=-6,variant='OBc'); ln.append(float(o['lnrho'].mean()))
        if p<4: continue
        c=cost(W.astype(float),T).reshape(M,L,L); c=c-c.mean((1,2),keepdims=True); S+=(np.abs(np.fft.fft2(c))**2).mean(0)/N; k.append(float(1/o['obs'][:,0].mean()))
    S/=6; C=np.fft.ifft2(S).real; C0=C[0,0]; return dict(L=L,M=M,T=T,alpha=al,seed=seed,rc=int(o['rc']),lnrho=float(np.mean(ln[4:])),kT=float(np.mean(k)),var=float(C0),ax=[float(v) for v in (C[0,:L//2+1]+C[:L//2+1,0])/2/C0],di=[float(C[i,i]/C0) for i in range(L//2+1)],Sx=[float(v) for v in (S[0,1:6]+S[1:6,0])/2/C0],Sd=[float(S[i,i]/C0) for i in range(1,4)],sec=time.time()-t0)
def table(R):
    print('| T | L | C(1,0) | C(1,1) | C(2,0) | C(3,0) | C(4,0) | −1/(N−1) | S(q)/S₀ at the three smallest q along the axis |'); print('|'+'---|'*9)
    for T in sorted({r['T'] for r in R},key=lambda t:t or 1e9):
        for L in sorted({r['L'] for r in R if r['T']==T}):
            G=[r for r in R if r['T']==T and r['L']==L]; m=lambda f:np.mean([f(r) for r in G]); print('| %s | %d | '%('∞' if T is None else '%g'%T,L)+' | '.join('%.3f'%m(f) for f in (lambda r:r['ax'][1],lambda r:r['di'][1],lambda r:r['ax'][2],lambda r:r['ax'][3],lambda r:r['ax'][4],lambda r:-1/(L*L-1)))+' | '+', '.join('%.2f'%m(lambda r,i=i:r['Sx'][i]) for i in range(3))+' |')
if __name__=='__main__':
    if sys.argv[1]=='table': table(json.load(open(sys.argv[2]))); sys.exit()
    import epm; from multiprocessing import Pool; out,npr=sys.argv[1],int(sys.argv[2]); J=[]
    for i,w in enumerate(sys.argv[3:]): L,M,T,al,u0=w.split(':'); J.append((int(L),int(M),None if T=='inf' else float(T),float(al),float(u0),4100+i))
    for L in sorted({j[0] for j in J}): epm.G2(L,64,'OBc')
    R=[]
    with Pool(npr) as p:
        for r in p.imap_unordered(job,J): R.append(r); json.dump(R,open(out,'w')); print(r['L'],r['T'],'%.4f'%r['lnrho'],'%.3f'%r['kT'],np.round(r['ax'][:5],3),np.round(r['Sx'],2),'%.0fs'%r['sec'],flush=True)
    table(R)
