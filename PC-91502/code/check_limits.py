import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from firstorder import *
from mpmath import quad, diff
mp.dps=30
# Lemma 3: d_n'(s) = -2/(s^{d-1} b_n(s)^2) int_0^s t^{d-1} b_n^2 dt
for d in (2,3):
    for n,s in ((1,mpf('0.7')),(1,mpf(5)),(3,mpf('2.2'))):
        dn=lambda t: n-t*b(d,n+1,t)/b(d,n,t)
        print('Lemma3 d=%d n=%d'%(d,n), mp.nstr(diff(dn,s)+2/(s**(d-1)*b(d,n,s)**2)*quad(lambda t:t**(d-1)*b(d,n,t)**2,[0,s]),5))
# limits of U_n, V_n at a matched triple
T={2:(1.6594698,4.7100691,8.0801,0.23033462),3:(2.4808696,5.4868415,8.8702075,0.30584616)}
for d in (2,3):
    x=polish(d,T[d]); B=[Ball(d,x[j],x[3]) for j in range(3)]; A,C=B[0].A(),B[0].C()
    for n in (20,80,320):
        r=[]
        for j in range(3):
            s=x[j]; U,V=UV(B[j],n)
            u,v=((s**2,-C/s**2) if d==2 else ((C/2-s**3)/A,3*C/(2*A*s**2)))
            r.append((mp.nstr(U-u,3),mp.nstr(V-v,3)))
        print('d=%d n=%d (U-u,V-v):'%(d,n),r)
    u=[(s**2 if d==2 else (C/2-s**3)/A) for s in x[:3]]; v=[(-C/s**2 if d==2 else 3*C/(2*A*s**2)) for s in x[:3]]
    print('   limit det(1,u,v)=',mp.nstr(det(matrix([[1,u[j],v[j]] for j in range(3)])),8),' translation: U_2=',[mp.nstr(UV(B[j],2)[0],15) for j in range(3)],' expected',mp.nstr(-C if d==2 else 2*C/A,15), ' U_1=',[mp.nstr(cm(d,1)*B[j].Km(1)/B[j].G(0),8) for j in range(3)])
