import sys
sys.argv=['x','7','0.05','0.05']
import importlib.util
src=open('e3_general.py').read().replace("    run(float(sys.argv[2]),float(sys.argv[3]))","    pass")
exec(compile(src,'e3','exec'))
d=0.05; eps=0.05
e=newtonD(d); s=s_of_e(e)
lp,rp,_,_=residues(d,s,0); lq,rq,_,_=residues(d,s,1)
Vp,bp,Ap=triangle(rp,lp,'p',eps); Vq,bq,Aq=triangle(rq,lq,'q',eps)
print("Vp",Vp); print("Vq",Vq); print("bp",bp,"Ap",Ap)
mu=hermite(bp,Ap,bq,Aq)
F0=Field(d,s); 
print("check quadratic parts: P/x^2 at small", F0(1e-3,0)/1e-6, F0(0,1e-3)/1e-6)
guess={'I':Vp[(1,2)],'S1':Vp[(0,2)],'M':Vp[(0,1)],'J':Vq[(0,1)]+[1,0],'S2':Vq[(0,2)]+[1,0],'N':Vq[(1,2)]+[1,0]}
F=Field(d,s,mu)
for k,v in guess.items():
    z=newton(F,v); print(k,v,z,np.linalg.eigvals(F.jac(*z)))
g,z=gapsf((mu,d,s,guess,eps)); print(dict(zip(AR,g)))
print("----")
W=np.array([eps**k for k in (2,1,1,1,1,1,2,1,1,1,1,1,1,1,1)])
with Pool(4) as pool:
    r=pool.map(gapsf,[(mu+1e-4*W[m]*np.eye(15)[m],d,s,guess,eps) for m in range(15)])
J=np.column_stack([(r[m][0]-g)/1e-4 for m in range(15)])
np.set_printoptions(precision=3,suppress=True,linewidth=170)
print(J); print(np.linalg.svd(J)[1])
st=np.linalg.lstsq(J,-g,rcond=None)[0]; print("step",st)
for t in (1,0.5,0.25,0.1):
    q=gapsf((mu+t*st*W,d,s,guess,eps)); print(t,q[0])
