"""own conical defects and kappa(x) on the horizon of the rings of table C against the stored values"""
import glob,json,os,numpy as np
exec(open('axes_own.py').read().split("for n,f in (('rings'")[0])
K='scratch/keep/'
for p in ('K110c_k0.5707*','A110c_k0.9185*','A101r_k0.8574*','K103k_k0.2308*','X12s_k0.2040*','A110c_k0.5108*','X10t_k0.4771*','K107f_k0.1553*','K110g_k0.2025*','K120j_k0.2421*'):
    f=glob.glob(K+p+'.npz')[0]; r,v=ring(f); tag=os.path.basename(f).split('_')[0]; L=[json.loads(l) for l in open(D+tag+'.jsonl')]; q=[l for l in L if abs(l['kap']/r.kap-1)<1e-9 and abs(l['O1']/r.O1-1)<1e-9][-1]; ks=[]
    for P,(a,b) in ((1,(-1,r.xc)),(2,(r.xc,1))):
        x=np.linspace(a,b,41); u=np.array(jax.vmap(lambda x:r.q(x,r.yh,P))(jnp.array(x))); a2=r.a**2; V=x*(1-a2)-r.yh*(1+a2); dH=np.array(jax.vmap(jax.grad(lambda y,x:r.H(x,y)),(None,0))(r.yh,jnp.array(x))); ks.append(np.abs(np.abs(V*dH*np.sqrt(u[:,0]*(r.yh**2-1)/u[:,2])/(4*r.a))/r.kap-1).max())
    print('%-6s (%.4f,%.4f,%.2f): defects own %s, stored %s; kappa deviation own %.1e, stored %.1e'%(tag,r.kap,r.O1,r.O2,' '.join('%.1e'%x for x in v),' '.join('%.1e'%x for x in q['axes']),max(ks),q['kerr']),flush=True)
