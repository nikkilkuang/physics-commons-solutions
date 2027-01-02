"""Direct gamma-function check of every integer affine tangent used by the contact proof."""
from functools import lru_cache
import json
from flint import arb,ctx
import numpy as np

from area_affine import weights_table,PREC
from check_higher_comparisons import tangent
from flat_support import MAXQ,DEN
from minimal_faces import FOLDER


def check():
    ctx.prec=145
    t=weights_table()
    totals=[0]*4
    worst=[float('inf')]*2
    for s in range(4):
        for j in range(DEN if s<2 else DEN//2,MAXQ*DEN+1):
            q=arb(j)/DEN
            for o,(intercept,derivative) in enumerate(tangent(s,j)):
                if s<2:alpha,beta=intercept,-derivative
                else:alpha,beta=intercept-q*derivative,-derivative*q.sqrt()
                al=arb(int(t[s,j,o,0]))/PREC
                be=arb(int(t[s,j,o,1]))/PREC
                assert al<=alpha and be>=beta and derivative<0,(s,j,o,al-alpha,be-beta)
                worst[0]=min(worst[0],float((alpha-al).lower()))
                worst[1]=min(worst[1],float((be-beta).lower()))
                totals[s]+=1
    result=dict(scale=PREC,slots=totals,minimum_intercept_slack=worst[0],minimum_slope_slack=worst[1])
    (FOLDER/'tangent_check.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)


if __name__=='__main__':check()
