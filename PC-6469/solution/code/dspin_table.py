"""Doubly spinning rings: Phi carried from the singly spinning net to every stored path with Omega2>0, comparison with S*."""
import sys; from phi_net import *
S1=['L15','M15','L13','L17','L19','L21','L23','L26','L30','L36','L45']      # singly spinning rings with the analytic reference metric; every L-path starts at a small ring and has its own start value of Phi
def ring_net(extra=(),**k):
    """net over the singly spinning paths (one seed per L-path) plus extra paths"""
    P0=paths([t for t in S1 if os.path.exists(os.path.join(data,t+'.jsonl'))]+list(extra),**k); D={}; loops=[]
    for root in ('L15','L17','L19','L21','L23','L26','L30','L36','L45'):
        Q={t:P0[t] for t in P0 if t==root or (t not in D and t not in ('L15','L17','L19','L21','L23','L26','L30','L36','L45'))}; d,l=net(Q,root,seed(P0[root])); D.update(d); loops+=l
    return P0,D,loops
if __name__=='__main__':
    tags=sys.argv[1:]; Q,D,loops=ring_net(tags,kmax=1e-3,xmax=5.)
    for t in tags:
        print(t); 
        if t in D: show(rows(Q[t],D[t]))
        else: print('not attached')
