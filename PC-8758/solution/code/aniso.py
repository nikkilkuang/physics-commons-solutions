# direction dependence of the mode power at equal |n|^2, and exponents of the {-1,0,1}^d family
import sys,numpy as np
sys.path.insert(0,'./src'); from ana import load,mean_err
D,m=int(sys.argv[1]),sys.argv[2]; Ls=[int(x) for x in sys.argv[3:]]; R={}
for L in Ls:
    l,c,B,W,info=load(f'./data/d{D}/d{D}m{m}_L{L}_*.bin')
    if len(B): mu,e=mean_err(B,W); R[L]={k:(mu[i],e[i]) for i,k in enumerate(c)}
z=lambda *n:'P'+'.'.join(map(str,list(n)+[0]*(D-len(n))))
for L in R:
    r=R[L]; f=lambda a,b:'%.3f(%.3f)'%(r[a][0]/r[b][0],r[a][0]/r[b][0]*np.hypot(r[a][1]/r[a][0],r[b][1]/r[b][0]))
    s=f'L={L}: P(2)/P(1111)={f(z(2),z(1,1,1,1))}'
    if D>=5: s+=f' P(21)/P(11111)={f(z(2,1),z(1,1,1,1,1))}'
    if z(2,2) in r and z(2,1,1,1,1) in r and D>=5: s+=f' P(22)/P(21111)={f(z(2,2),z(2,1,1,1,1))}'
    if z(3) in r: s+=f' P(3)/P(221)={f(z(3),z(2,2,1))}'
    print(s)
fam=[z(*([1]*j)) for j in range(1,D+1)]
print('2alpha_eff for n in {0,1}^d with j ones:')
for a in R:
    for b in R:
        if b==2*a: print(f' {a}->{b}',' '.join('j=%d:%.3f(%.3f)'%(j+1,np.log(R[b][k][0]/R[a][k][0])/np.log(b/a),np.hypot(R[a][k][1]/R[a][k][0],R[b][k][1]/R[b][k][0])/np.log(b/a)) for j,k in enumerate(fam) if k in R[a] and k in R[b]))
