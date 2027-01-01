"""Exact flat black Saturns (hep-th/0701035) without equilibrium between ring and hole: balanced family k1>k2>k3 (three dimensionless parameters; saturn_flat.ef).
In flat space the counterpart of S*_K at fixed (M,J) is S_static(M) (small horizons: the gas takes J at the cost E=J << M).
1. random members: S_ring+S_hole < S_static(M)?  2. critical points of S_ring+S_hole at fixed (M,J): equal T and Omega or not, fold or not, maximum or not.
usage: check_flat_saturns.py [members] [starts]"""
import sys,numpy as np
import jax,jax.numpy as jnp; jax.config.update('jax_enable_x64',True)
from saturn_flat import ef as ef_np
pi=np.pi; NM=int(sys.argv[1]) if len(sys.argv)>1 else 2000000; NS=int(sys.argv[2]) if len(sys.argv)>2 else 20000
def ef(k1,k2,k3):
    """saturn_flat.ef with jax"""
    c=((k1-k2)/jnp.sqrt(k1*(1-k2)*(1-k3)*(k1-k3))-1)/k2; n=1+k2*c; b=k3*(1-k1)+k1*k2*(1-k2)*(1-k3)*c*c; r=k3-k3*(k1-k2)*c+k1*k2*(1-k3)*c*c
    Oh=n*jnp.sqrt(k2*k3/(2*k1))*(k3*(1-k1)-k1*(1-k2)*(1-k3)*c)/b; Or=n*jnp.sqrt(k1*k3/(2*k2))*(k3-k2*(1-k3)*c)/r
    Th=jnp.sqrt((1-k2)*(1-k3)/(2*(1-k1)))*n*n/(2*pi)*k3*(1-k1)/b; Tr=jnp.sqrt(k1*(1-k3)*(k1-k3)/(2*k2*(k2-k3)))*n*n/(2*pi)*k3/r
    Sh=pi/2*(1-k1)/Th; Sr=pi/2*(k2-k3)/Tr; Jh=-pi*jnp.sqrt(k1*k2/(2*k3))*c*b/(k3*n*n); Jr=pi*jnp.sqrt(k2/(2*k1*k3))*(k3-k2*(k1-k3)*c+k1*k2*(1-k2)*c*c)*r/(k3*n**3)
    M=3*pi/4*(k3*(1-k1+k2)-2*k2*k3*(k1-k2)*c+k2*(k1-k2*k3*(1+k1-k2))*c*c)/(k3*n*n); return Oh,Or,Th,Tr,Sh,Sr,Jh,Jr,M
