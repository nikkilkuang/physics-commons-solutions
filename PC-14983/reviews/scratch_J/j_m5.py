# M5: second ratio 1.3238 of (a). Compare a'_n (sp_a.json) with the distances D_n of w' from E at alpha_0 (own walk a0_v.json, eps=0), and with the model x_{j+1}=C (x_j-eps)^lam
import json,math
import j_model_a as MA
from j_ode import *
setprec(570); D=json.load(open('a0.json')); M=MA.ModelA().field([arb(v).mid() for v in D['q']]); E=dict(M.follow(*separatrix(M.F,M.S['S2'],'u',-1),1,3)); d=[MA.mlog(arb(y).mid()-E["S2I'"]) for i,(a,y) in enumerate(json.load(open('a0_v.json'))) if i%6==0]
J=json.load(open('solution/code/sp_a.json')); a=J['minus_ln_eps1']; lam=math.exp(J['abs_ln_lambda_gamma1']); r=lambda s:[(z-y)/(y-x) for x,y,z in zip(s,s[1:],s[2:])]
c=d[10]-a[9]; print('D_n - a_n - const :',['%.6f'%(d[n]-a[n-1]-c) for n in range(1,11)])
cor=[0]+[lam*math.exp(-(a[n-1]-a[n-2])) for n in range(2,11)]; print('minus lam*eps_n/x_(n-1) (model):',['%.6f'%(-x) for x in cor])
print('ratios of a_n           ',['%.6f'%x for x in r(a)]); print('ratios of D_n, n>=1     ',['%.6f'%x for x in r(d[1:])]); print('ratios of a_n - correction',['%.6f'%x for x in r([x-y for x,y in zip(a,cor)])],' lambda',round(lam,6))
# exact model with P(s)=C s^lam, eps_n solved by bisection in x=ln(1/eps)
from mpmath import mp,mpf,log,exp,findroot
mp.dps=140; L=mpf(lam); x0=mpf(a[0]); k=mpf(a[1])-cor[1]-L*x0      # ln(1/P(s)) = L ln(1/s)+k
def F(n,e):   # ln(1/x_n) - ln(1/eps), x_1=first intersection (does not depend on eps)
    s=x0
    for j in range(n-1): s=L*(-log(exp(-s)-exp(-e)))+k
    return s-e
A=[float(x0)]
for n in range(2,8):
    lo,hi=mpf(A[-1])+mpf(1)/10**9,mpf(A[-1])*3
    for it in range(200):
        m=(lo+hi)/2
        if F(n,m)>0: lo=m
        else: hi=m
    A.append(float(lo))
print('model x_(j+1)=C(x_j-eps)^lam: a_n =',['%.6f'%x for x in A],' ratios',['%.6f'%x for x in r(A)])
