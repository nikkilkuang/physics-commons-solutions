# Internal review, separately written code: the same with the rational leading coefficients.  usage: sums_rational.py
# own sum with the rational leading coefficients of the text/code ; independent implementation
import mpmath as mp
from sums import data, linfit, D, json
from fractions import Fraction as Fr
mp.mp.dps=40; q=lambda s: mp.mpf(Fr(s).numerator)/Fr(s).denominator
LE={'s0_E':('-6/5','23/30','23/5','-533/60','4747/1200'),'v1_E':('-24/5','2/15','92/5','1/15','-3313/300'),'g2_E':('-12','67/15','46','-677/6','41611/120'),'s0_B':('-2/45','1/90','-7/15','-7/180','-17/3600'),'v1_B':('-8/45','2/9','-28/15','-61/45','101/300'),'g2_B':('-4/9','53/45','-14/3','-683/90','5743/360')}
def tot(tag,n,low,J0,useq=True):
    F,dF,cR,raw=data(tag); c0,c1,d0,d1,d2=[q(x) for x in LE[tag]]; l2=6*mp.log(2); e0,e1=d0+l2*c0,d1+l2*c1      # (nu/2)^(-6dl): d_k -> e_k = d_k + 6 ln2 c_k
    Js=list(range(17-n,17)); nu=[mp.mpf(J)+0.5 for J in Js]; pc=[-3-2*k for k in range(n)]; pd=[-1-2*k for k in range(n)]
    c=linfit(nu,[F[J]-c0*v**3-c1*v for J,v in zip(Js,nu)],pc); e=linfit(nu,[dF[J]+6*mp.log(v)*F[J]-e0*v**3-e1*v for J,v in zip(Js,nu)],pd)
    s=sum(low.values())+sum(F[J] for J in range(J0,17)); a=mp.mpf(35)/2; s+=c0*mp.zeta(-3,a)+c1*mp.zeta(-1,a)+sum(x*mp.zeta(3+2*k,a) for k,x in enumerate(c)); return s+e[0]/6, s+d2/6, e[0]
for t,fac in (('E',mp.mpf(2)/3),('B',-mp.mpf(2)/3)):
    low=json.load(open(D+'low_%s.json'%t))['res']['None']; G=data('g2_'+t); V=data('v1_'+t); lt={J:mp.mpf(low['S']['2,%d'%J][0])-G[2][J] for J in range(6)}; lg={J:mp.mpf(low['S']['1,%d'%J][0])-V[2][J] for J in range(6)}
    for n in (6,7,8,9,10,11):
        a=tot('g2_'+t,n,lt,6); b=tot('v1_'+t,n,lg,6); print(t,n,'graviton: d2 fitted',mp.nstr((a[0]-2*b[0])*fac,11),' d2 rational',mp.nstr((a[1]-2*b[1])*fac,12),' fitted d2(tensor)',mp.nstr(a[2],10),' d2(vector)',mp.nstr(b[2],10))
