"""Stored spectra of the diagonal cylinders with an odd number of sites (data/odd/o7.jsonl, o9.jsonl) against dense matrices written directly from the model definition (no C code, no symmetry reduction inside the matrix).
Row of N sites on a lattice diagonal; site i has the bonds up-left a[2i], up-right a[2i+1], down-left b[2i], down-right b[2i+1]; at most one of them is occupied, weight xi if none.  The elementary square between the sites i and i+1 has the parallel
pairs (up-right of i, down-left of i+1) and (down-right of i, up-left of i+1), weight W each.  Q = (shift of the bonds by one) x V;  K=0: invariant under the shift by two bonds (one site).      usage: test_odd.py > ../data/tests/odd.txt"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,itertools,numpy as np
from atdata import DATA
def states(N): return np.array([s for s in itertools.product((0,1),repeat=2*N) if not any(s[i] and s[(i+1)%(2*N)] for i in range(2*N))])
def dense(A,N,xi,W):
    UL,UR=A[:,0::2],A[:,1::2]; ULn=np.roll(UL,-1,1); V=np.zeros((len(A),len(A)))      # ULn: up-left bond of the site i+1
    for i in range(len(A)): k=UL[i]+UR[i]+UL+UR; V[i]=(k.max(1)<2)*float(xi)**(k==0).sum(1)*W**((UR[i]&ULn).sum(1)+(UR&ULn[i]).sum(1))
    return V
if __name__=='__main__':
    for N,xs in ((7,(3.4,1.0,.2,.02)),(9,(3.4,.2))):
        A=states(N); ix={tuple(s):i for i,s in enumerate(A)}; n=len(A); p1=np.array([ix[tuple(np.roll(s,1))] for s in A]); orb=np.full(n,-1); m=0
        for i in range(n):
            if orb[i]<0:
                j=i
                while orb[j]<0: orb[j]=m; j=p1[p1[j]]
                m+=1
        B=np.zeros((n,m)); B[np.arange(n),orb]=1; B/=np.sqrt(B.sum(0)); S=np.zeros((n,n)); S[p1,np.arange(n)]=1
        for l in open(os.path.join(DATA,f'odd/o{N}.jsonl')):
            d=json.loads(l)
            if d['xi'] not in xs: continue
            e=np.linalg.eigvals(B.T@S@dense(A,N,d['xi'],np.exp(1/d['T']))@B); e=np.sort(e.real[abs(e.imag)<1e-9*abs(e).max()]); pos=np.log(e[e>0][::-1]); neg=np.log(-e[e<0]); st=sorted([d['pb'],d['tb']],reverse=True)
            print(f"N={N} xi={d['xi']} T={d['T']}: {n} states, {m} with K=0;  ln|q| stored - dense: two largest positive (pb, tb) {st[0]-pos[0]:+.1e} {st[1]-pos[1]:+.1e};  largest negative (plb) {d['plb']-neg[0]:+.1e}",flush=True)
