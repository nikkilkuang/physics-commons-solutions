# finite parts of the third-order sums by removal of the known powers of eps
import sys, pickle
from trilib import *
mp.mp.dps=60
import second_order as so, so4
x=mp.mpf('0.14')
def fam(starts,pmax,step=1,logs=(),ints=(4,8)):
    L=[]
    def put(p,l):
        if all(abs(p-r)>mp.mpf(10)**(-20) or l!=m for r,m in L) and (abs(p)>mp.mpf(10)**(-20)): L.append((p,l))
    for s in starts:
        p=s
        while p<pmax: put(p,0); p+=step
    for s in logs:
        p=s
        while p<pmax: put(p,1); p+=step
    for p in ints:
        if p<pmax: put(mp.mpf(p),0)
    return sorted(L)
def FP(vals,eps,terms,i0,i1,nfit=None):
    """collocation / least squares on eps[i0:i1]; rows weighted to have comparable size"""
    idx=list(range(i0,i1)); ne=len(terms)+1
    if nfit is None: nfit=ne
    if len(idx)<nfit: return None
    sel=[idx[int(round(k*(len(idx)-1)/float(nfit-1)))] for k in range(nfit)]
    A=mp.matrix(nfit,ne); b=mp.matrix(nfit,1)
    pm=terms[0][0]
    for r,i in enumerate(sel):
        e=eps[i]; w=mp.mpf(1)
        A[r,0]=w; b[r]=w*vals[i]
        for k,(p,l) in enumerate(terms): A[r,k+1]=w*e**p*(mp.log(e) if l else 1)
    if nfit==ne: sol=mp.lu_solve(A,b)
    else: sol=mp.qr_solve(A,b)[0]
    return sol
def starts(key):
    if key=='t': return [-2-2*x,-8*x,8*x],[-2*x]
    if key=='p': return [-2+2*x,-8*x,-14*x],[]
    if key=='s': return [-2-2*x,-2+2*x,-8*x,8*x,-14*x,18*x],[-2*x]
    if key=='B': return [-2-2*x,-2+2*x,-2+6*x],[-2*x]
def load(key,n):
    d=pickle.load(open("raw_%s_%d.pkl"%(key,n),"rb")); eps=d['eps']; ne=len(eps)
    r8=1/mp.sqrt(2)**3
    pref=r8 if d['mode']==0 else 8*r8*mp.mpf(4)**(-x*(18 if key=='s' else 3))
    LL=[[mp.mpf(0)]*ne for _ in range(ne)]; LR=[[mp.mpf(0)]*ne for _ in range(ne)]
    for ch,m_in,odd,res in d['out']:
        full=sum(1<<k for k in odd)
        for (s,t),T in res.items():
            tgt=LL if s==full else LR
            mult=1
            if key!='B' and s!=full: mult=1  # LR : one of the two (equal) assignments
            for i in range(ne):
                for j in range(ne): tgt[i][j]+=pref*mult*T[i][j]
    return eps,LL,LR
if __name__=="__main__":
    key=sys.argv[1]; n=int(sys.argv[2])
    eps,LL,LR=load(key,n); ne=len(eps); st,lg=starts(key)
    for name,T in (('LL',LL),('LR',LR)):
        print(name)
        for off in (0,6):    # eps2 index shifted against eps1
            v=[(T[i][i+off]+T[i+off][i])/2 for i in range(ne-off)]; ee=eps[:ne-off]
            for step in (1,2):
                for pmax in (2,3,4,5):
                    terms=fam(st,pmax,step,lg)
                    row=[]
                    for i1 in (ne-off-24,ne-off-16,ne-off-8,ne-off):
                        s=FP(v,ee,terms,0,i1)
                        row.append(mp.nstr(s[0],10) if s is not None else '-')
                    print("  off",off,"step",step,"pmax",pmax,"nterms",len(terms)," eps<",[mp.nstr(ee[k-1],2) for k in (ne-off-24,ne-off-16,ne-off-8,ne-off)],row,flush=True)
