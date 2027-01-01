import fit, so4, second_order as so
from trilib import *
x=mp.mpf('0.14')
so.Nmax=1200
for pm,em in ((3,'0.05'),(5,'0.05')):
    LL2,LR2=so4.S('t',2,pm,em); print("t: sum OO/D^2  LL",mp.nstr(LL2,12)," LR",mp.nstr(LR2,12))
V=1/mp.sqrt(2)
for key in ('p','t'):
    eps,LL,LR=fit.load(key,1200); ne=len(eps); st,lg=fit.starts(key)
    for nm,T,corr in (('LL',LL,LL2),('LR',LR,LR2)):
        for off in (0,5):
            v=[(T[i][i+off]+T[i+off][i])/2 for i in range(ne-off)]; ee=eps[:ne-off]
            for pmax in (3,4,5):
                t=fit.fam(st,pmax,1,lg); row=[]
                for i1 in (ne-off-24,ne-off-20,ne-off-16,ne-off-12):
                    s=fit.FP(v,ee,t,0,i1); row.append(mp.nstr(s[0]-(V*corr if key=='t' else 0),10) if s is not None else '-')
                print(key,nm,"off",off,"pmax",pmax,"n",len(t),row,flush=True)
