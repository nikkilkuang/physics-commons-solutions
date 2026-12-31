# (S2),(S3) for the points alpha_0 of 6.4, item 5: the other outgoing separatrix w_2 of I and the other incoming separatrix w'_2 of I' (own integrator).  usage: j_w2.py a|b bits number_of_sections
# trapped: from some moment on the orbit crosses only the sections of one triangle (f_23 for w_2, f_12 for w'_2), or none, and the oriented intersections with one section are monotone and stay on one side of the separatrix of I (I')
import sys,json,time
import j_model_a as MA, j_model_b as MB
from j_ode import *
m,b,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); setprec(b); t0=time.time(); p=json.load(open('solution/code/sp_a.json' if m=='a' else 'b_state.json'))['p']; M=(MA.ModelA() if m=='a' else MB.ModelB()).field([arb(v).mid() for v in p]); mlog=MA.mlog
for nm,v,kind,sg,ref in (("w_2",'I','u',1,"I'I"),("w'_2","I'",'s',-1,"I'I")):
    x,y=separatrix(M.F,M.S[v],kind,1 if v=='I' else -1); T=[]
    while len(T)<n and time.time()-t0<(27 if nm=='w_2' else 55):
        r=M.O.go(x,y,sg,M.sec); T.append((r[0],r[1]))
        if r[0] in('exit','max'): break
        x,y=M.sec[r[0]][0],r[1].mid()
    s=M.sepsec("I'I",'s' if nm=='w_2' else 'u'); pos=[(u-s) for e,u in T if e=="I'I"]
    print(m,nm,[a[0] for a in T]); print('   signed position on I->I relative to the separatrix of',v,':',[float(u) for u in pos],' time',round(time.time()-t0,1),flush=True)
print('sign of the side of f_12 on the section (w or E side): E -',float(M.follow(*separatrix(M.F,M.S['S2'],'u',-1),1,2)[1][1]-M.sepsec("I'I",'s')))
