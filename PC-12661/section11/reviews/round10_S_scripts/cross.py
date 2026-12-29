import sys,time,numpy as np
from fe import solve
T=float(sys.argv[1]); n=int(sys.argv[2]); Nth=int(sys.argv[3]); Ns2=int(sys.argv[4])
t0=time.time()
R,u,v,c,zr,near,en,_=solve(T,n,Nth,arcs=(1,5,6),Ns1=4,Ns2=Ns2,Ns3=40)
print("T=%.2f n=%d Nth=%d Ns2=%d: critical points with r>R (r/R): %s | nearest 4 zeros r/R: %s | sum n b_n^2 R^(-2n-2)=%.3f | max rho/R on r=R %.3f | %.0fs"%(T,n,Nth,Ns2,[round(x,4) for x in zr],[round(float(x),4) for x in near],en,(v+np.sin(np.linspace(0,np.pi,Nth+1))).max(),time.time()-t0),flush=True)
