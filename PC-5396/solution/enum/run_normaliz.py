"""Extreme rays of the tight cone with Normaliz.  usage: python3 run_normaliz.py cone.txt rays_normaliz.txt"""
import time,sys,json
from PyNormaliz import *
L=open(sys.argv[1]).read().split('\n'); d,m=map(int,L[0].split())
rows=[list(map(int,L[1+i].split())) for i in range(m)]
t=time.time(); NmzSetNumberOfNormalizThreads(8)
C=NmzCone(inequalities=rows); NmzCompute(C,['ExtremeRays'])
R=NmzResult(C,'ExtremeRays'); print('normaliz extreme rays',len(R),'time',round(time.time()-t,1),flush=True)
with open(sys.argv[2],'w') as f:
    for r in R: f.write(' '.join(map(str,r))+'\n')
