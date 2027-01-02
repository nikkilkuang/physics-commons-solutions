import random, subprocess
from raw import *
random.seed(5); pts=[]
for _ in range(80): 
    kap=random.uniform(.001,.999); pts.append((kap,random.uniform(.05,.22),random.uniform(.01,1.56),random.uniform(-1.5,1.5),random.uniform(-1.5,1.5),random.uniform(.13,.6),random.uniform(0,6.28),1e-9))
for _ in range(40): pts.append((random.uniform(.001,.999),random.uniform(.05,.22),random.uniform(.01,1.56),random.uniform(-1.5,1.5),random.uniform(-1.5,1.5),1e-4,random.uniform(0,6.28),1e-9))
out=subprocess.run(['./probe_in'],input='\n'.join(' '.join(repr(x) for x in q) for q in pts)+'\n',capture_output=True,text=True).stdout.strip().split('\n')
m1=m2=0;n1=n2=0
for q,l in zip(pts,out):
    if 'kind' in l: continue
    v=[float(x) for x in l.split()]; P=Par(q[0],q[1]); R=innerF(P,mpf(q[2]),mpc(q[3],q[4]),mpf(q[5]),mpf(q[6]))
    if q[5]>.12: m1=max(m1,abs(R[2]-v[4]),abs(R[3]-v[6])); n1+=1
    else: m2=max(m2,abs(R[2]-v[12+4]),abs(R[3]-v[12+6])); n2+=1
print('direct quotient, t>=0.13:',n1,'points, max |raw-F_g,G_g| =',mp.nstr(m1,3)); print('derivative method (5.8), t=1e-4:',n2,'points, max diff',mp.nstr(m2,3))
