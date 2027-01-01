"""Rigorous bounds at the two ends a0-delta, a0+delta: weighted L2 norm of the residual G and the value of J.  usage: residual.py N procs"""
import fields as FF, sys, time, json
from fields import *
S=None; N=0
def init(t,n): 
    global S,N; S=FF.sol(FF.load('ubar.json'),t=arb(t)); N=n
def line(arg):
    tri,i=arg; x,wx=arb.legendre_p_root(N,i,weight=True); xi,wx=(1+x)/2,wx/2; pre=S.pre(tri,xi); g=[arb(0)]*3; J=arb(0)
    for j in range(N):
        s,ws=arb.legendre_p_root(N,j,weight=True); s,ws=(1+s)/2,ws/2; R=S.derived(S(tri,xi,s,pre=pre)); w=wx*ws*S.a*xi; om=(1-R['Y'])*(1+R['Y']); g=[u+w*om*v*v for u,v in zip(g,R['G'])]; J+=w*(3*(R['gp'][0]**2+R['gp'][1]**2)/2-3*R['t2']/2)+wx*ws*S.a*R['ee_rho']*xi/R['rho']
    return [pack(v) for v in g+[J]]
def main(N,procs):
    t0=time.time(); c=fetch('cover_res.json'); rho=arb(c['rho']); Z=((rho+1/rho)/2+1)/2; q=rho**(-2*N)*4/(1-1/rho); assert rho==arb(3)/2; out={}
    for t in (-1,1):
        with Pool(procs,initializer=init,initargs=(t,N)) as pool: v=pool.map(line,[(tri,i) for tri in (1,2) for i in range(N)],chunksize=2)
        s=[sum((unpack(r[k]) for r in v),arb(0)) for k in range(4)]; a=FF.sol(FF.load('ubar.json'),t=arb(t)).a
        eG=arb(0); eJ=arb(0)
        for M in c['data']: eG+=2*q*arb(M['G'])**2*(1+Z*Z)*a*Z; eJ+=2*q*(arb(M['J'])*a*Z+arb(M['er'])*a*fmpq(103,100))      # two triangles
        nm=(s[0]+s[1]+s[2]/4+eG*fmpq(9,4)); J=-arb.pi()/2-s[3]+arb(0,1)*eJ.upper(); eps=arb(nm.upper()).sqrt().upper(); out['%+d'%t]=dict(eps=fup(eps),comp=[float(x.mid())**.5 for x in s[:3]],Jlo=fdn(J),Jup=fup(J)); print('t=%+d'%t,'|G|_Y <=',eps.str(8),'components',[x.sqrt().str(6) for x in s[:3]],'J',J.str(12),'quadrature errors',eG.str(3),eJ.str(3),'[%.0fs]'%(time.time()-t0)); sys.stdout.flush()
    store('residual.json','residual.py',**out)
if __name__=='__main__': main(int(sys.argv[1]),int(sys.argv[2]))
