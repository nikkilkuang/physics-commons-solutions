"""Doubly spinning rings: Phi carried from the singly spinning net to every stored path with Omega2>0, comparison with S*."""
import sys; from phi_net import *
S1=['L15','C15','M15','L13','C13','L17','C17','L19','C19','L21','C21','L23','C23','L26','C26','L30','C30','L36','C36','L45','C45']
def ring_net(extra=(),**k):
    """net over the singly spinning paths (one seed per L-path) plus extra paths"""
    P0=paths([t for t in S1 if os.path.exists(os.path.join(data,t+'.jsonl'))]+list(extra),**k); D={}; loops=[]
    for root in ('L15','L17','L19','L21','L23','L26','L30','L36','L45'):
        Q={t:P0[t] for t in P0 if t==root or (t not in D and t not in ('L15','L17','L19','L21','L23','L26','L30','L36','L45'))}; d,l=net(Q,root,seed(P0[root])); D.update(d); loops+=l
    return P0,D,loops
if __name__=='__main__':
    tags=sys.argv[1:] or ['D45','D30','D21','D15','D13']; Q,D,loops=ring_net(tags,kmax=1e-3,xmax=5.)
    for t in tags:
        print(t); 
        if t in D: show(rows(Q[t],D[t]))
        else: print('not attached')
