"""Encode face histories after independently replaying the exact rational point found for each."""
from fractions import Fraction
from math import lcm
from itertools import product
from pathlib import Path
import struct,sys

def encode(path,dest):
    count=0
    with dest.open('wb') as out:
        for line in path.read_text().splitlines():
            left,right=line.split(' angles ')
            history=[tuple(map(int,x.split('/'))) for x in left.split()]
            h=len(history);fine=list(map(Fraction,right.split()))
            period=4*lcm(*(x.denominator for x in fine))
            supports={int(x*period/2):(i,0,1) for i,x in enumerate(fine)}
            trace=[]
            for j,(c,m) in enumerate(history):
                eligible=[(beta,f) for beta,(k,f,w) in supports.items() if k==c and w==m]
                assert len(eligible)==1,(line,j)
                beta,f=eligible[0];trace.append(c*3**h+f)
                child={}
                for v,(k,code,w) in supports.items():
                    d=(v-beta)%period
                    if 4*d in (period,3*period):
                        child[v]=k,code+2*3**j,w|(w<<(1<<j))
                    elif period<4*d<3*period:
                        child[v]=k,code,w
                        child[(2*beta+period//2-v)%period]=k,code+3**j,w<<(1<<j)
                supports=child
            out.write(struct.pack('<'+'I'*h,*trace));count+=1
    print(count,'rational witnesses replayed')
if __name__=='__main__':encode(*(Path(x) for x in sys.argv[1:]))
