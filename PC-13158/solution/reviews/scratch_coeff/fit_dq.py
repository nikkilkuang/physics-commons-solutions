import sys, pickle
import mpmath as mp
mp.mp.dps=90
from fit_disc import fam
def FPq(v,eps,terms,i0,i1):
    ne=len(terms)+1; m=i1-i0
    if m<ne: return None
    sel=sorted(set(int(round(i0+k*(m-1)/float(ne-1))) for k in range(ne)))
    if len(sel)<ne: return None
    A=mp.matrix(ne,ne); b=mp.matrix(ne,1)
    for r,i in enumerate(sel):
        A[r,0]=1; b[r]=v[i]
        for k,(p,l) in enumerate(terms): A[r,k+1]=eps[i]**p*(mp.log(eps[i]) if l else 1)
    return mp.lu_solve(A,b)[0]
if __name__=="__main__":
    for nm in sys.argv[1:]:
        d=pickle.load(open("dq_%s.pkl"%nm,"rb")); x=mp.mpf(d['x']); n1,n2=d['charges'][:2]; D=lambda n: x+2 if n==1 else x*n*n
        st=[2-(D(n1)+D(n2)-x*(n1-n2)**2),2-(D(n1)+D(n2)-x*(n1+n2)**2)]; eps=d['eps']; ne=len(eps)
        print("==",nm,d['assign'],"n",d['n'],"eps",mp.nstr(eps[0],3),mp.nstr(eps[-1],3))
        for r,v in d['res'].items():
            for ints in (False,):
                for pmax in (4,5,6,7):
                    t=fam(st,pmax,ints); row=[]
                    for i1 in (ne*5//10,ne*6//10,ne*7//10,ne*8//10,ne*9//10,ne):
                        s=FPq(v,eps,t,0,i1); row.append(mp.nstr(s,10) if s is not None else '-')
                    print("  ratio",round(r,2),"ints",int(ints),"pmax",pmax,"n",len(t),row)
