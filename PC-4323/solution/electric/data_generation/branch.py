"""branch of G-invariant solutions from the round sphere at beta_k=k(k+2)/2.  usage: branch.py group k sign N P ds nsteps stop tag [i0] [start.npz]"""
import sys; from gsol import *
nm=sys.argv[1]; k0=int(sys.argv[2]); sg=float(sys.argv[3]); N=int(sys.argv[4]); P=int(sys.argv[5]); ds=float(sys.argv[6]); ns=int(sys.argv[7]); stop=float(sys.argv[8]); tag=sys.argv[9]; t0=time.time()
G=grp(nm); B=GS(G,N,P); pot=pot_beta; s0=k0*(k0+2)/2; wx=.25; n=B.n
if len(sys.argv)>10:
    d=np.load(sys.argv[10]); A=GS(G,int(d['N']),200,verbose=False); z=B.embed(A,d['z']); tz=B.embed(A,d['tz']); s=float(d['s']); tx=float(d['tx']); z,s,nb,k,rn=newton(B,z,pot,s,row=np.append(np.zeros(n),1.),val=s,verbose=True); print('restart s %.5f'%s,fmt(B.info(z,pot(s))),flush=True)
else:
    v=np.zeros(n); o,M=[(o,M) for L,o,M in B.sc if L==k0][0]; v[o]=1; f=B.S[0]@v[:B.ns]; v/=np.abs(f).max(); f=f/np.abs(f).max(); 
    if abs(f.min())>abs(f.max()): v=-v; f=-f
    print('f0: max %.3f min %.3f  <f^3>/<f^2> %.4f'%(f.max(),f.min(),(f**3).mean()/(f**2).mean()))
    t1=.05*sg; row=np.append(v/np.linalg.norm(v),0.); z=B.z0+t1*v; z,s,nb,k,rn=newton(B,z,pot,s0,row=row,val=row[:n]@z,verbose=True); print('start s %.6f res %.1e'%(s,nb),fmt(B.info(z,pot(s))),flush=True); dz=z-B.z0; nn=np.sqrt(dz@dz+wx**2*(s-s0)**2); tz,tx=dz/nn,wx**2*(s-s0)/nn
for k in range(ns):
    zg,sg_=z+ds*tz,s+ds*tx/wx**2; zn,sn,nb,it,rn=newton(B,zg,pot,sg_,row=np.append(tz,tx),val=tz@z+tx*s+ds,it=12)
    if nb>1e-5 or not np.isfinite(nb):
        ds*=.5; print('halved',ds,'res %.1e'%nb,flush=True)
        if ds<.003: break
        continue
    dz,dx=zn-z,sn-s; nn=np.sqrt(dz@dz+wx**2*dx*dx); z,s,tz,tx=zn,sn,dz/nn,wx**2*dx/nn; print('%3d s %.5f it %d res %.0e '%(k,s,it,nb),fmt(B.info(z,pot(s))),'t=%.0f'%(time.time()-t0),flush=True); np.savez('br_%s.npz'%tag,z=z,s=s,tz=tz,tx=tx,N=N,group=nm)
    if it<=5: ds=min(ds*1.4,.6)
    if (s0-stop)*(s-stop)<0: print('passed',stop); print(B.spec(z)); break
