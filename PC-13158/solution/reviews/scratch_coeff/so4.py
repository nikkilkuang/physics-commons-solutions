# second-order table with the flat smooth cut-off exp(-(eps*D)^4)
import mpmath as mp, second_order as so
mp.mp.dps=60
so.x=mp.mpf('0.14'); so.q=mp.sqrt(so.x); so.a=mp.mpf(3)/(2*(1+so.x)); so.b=2*so.x+mp.mpf(1)/2-3*so.a*so.x
so.c11=so.q*(1-so.a); so.c2=mp.mpf(1)/2-so.a*so.x; so.h=mp.mpf(1)/2
x=so.x; h=so.h
def finite(prod,D,power,exps,emin,emax,extra=0):
    ne=len(exps)+1+extra
    eps=[emin*(emax/emin)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
    A=mp.matrix(ne,len(exps)+1); B=mp.matrix(ne,1)
    base=[p_/d**power if d!=0 else mp.mpf(0) for p_,d in zip(prod,D)]
    for i,e in enumerate(eps):
        s=mp.fsum(b_*mp.exp(-(e*d)**4) for b_,d in zip(base,D) if e*d<4)
        A[i,0]=1; B[i]=s
        for k,p in enumerate(exps): A[i,k+1]=e**p
    return mp.lu_solve(A,B)[0]
def fam(starts,pmax,ints=4):
    L=[]
    for s in starts:
        p=s
        while p<pmax:
            if all(abs(p-r)>mp.mpf(10)**(-20) for r in L) and abs(p)>mp.mpf(10)**(-20): L.append(p)
            p+=1
    p=mp.mpf(ints)
    while p<pmax: L.append(p); p+=ints
    return sorted(L)
def S(j,power=1,pmax=5,emax='0.08',xfac=1):
    LL=LR=mp.mpf(0); emax=mp.mpf(emax)
    if j=='sigma':
        F,FO,FI,FF=so.series(1,1,1,0)
        pref=2*mp.mpf(4)**(-2*x)
        D=[mp.mpf(i) for i in range(so.Nmax+1)]
        ex=fam([-2-2*x+power-1,-2+2*x+power-1],pmax); emin=mp.mpf(3)/so.Nmax
        return (pref*finite([u*v for u,v in zip(FF,F)],D,power,ex,emin,emax), pref*finite([u*v for u,v in zip(FO,FI)],D,power,ex,emin,emax))
    if j=='0': seqs=[(0,+1,-1)]; w=[mp.mpf(1)]
    if j=='p': seqs=[(1,1,-1),(1,-1,1),(1,-1,-1)]; w=[h,h,h]
    if j=='t': seqs=[(2,1,-1),(2,-1,1)]; w=[h,h]
    for (m0,nI,nO),ww in zip(seqs,w):
        F,FO,FI,FF=so.series(0,nO,nI,m0)
        off=x*((m0+nI)**2-m0**2); D=[off+2*i for i in range(so.Nmax+1)]
        st=(-2-2*x) if nO*nI<0 else (-2+2*x)
        ex=fam([st+power-1],pmax); emin=mp.mpf(3)/(2*so.Nmax)
        LL+=ww*finite([u*v for u,v in zip(FF,F)],D,power,ex,emin,emax)
        LR+=ww*finite([u*v for u,v in zip(FO,FI)],D,power,ex,emin,emax)
    return LL,LR
if __name__=="__main__":
    so.Nmax=1200
    for pm,em in ((4,'0.05'),(6,'0.05'),(6,'0.1')):
        res={}
        for j in ('0','sigma','p','t'):
            LL,LR=S(j,1,pm,em); res[j]=(2*(LL+LR),2*(LR-LL))
        print("pmax",pm,"emax",em)
        for g in (0,1):
            print("row " if g==0 else "diag", mp.nstr(res['0'][g],12), *[mp.nstr(res[j][g]-res['0'][g],12) for j in ('sigma','p','t')],flush=True)
