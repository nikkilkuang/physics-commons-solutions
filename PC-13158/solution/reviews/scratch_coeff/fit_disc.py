import sys, pickle
from disc import *
mp.mp.dps=40
x=mp.mpf('0.14')
def fam(starts,pmax,ints,extra=()):
    L=[]
    for s in list(starts)+([mp.mpf(1)] if ints else []):
        p=s
        while p<pmax:
            if all(abs(p-r)>mp.mpf(10)**-12 for r,_ in L) and abs(p)>mp.mpf(10)**-12: L.append((p,0))
            p+=1
    for p in extra: L.append((mp.mpf(p),1))
    if not ints:
        for p in (4,8):
            if p<pmax: L.append((mp.mpf(p),0))
    return sorted(L)
def FP(v,eps,terms,i0,i1):
    ne=len(terms)+1; idx=np.linspace(i0,i1-1,ne)
    sel=sorted(set(int(round(k)) for k in idx))
    if len(sel)<ne: return None
    A=mp.matrix(ne,ne); b=mp.matrix(ne,1)
    for r,i in enumerate(sel):
        e=mp.mpf(repr(eps[i]).split("'")[1]) if "'" in repr(eps[i]) else mp.mpf(str(eps[i])); A[r,0]=1; b[r]=mp.mpf(np.format_float_scientific(v[i],precision=22))
        for k,(p,l) in enumerate(terms): A[r,k+1]=e**p*(mp.log(e) if l else 1)
    s=mp.lu_solve(A,b); return s[0]
if __name__=="__main__":
    d=pickle.load(open("disc_%s.pkl"%sys.argv[1],"rb")); ch=d['charges']; n1,n2=ch[0],ch[1]
    dl=lambda n: x*n*n+(4 if n==1 else 0)/2*mp.mpf(1)   # dimension of O (x+2) or V
    D1=x+2 if n1==1 else x*n1**2; D2=x+2 if n2==1 else x*n2**2
    st=[2-(D1+D2-x*(n1-n2)**2),2-(D1+D2-x*(n1+n2)**2)]
    print("starts",[mp.nstr(s,5) for s in st],"n",d['n'],"ratio",d['ratio'])
    eps=d['eps']; ne=len(eps)
    for ia,a in enumerate(d['assign']):
        v=d['out'][ia]; print(a)
        for ints in (False,True):
            for pmax in (2,3,4,5):
                t=fam(st,pmax,ints); row=[]
                for i1 in (ne-16,ne-12,ne-8,ne-4,ne):
                    r=FP(v,eps,t,0,i1); row.append(mp.nstr(r,11) if r is not None else '-')
                print("   ints",int(ints),"pmax",pmax,"terms",len(t),"eps<",mp.nstr(mp.mpf(float(eps[ne-17+4])),2),row)
