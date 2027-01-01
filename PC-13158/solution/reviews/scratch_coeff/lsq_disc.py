# weighted least squares over many eps points; scan windows, truncation orders, integer powers -> value and spread
import sys, pickle
from disc import *
from fit_disc import fam
mp.mp.dps=40
x=mp.mpf('0.14')
num=lambda v: mp.mpf(np.format_float_scientific(v,precision=22))
def lsq(v,eps,terms,i0,i1,pcut):
    idx=range(i0,i1); m=i1-i0; ne=len(terms)+1
    if m<ne+2: return None
    A=mp.matrix(m,ne); b=mp.matrix(m,1)
    for r,i in enumerate(idx):
        e=num(eps[i]); w=1/(e**pcut+mp.mpf(10)**-17*e**mp.mpf('-2.28'))   # weight: truncation error e^pcut plus rounding
        A[r,0]=w; b[r]=w*num(v[i])
        for k,(p,l) in enumerate(terms): A[r,k+1]=w*e**p*(mp.log(e) if l else 1)
    s,res=mp.qr_solve(A,b); return s[0],res
def starts(ch):
    n1,n2=ch[0],ch[1]; D=lambda n: x+2 if n==1 else x*n*n
    return [2-(D(n1)+D(n2)-x*(n1-n2)**2),2-(D(n1)+D(n2)-x*(n1+n2)**2)]
if __name__=="__main__":
    for nm in sys.argv[1:]:
        d=pickle.load(open("disc_%s.pkl"%nm,"rb")); st=starts(d['charges']); eps=d['eps']; ne=len(eps)
        print("==",nm,"n",d['n'],"ratio",d['ratio'],"eps",mp.nstr(num(eps[0]),3),mp.nstr(num(eps[-1]),3))
        for ia,a in enumerate(d['assign']):
            allv=[]
            for ints in (False,True):
                for pmax in (3,4,5):
                    t=fam(st,pmax,ints); row=[]
                    for i1 in (ne-16,ne-10,ne-5,ne):
                        r=lsq(d['out'][ia],eps,t,0,i1,min(p for p in (st[0]+k for k in range(20)) if p>=pmax))
                        row.append(mp.nstr(r[0],9)+"("+mp.nstr(r[1],2)+")" if r else '-')
                        if r and ((not ints and pmax>=4)): allv.append(r[0])
                    print(a,"ints",int(ints),"pmax",pmax,"n",len(t),row)
            if allv: print("   -> mean",mp.nstr(sum(allv)/len(allv),9),"min",mp.nstr(min(allv),9),"max",mp.nstr(max(allv),9))
