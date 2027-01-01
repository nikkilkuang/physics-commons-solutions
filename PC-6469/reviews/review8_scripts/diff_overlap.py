import sys,os,json,numpy as np
sys.path.insert(0,'scratch/r8/run/solution/code')
import thermo as th, phi_net as pn, tables6 as t6, check_lines as cl
have=lambda tags:[t for t in tags if os.path.exists(os.path.join(th.data,t+'.jsonl'))]
exec(open('recount.py').read().split("for name,tags in")[0].split("def loc")[1].join(["def loc",""]))
P=pn.paths(have(t6.S1+t6.COLD+t6.DS),kmax=1e-3,xmax=t6.XC); l=json.load(open(os.path.join(th.data,'rows_rings.json')))['loops']
c={}
for z in l:
    t,u,k,o1,o2,*_=z; x=np.array([np.log(k),np.log(o1-1),o2]); A,B=loc(P[t],x),loc(P[u],x); mine=any(abs(abs(a@b)-1)<1e-5 for a in A for b in B); his=any(abs(abs(a@b)-1)<1e-6 for a in cl.dirs(P,t,x) for b in cl.dirs(P,u,x))
    if mine!=his: 
        print(z[:5],'%.1e'%z[6],'mine',mine,'his',his,'| dirs t',[v.round(3).tolist() for v in cl.dirs(P,t,x)],'u',[v.round(3).tolist() for v in cl.dirs(P,u,x)],'| loc',[v.round(3).tolist() for v in A],[v.round(3).tolist() for v in B])