def par(p): u=jax.nn.sigmoid(p); k1=u[0]; k2=k1*u[1]; return k1,k2,k2*u[2]
def aj(p): Oh,Or,Th,Tr,Sh,Sr,Jh,Jr,M=ef(*par(p)); return (Sh+Sr)/(pi*pi/2*(8*M/(3*pi))**1.5),jnp.sqrt(27*pi/32)*(Jh+Jr)/M**1.5       # S/S_static(M), reduced spin j
rng=np.random.default_rng(5)
if __name__=='__main__':
    q=ef_np(.7,.4,.2); q2=ef(.7,.4,.2); print('same formulas as saturn_flat.py: %.0e'%max(abs(float(v)/q[k]-1) for k,v in zip(('Oh','Or','Th','Tr','Sh','Sr','Jh','Jr','M'),q2)))
    f=jax.jit(jax.vmap(lambda p:jnp.stack(ef(*par(p))))); g=jax.jit(jax.vmap(lambda p:jnp.stack(aj(p)))); best=[]; n=0; bins=(0,.01,.05,.1,.2,.4,.6,1.); top=np.zeros(len(bins)-1)
    for i in range(int(np.ceil(NM/250000))):
        p=jnp.array(rng.normal(0,1,(250000,3))*rng.choice([1.,3.,6.],(250000,1))); Q=np.array(f(p)); A=np.array(g(p))[:,0]; Oh,Or,Th,Tr,Sh,Sr,Jh,Jr,M=Q.T
        ok=np.isfinite(Q).all(1)&(M>0)&(Sh>0)&(Sr>0)&(Th>0)&(Tr>0)&(np.abs(2/3*M/(Tr*Sr+Or*Jr+Th*Sh+Oh*Jh)-1)<1e-6); n+=ok.sum(); s=(Sr/(Sr+Sh))[ok]; A=A[ok]; best.append(A.max())
        for b in range(len(top)): k=(s>=bins[b])&(s<bins[b+1]); top[b]=max(top[b],A[k].max() if k.any() else 0)
    print('%d random balanced Saturns (T_ring/T_hole and Omega_ring/Omega_hole free): largest (S_ring+S_hole)/S_static(M) = 1 - %.1e'%(n,1-max(best)))
    print('largest ratio by the share of the ring in S:',', '.join('%.2f-%.2f: %.3f'%(bins[b],bins[b+1],top[b]) for b in range(len(top))))
    # critical points at fixed M and j: grad A = mu grad j
    G=lambda z,j0: jnp.concatenate([jax.grad(lambda p:aj(p)[0])(z[:3])-z[3]*jax.grad(lambda p:aj(p)[1])(z[:3]),jnp.array([aj(z[:3])[1]-j0])]); JG=jax.jit(jax.vmap(jax.jacfwd(G),(0,0))); G=jax.jit(jax.vmap(G,(0,0)))
    H=jax.jit(jax.hessian(lambda p,m:aj(p)[0]-m*aj(p)[1])); gj=jax.jit(jax.grad(lambda p:aj(p)[1])); comp=jax.jit(jax.jacfwd(lambda p:(lambda q:jnp.stack([jnp.log(q[4]/q[8]**1.5),jnp.log(q[5]/q[8]**1.5),q[6]/q[8]**1.5,q[7]/q[8]**1.5]))(ef(*par(p)))))
    rng=np.random.default_rng(5); cnt=dict(eq=0,fold=0,other=0); types={}; seen=[]       # own generator: the starts do not depend on the number of members
    for j0 in (.93,.95,.97,1.0,1.05,1.1,1.2,1.4,1.7,2.0,3.0):
        z=jnp.array(np.concatenate([rng.normal(0,2,(NS,3)),rng.normal(0,.5,(NS,1))],1)); j=jnp.full(NS,j0)
        for it in range(60):
            r=G(z,j); d=jnp.linalg.solve(JG(z,j)+1e-13*jnp.eye(4),-r[...,None])[...,0]; big=jnp.abs(d).max(1,keepdims=True); d=jnp.where(jnp.isfinite(d),d,0.); z=z+d*jnp.minimum(1.,.5/jnp.where(jnp.isfinite(big)&(big>0),big,1.))
        r=np.abs(np.array(G(z,j))).max(1); Z=np.array(z); new=[]
        for k in np.where((r<1e-11)&(np.abs(Z[:,:3]).max(1)<14))[0]:
            if all(np.abs(Z[k,:3]-o[:3]).max()>1e-4 for o in new): new.append(Z[k])
        for v in new:
            Oh,Or,Th,Tr,Sh,Sr,Jh,Jr,M=[float(t) for t in ef(*par(jnp.array(v[:3])))]; a=float(aj(jnp.array(v[:3]))[0]); C=np.array(comp(jnp.array(v[:3]))); sv=np.linalg.svd(C,compute_uv=False)
            n3=np.array(gj(jnp.array(v[:3]))); n3/=np.linalg.norm(n3); B=np.linalg.svd(n3[None])[2][1:]; e=np.linalg.eigvalsh(B@np.array(H(jnp.array(v[:3]),v[3]))@B.T); kind='maximum' if e.max()<0 else 'minimum' if e.min()>0 else 'saddle'
            c='eq' if abs(Tr/Th-1)<1e-5 and abs(Or/Oh-1)<1e-5 else 'fold' if sv[-1]/sv[0]<1e-5 else 'other'; cnt[c]+=1; types[(c,kind)]=types.get((c,kind),0)+1; seen.append((j0,a,Tr/Th,Or/Oh,Sr/(Sr+Sh),c,kind))
    print('critical points of S_ring+S_hole at fixed (M,J), 11 values of j from 0.93 to 3: %d with equal T and Omega, %d with unequal T or Omega at a fold of the family (map to (S_I,J_I) degenerate), %d others'%(cnt['eq'],cnt['fold'],cnt['other']))
    print('type:',', '.join('%s %s: %d'%(*k,v) for k,v in sorted(types.items()))); print('largest S/S_static at a critical point: %.4f'%max(s[1] for s in seen))
    for s in [s for s in seen if s[5]!='eq'][:6]: print('  e.g. j=%.2f S/S_static=%.4f T_r/T_h=%.3f Omega_r/Omega_h=%.3f S_r/S=%.3f %s %s'%s)
