# compare probe_in (C++) with the raw vector field; argument: number of points, box half width
import random, subprocess, sys
from raw import *
n=int(sys.argv[1]); r=float(sys.argv[2]); random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 1)
pts=[]
while len(pts)<n:
    kap=random.choice([random.uniform(r,1-r),1-r,2*r+1e-3]); p=random.uniform(max(.02,2*r),.22+.02*(kap>.95)); s=random.uniform(r,1.57-r); b=(random.uniform(-1.5,1.5),random.uniform(-1.5,1.5)); t=random.choice([random.uniform(.15,.6),random.uniform(.004,.15)]); chi=random.uniform(0,6.28)
    pts.append((kap,p,s,b[0],b[1],t,chi,r))
out=subprocess.run(['./probe_in'],input='\n'.join(' '.join(repr(x) for x in q) for q in pts)+'\n',capture_output=True,text=True).stdout.strip().split('\n')
names=['FW','GW','FG','GG','X1']; worst={}; viol=0; used=0; wid={}
for q,l in zip(pts,out):
    v=l.split(); modes=[]
    if 'kind' in l: continue
    nums=[float(x) for x in v]; used+=1
    kap,p,s,b1,b2,t,chi,_=q
    tests=[(kap,p,s,t,chi)] if r<1e-5 else [(kap+random.uniform(-r,r),p+random.uniform(-r,r),s+random.uniform(-r,r),t+random.uniform(-r,r),chi+random.uniform(-r,r)) for _ in range(3)]+[(kap+random.choice([-r,r]),p+random.choice([-r,r]),s+random.choice([-r,r]),t+random.choice([-r,r]),chi+random.choice([-r,r]))]
    for (a,pp,ss,tt,cc) in tests:
        if a<=0: continue
        P=Par(a,pp); R=innerF(P,mpf(ss),mpc(b1,b2),mpf(tt),mpf(cc))
        for m in range(2):
            for i,nm in enumerate(names):
                c,e=nums[12*m+2*i],nums[12*m+2*i+1]
                if c!=c: continue
                d=abs(R[i]-c); key=nm+('/dir' if m==0 else '/der'); worst[key]=max(worst.get(key,0),float(d)); wid[key]=max(wid.get(key,0),e)
                if d>e*(1+1e-9)+1e-15: viol+=1; print('VIOLATION',key,q,float(R[i]),c,e)
        if r<1e-5:
            d=abs(R[5]-mpc(nums[24],nums[25])); worst["b_B'"]=max(worst.get("b_B'",0),float(d)); worst['rho']=max(worst.get('rho',0),float(abs(R[6]-nums[26])))
print('points used',used,'violations',viol); print('largest |raw - centre|:',{k:'%.2g'%v for k,v in worst.items()}); print('largest enclosure radius:',{k:'%.2g'%v for k,v in wid.items()})
