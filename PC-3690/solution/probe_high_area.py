"""Replay a surviving least-plane box on independent phase meshes and scale intervals."""
import argparse
import json
from fractions import Fraction as F
from time import perf_counter

import numpy as np

from flat_support import DATA
from least_plane_fibre import EPS,scales,solve_mask,table,test_rows


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('record',nargs='?',default='high_area_pilot')
    p.add_argument('--meshes',type=int,nargs='+',default=[16,32,64]);p.add_argument('--bins',type=int,default=6)
    a=p.parse_args();r=json.loads((DATA/(a.record+'.json')).read_text());v,c=test_rows()
    l,h=np.array(r['witness']);A,B=map(lambda x:float(F(x)),[r['low'],r['high']])
    for N in a.meshes:
        grid=table(v,N)
        for a0,a1 in zip(np.linspace(A,B,a.bins+1)[:-1],np.linspace(A,B,a.bins+1)[1:]):
            lo=a0-EPS;hi=a1+EPS;t=perf_counter();ret,P,q,st,lens,d=scales(l,h,lo,hi,v);cost=0
            if not ret:ret,cost=solve_mask(l,h,lo,hi,v,N,grid,P,q,st,lens,d,True,1000000)
            print(N,a0,a1,ret,cost,perf_counter()-t,flush=True)
