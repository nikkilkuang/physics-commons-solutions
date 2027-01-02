"""Measure the dyadic denominators in a saved frame subdivision."""
from pathlib import Path
import gzip
import numpy as np
from numba import njit
from frame_certificate import FOLDER,root


@njit(cache=True)
def visit(V,code):
    pair=[(i,j) for i in range(15) for j in range(i)]
    counts=np.zeros(54,np.int64);stack=np.zeros((52,2,25),np.int64)
    status=np.zeros((52,3),np.int64);depth=0
    for k in range(len(code)):
        z=int(code[k])
        if z:
            i,j=pair[z-1]
            M=(V[i]+V[j])//2
            assert np.all(M*2==V[i]+V[j])
            flag=0
            for v in M:flag|=abs(v)
            den=52
            while flag%2==0:
                flag//=2;den-=1
            counts[den]+=1
            stack[depth,0]=V[i];stack[depth,1]=V[j]
            status[depth,0]=i;status[depth,1]=j;status[depth,2]=0
            V[i]=M;depth+=1
            continue
        while depth:
            d=depth-1;i,j,second=status[d]
            if second:
                V[j]=stack[d,1];depth-=1
            else:
                V[j]=V[i];V[i]=stack[d,0];status[d,2]=1;break
    assert depth==0
    return counts


if __name__=='__main__':
    import sys
    for k in map(int,sys.argv[1:]):
        code=np.frombuffer(gzip.decompress((FOLDER/f'{k:03d}.bin.gz').read_bytes()),np.uint8)
        z=visit(np.rint(root(k)*2**52).astype(np.int64),code)
        print(k,[(i,int(n)) for i,n in enumerate(z) if n])
