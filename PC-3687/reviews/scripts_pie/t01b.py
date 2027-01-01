import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
import mpmath as mp, random
ctx.prec=400; mp.mp.dps=30
def toc(x):
    a=x.real.mid().str(40,radius=False); b=x.imag.mid().str(40,radius=False)
    return mp.mpc(mp.mpf(a),mp.mpf(b))
random.seed(3); devs=[]
for _ in range(12):
    s=complex(random.uniform(-12,0.9),random.uniform(-8,8)); sm=mp.mpc(s)
    q=mp.quad(lambda z: z**(-sm)*(1-z)**(-mp.mpf(7)/2)*mp.exp(-z/(1-z)) if z<1 else mp.mpf(0),[0,0.001,0.01,0.1,0.3,0.5,0.7,0.8,0.9,0.95,0.99,1])
    v=toc(f_fun(s)); d=abs(v-q)/abs(q); devs.append(d)
    print(s, mp.nstr(q,12), mp.nstr(v,12), mp.nstr(d,3))
print("max dev:", mp.nstr(max(devs),3), "any nan:", any(mp.isnan(d) for d in devs))
