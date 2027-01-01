"""Conical defects (own evaluation) of the last stored state (data/start/TAG.npz) of the runs whose records carry no 'axes' entry."""
import sys,os,json,numpy as np
from mymetric import *
D='scratch/review5/solution/data/'
tt=np.linspace(0,1,41)
def ring(fn):
    r=MRing(fn); yh=r.yh; q=lambda p,x,y:np.array(jax.vmap(lambda x,y:r.q(x,y,p))(jnp.array(x),jnp.array(y))); a=q(1,-1+0*tt+1e-12,yh+tt*(-r.sl-yh)); b=q(2,1+0*tt-1e-12,yh+tt*(-1-yh)); x=r.xc+tt*(1-r.xc); c=q(2,x,-1+0*x); H=np.array(jax.vmap(lambda x:r.H(x,-1.))(jnp.array(x)))
    return r,[np.abs(a[:,3]/a[:,4]-1).max(),np.abs(b[:,3]/b[:,4]-1).max(),np.abs(c[:,2]/(H*c[:,1])-1).max()]
def sat(fn):
    s=MSat(fn); yh,uc,um=s.yh,s.uc,s.um; q=lambda p,x,y:np.array(jax.vmap(lambda x,y:s.q(x,y,p))(jnp.array(x),jnp.array(y))); a=q(1,-1+0*tt,yh+tt*(-s.sl-yh)); b=q(3,1+0*tt,yh+tt*(-1/s.xm-yh)); x2=np.linspace(s.xc,s.xm,42)[1:]; c=q(2,x2,-1+0*x2); H=np.array(jax.vmap(lambda x:s.Hr(x,-1.))(jnp.array(x2))); u=uc+tt*(um-uc); d0,d1=q(4,u,0*u),q(4,u,0*u+1)
    return s,[np.abs(a[:,3]/a[:,4]-1).max(),np.abs(b[:,3]/b[:,4]-1).max(),np.abs(c[:,2]/(H*c[:,1])-1).max(),np.abs(d0[:,3]/d0[:,1]-1).max(),np.abs(d1[:,3]/d1[:,4]-1).max()]
for n,f in (('rings',ring),('saturns',sat)):
    R=json.load(open(D+'rows_%s.json'%n))['rows']
    for t in R:
        if any('axes' not in r for r in R[t]) and os.path.exists(D+'start/'+t+'.npz'):
            try: r,v=f(D+'start/'+t+'.npz'); last=min(R[t],key=lambda q:abs(q['kap']-r.kap)+abs(q['O1']-r.O1)); print('%-6s last state (%.3f,%.4f,%.2f), in the tables: %s, defects %s'%(t,r.kap,r.O1,r.O2,abs(last['kap']/r.kap-1)+abs(last['O1']/r.O1-1)<1e-6,' '.join('%.1e'%x for x in v)),flush=True)
            except Exception as e: print(t,'not readable:',repr(e)[:150],flush=True)
