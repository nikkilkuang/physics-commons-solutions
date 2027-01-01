"""Kernel properties used in Theorem 3 (tensorial model), for every L from 6 to 256 and L=384,512 (all larger L: kernel_tensor_large_L.py):
 on-site block = -1, zero row sums (total stress conserved), singular values g0,g1 of the symmetric 2x2 block G(b1), b1=(1,0) (needed: 0<g0<=|G(b1)n|<=g1), largest operator norm of an off-site block,
 smallest and largest eigenvalue of the whole matrix G (needed: ||G|| bounded; G negative semidefinite).
usage: kernel_tensor_all_L.py out.txt"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens
out=open(sys.argv[1],'w'); P=lambda *a:(print(*a),print(*a,file=out)); lo=[];hi=[];op=[];er=[];e1=[];e2=[]
P('L  g0      g1      max off-site norm   |on-site block+1|  max |row sum|  spectrum of G')
for L in list(range(6,257))+[384,512]:
    a,b,c=tens.kernel(L,'cs1','comp5'); G=np.stack([np.stack([a,b],-1),np.stack([b,c],-1)],-1); sv=np.linalg.svd(G[1,0])[1]; n=np.linalg.svd(G.reshape(-1,2,2))[1][:,0]; n0=n.copy(); n0[0]=0
    e0=np.abs(G[0,0]+np.eye(2)).max(); rs=np.abs(G.sum((0,1))).max(); lo.append(sv[1]); hi.append(sv[0]); op.append(n0.max()); er.append(max(e0,rs)); F=np.fft.fft2(G,axes=(0,1)); im=np.abs(F.imag).max(); ev=np.linalg.eigvalsh(F.real); e1.append(ev.min()); e2.append(ev.max()); assert im<1e-9; P('%d %.4f %.4f %.4f %.1e %.1e  [%.4f,%.1e]'%(L,sv[1],sv[0],n0.max(),e0,rs,ev.min(),ev.max()))
P('all: g0 in [%.4f,%.4f], g1 in [%.4f,%.4f], max off-site norm %.4f, max error of on-site block and row sums %.1e, spectrum of G in [%.4f,%.1e]'%(min(lo),max(lo),min(hi),max(hi),max(op),max(er),min(e1),max(e2)))
