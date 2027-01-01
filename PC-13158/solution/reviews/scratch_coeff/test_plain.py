# t-state with plain vertex operators instead of chi: direct convergent sums against the factorised formula
from trilib import *
import klt, fit, drive
x=mp.mpf('0.14')
n=500
emin=mp.mpf(3)/(2*(n-1)); ne=30; eps=[emin*(mp.mpf('0.08')/emin)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
def modes(seqs,mode=0):
    tot=[mp.mpf(0)]*ne; per=[]
    for ch,m_in,odd in seqs:
        setup(mode,n,ch,m_in,x)
        m1=m_in+ch[2]; m2=m1+ch[1]
        DM=[x*(m1**2-m_in**2)+2*i for i in range(n)]; DN=[x*(m2**2-m_in**2)+2*i for i in range(n)]
        if m1**2==m_in**2: DM[0]=mp.mpf(0)
        if m2**2==m_in**2: DN[0]=mp.mpf(0)
        T=table(0,0,drive.weights(DN,eps),drive.weights(DM,eps)); lib.clear()
        v=[T[i][i] for i in range(ne)]; per.append(v); tot=[a+b for a,b in zip(tot,v)]
    return tot,per
# p (no degenerate intermediate state)
tot,per=modes(drive.SEQ['p'][1])
t=fit.fam([2+2*x,2-8*x,4-14*x],5)
print("p plain: modes",[mp.nstr(fit.FP(tot,eps,t,0,k)[0],14) for k in (20,25,30)]," KLT",mp.nstr(klt.full(x,(1,1,-4),1,(),())/2,14))
# t
tot,per=modes(drive.SEQ['t'][1])
t=fit.fam([2-2*x,2-8*x,2+8*x,4-2*x],5,1,[4-2*x])
E3p=[fit.FP(tot,eps,t,0,k)[0] for k in (20,25,30)]
# S2 = sum' OO/D^2 for charges via 1 and via 3 (plain): coefficients of (1-r)^(-x) squared
S2=mp.mpf(0)
for off in (x*(9-4),x*(1-4)):
    S2+=mp.nsum(lambda k: (mp.rf(x,k)/mp.factorial(k))**2/(off+2*k)**2,[0,mp.inf])
print("t plain: modes E3'",[mp.nstr(v,14) for v in E3p]," -S2:",mp.nstr(E3p[0]-S2,14))
for e in (mp.mpf(10)**-8,):
    for r in ((.7,.6),(1,0.2),(.3,-1.1)):
        a=klt.full(x,(1,-1,-4),2,(),(),(e*r[0],e*r[1])); klt.memo.clear(); b=klt.full(x,(1,-1,-4),2,(),(),(-e*r[0],-e*r[1])); klt.memo.clear()
        print("   KLT",r,mp.nstr((a+b)/2,14),mp.nstr(a,12))
