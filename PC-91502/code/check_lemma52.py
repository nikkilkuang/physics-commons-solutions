# Numerical constants used in the proof of Lemma 5.2 (a priori bounds), evaluated with directed slack visible; and a test of the lemma on the 70 known matched triples.
import mpmath as mp, re
mp.mp.dps=30
z2=[mp.besseljzero(1,m) for m in range(1,17)]
z3=[mp.findroot(lambda s: mp.sin(s)-s*mp.cos(s),(m+0.5)*mp.pi-0.05) for m in range(1,17)]
p=lambda x: mp.nstr(x,8)
print('z_16:',p(z2[15]),p(z3[15]),' z_1:',p(z2[0]),p(z3[0]),' z_2:',p(z2[1]),p(z3[1]))
# (i) upper bounds for lambda with m_2>=2
l2=(1+mp.sqrt(1+2*z2[0]**2))/z2[0]**2; l3=(3+mp.sqrt(9+3*z3[0]**2))/z3[0]**2
print('(i) lambda < ',p(l2),'(<0.4435)',p(l3),'(<0.5618)')
# (ii)
print('(ii) d=2: sqrt((1-0.4435^2)/2) =',p(mp.sqrt((1-mp.mpf('0.4435')**2)/2)),'(>0.63);  d=3: 1-sqrt(7/9) =',p(1-mp.sqrt(mp.mpf(7)/9)),'(>0.118), 6*0.118 =',0.118*6)
r=[z3[m]/z3[m+1] for m in range(15)]; print('     z_m/z_{m+1} increasing for m<=15 (d=3):',all(r[i]<r[i+1] for i in range(14)),' z_14/z_15 =',p(r[13]))
c=mp.sqrt(mp.mpf('0.708')*(1-r[13]**3)); print('     d=3 constant sqrt(0.708(1-(z14/z15)^3)) =',p(c),'; times sqrt(1-1/z_2) =',p(c*mp.sqrt(1-1/z3[1])),'(>=0.33)')
# (iii) d=2
L=mp.mpf('0.4435'); x1=mp.mpf('0.3')*(1+L)/(1-L); u2=x1/(6-x1/7); u1=x1/(4-u2)
t2=2*(1+L)*mp.mpf('0.3')/(mp.mpf('0.63')*z2[1]); t3=L*x1*mp.log(z2[15]**2/x1)/(1-x1/z2[1]**2)
print('(iii) d=2: x1 <',p(x1),' u1 <',p(u1),' terms',p(2*u1),p(t2),p(t3),' sum',p(2*u1+t2+t3),'< 4')
L=mp.mpf('0.5618'); r13=mp.mpf('0.3')*(2+L)/(1-L); r12=r13**(mp.mpf(2)/3); u2=r12/(7-r12/8); u1=r12/(5-u2)
t2=(2+L)*mp.mpf('0.3')/(mp.mpf('0.33')*z3[1]**2); t3=L*r12
print('      d=3: r1^3 <',p(r13),' r1^2 <',p(r12),' u1 <',p(u1),' terms',p(u1),p(t2),p(t3),' sum',p(u1+t2+t3),'< 3')
# the lemma on the known triples (floating point lists data/btriples_d*.txt)
for d,z in ((2,z2),(3,z3)):
    rows=[l.split() for l in open(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/data/btriples_d%d.txt'%d) if l.strip() and not l.startswith('#')]
    bad=0; mr=[mp.inf]*5
    for r in rows:
        m1,m2,m3=map(int,r[1:4]); l,C,r1,r2,r3=map(mp.mpf,r[4:9])
        if d==2: a=2*(1+l)-l**2*z[m2-2]**2; b=z[m1-1]**2*(1+l)/(1-l)-C; c=l*r3-mp.mpf('0.63')
        else: a=3*(1+2*l)-l**2*z[m2-2]**2; b=z[m1-1]**3*(1+2*l)/(2*(1-l))-C; c=max(l*r3-1, l**2-mp.mpf('0.708')*(1-l)*(1-(z3[13]/z3[14])**3)/r3**2)
        e=C-mp.mpf('0.3') if m1==1 else mp.inf
        x=r1**2 if d==2 else None
        # relation (5.3) for the pairs (1,2),(2,3),(1,3)
        rr=(r1,r2,r3); mu=[d*s**d/(s**d+C) for s in rr]; res=0
        for i,j in ((0,1),(1,2),(0,2)):
            if d==2: X,Y=rr[i]**2,rr[j]**2; v=mu[i]*mu[j]-2*(1-l)-l**2*X*Y*mp.log(Y/X)/(Y-X)
            else: s,t_=rr[i],rr[j]; v=mu[i]*mu[j]/3-2*(1-l)-l**2*s**2*t_**2/(s**2+s*t_+t_**2)
            res=max(res,abs(v))
        bad+= not (a>0 and b>0 and c>0 and e>0); mr=[min(mr[0],a),min(mr[1],b),min(mr[2],c),min(mr[3],e),max(0 if mr[4]==mp.inf else mr[4],res)]
    print('d=%d: %d known triples, violations of Lemma 5.2: %d; smallest margins (i),(i),(ii),(iii):'%(d,len(rows),bad),[p(x) for x in mr[:4]],' largest residual of (5.3):',mp.nstr(mr[4],3))
