import mpmath as mp, second_order as so
mp.mp.dps=90
# recompute constants in higher precision
so.x=mp.mpf('0.14'); so.q=mp.sqrt(so.x); so.a=mp.mpf(3)/(2*(1+so.x)); so.b=2*so.x+mp.mpf(1)/2-3*so.a*so.x
so.c11=so.q*(1-so.a); so.c2=mp.mpf(1)/2-so.a*so.x; so.h=mp.mpf(1)/2
so.Nmax=2200
x=so.x
F,FO,FI,FF=so.series(1,1,1,0)
print([mp.nstr(v,8) for v in FF[:6]],[mp.nstr(v,8) for v in FO[:6]],[mp.nstr(v,8) for v in FI[:6]])
pref=2*mp.mpf(4)**(-2*x)
pLL=[u*v for u,v in zip(FF,F)]; pLR=[u*v for u,v in zip(FO,FI)]
D=[mp.mpf(i) for i in range(so.Nmax+1)]
def finite(prod,power,exps,lo,hi):
    ne=len(exps)+1
    eps=[lo*(hi/lo)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
    A=mp.matrix(ne,ne); B=mp.matrix(ne,1)
    for i,e in enumerate(eps):
        t=mp.exp(-e); w=mp.mpf(1); s=mp.mpf(0)
        for k in range(1,len(prod)):
            w*=t; s+=prod[k]/D[k]**power*w
        A[i,0]=1; B[i]=s
        for k,p in enumerate(exps): A[i,k+1]=e**p
    return mp.lu_solve(A,B)[0]
for hi in ('0.5','1.0'):
  for pm in (5,7,9):
    ex=so.fam([-2-2*x,-2+2*x,mp.mpf(1)],pm)
    LL=pref*finite(pLL,1,ex,mp.mpf('0.08'),mp.mpf(hi)); LR=pref*finite(pLR,1,ex,mp.mpf('0.08'),mp.mpf(hi))
    print(hi,pm,len(ex),mp.nstr(LL,12),mp.nstr(LR,12),"S_sig row,diag",mp.nstr(2*(LL+LR),10),mp.nstr(2*(LR-LL),10))
print("wanted S_sigma:", 0.0272937-0.0442602, -0.0170194+0.0319963)
