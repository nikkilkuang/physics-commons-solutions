# usage: run_disc.py name n1,n2,n3 assign n  ; assign like "01|2;02|1"
import sys, time, pickle
from disc import *
name=sys.argv[1]; charges=tuple(int(v) for v in sys.argv[2].split(',')); n=int(sys.argv[4]); ne=int(sys.argv[5]) if len(sys.argv)>5 else 40
ratio=mp.mpf(sys.argv[6]) if len(sys.argv)>6 else mp.mpf(1); emax=mp.mpf(sys.argv[7]) if len(sys.argv)>7 else mp.mpf('0.12')
p=lambda s: tuple(int(c) for c in s)
assign=[(p(a.split('|')[0]),p(a.split('|')[1])) for a in sys.argv[3].split(';')]
emin=mp.mpf(3)/(n-12)*max(1,1/ratio) if ratio<1 else mp.mpf(3)/(n-12)
eps=[emin*(emax/emin)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
epsl=[ld(e) for e in eps]; epsj=[ld(e*ratio) for e in eps]
t0=time.time(); out=labelled('0.14',charges,assign,n,n,epsj,epsl)
pickle.dump(dict(eps=[ld(e) for e in eps],out=out,assign=assign,charges=charges,n=n,ratio=float(ratio)),open("disc_%s.pkl"%name,"wb"))
print(name,"time",round(time.time()-t0,1))
