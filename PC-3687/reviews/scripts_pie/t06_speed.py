import sys,time; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
for (s,t) in ((-20+7j,20.3+0.2j),(-150+60j,100.3+0.2j),(-300+100j,200.4+0.2j),(3.2+0.1j,200.4+0.2j),(-390+3j,200.4+0.2j)):
    for pr in (400,800,1600):
        ctx.prec=pr; a=time.time(); v=NI(s,t); b=time.time(); u=NII(s,t); c=time.time()
        print(s,t,pr,"NI relrad %.1e"%float((abs(v).rad()/abs(v).mid()) if float(abs(v).mid())!=0 else 9),"%.4fs"%(b-a),"NII relrad %.1e"%float(abs(u).rad()/abs(u).mid()),"%.4fs"%(c-b))
