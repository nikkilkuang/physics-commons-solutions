"""M1 table: rigorous enclosures of B and of its scaled action (validated integrator orbit.hpp, 25600 steps) against the
independent non-rigorous shooting of rtbp.py/scan1.py (Runge-Kutta of order 8 in the original regularised variables)."""
import subprocess,re,sys,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
from rtbp import crit
from scan1 import find_B
rows=[]; jobs=[]
for mu in [1e-6,0.001,0.01,0.1,0.3,0.5,0.7,0.9,0.99,0.999]:
    RL,Gc,kc=crit(mu); D=1-RL*mu**(1/3)
    for fac in [1.0001,1.1,1.5,2.5]: jobs.append((mu,fac,D,1/(kc*fac),kc*fac))
def enc(j):
    mu,fac,D,p,k=j; e=1e-11; o=subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','torbit_mid')]+['%.17g'%v for v in (D-e,D+e,p*(1-1e-13),p*(1+1e-13))],capture_output=True,text=True).stdout
    n=[float(v) for pr in re.findall(r'\[([^,\]]+),([^\]]+)\]',o) for v in pr]; return o,n
with ThreadPoolExecutor(3) as ex: res=list(ex.map(enc,jobs))
for j,(o,n) in zip(jobs,res):
    if len(n)<6: print('PROBLEM',j,o.strip())
bad=0; print("mu      k/k_c   k        T_B rigorous enclosure           T_B numerical     inside | Im u_B(0)/k enclosure           numerical      inside")
for j,(o,n) in zip(jobs,res):
    if len(n)<6: bad+=1; continue
    mu,fac,D,p,k=j; x,TX,Ac,err=find_B(mu,k); s=x; c=1-mu; kap=mu**(1/3)
    from scan1 import v_axis
    w=v_axis(x,-1.0,c,kap,k*k/4-4/k); ub=(w/x+k)/k         # Z=x real, w=i w2: u=i(w2/x+k)
    u0,u1,T0,T1=n[2],n[3],n[4],n[5]; a=T0<=Ac<=T1; b=u0<=ub<=u1; bad+=not(a and b)
    print("%-7g %-7g %.5f [%.12f,%.12f] %.13f  %s | [%.8f,%.8f] %.9f %s"%(mu,fac,k,T0,T1,Ac,a,u0,u1,ub,b))
print("rows:",len(jobs)," numerical value outside the enclosure:",bad)
