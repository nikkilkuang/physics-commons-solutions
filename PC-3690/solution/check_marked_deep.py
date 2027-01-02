"""Evaluate the entire narrow cluster in the first deep Wilson frontier with Arb."""
from itertools import combinations
import json

from flint import arb, arb_mat, ctx
import numpy as np

from ambient import chol, symm
from check_marked_forest import BOX, DATA
from validated_value import evaluate_ball, input_ball


def run():
    ctx.prec=180
    src=DATA/'continuation/parts/a3/a3a919722d62bcc0ae2aadf792f01d29cb86bcf7e661afe8f42902f7ac32d2f5/part_0000200.bin'
    source=np.fromfile(src,dtype=BOX)
    boxes=source[source['depth']>=80]
    lo,hi=boxes['lo'].min(0),boxes['hi'].max(0)
    q=(lo+hi)/2;upper=np.eye(5);upper[np.triu_indices(5,1)]=q[5:]
    K=np.rint((upper.T@np.diag(q[:5])@upper)*2**22).astype(np.int64)
    h=input_ball(K.tolist())
    n=arb_mat(np.eye(5,dtype=int).tolist());p=arb_mat(5,5)
    intervals=[arb(float(l)).union(arb(float(r))) for l,r in zip(lo,hi)]
    for i in range(5):p[i,i]=intervals[i]
    for j,(a,b) in enumerate(combinations(range(5),2)):n[a,b]=intervals[j+5]
    gram=n.transpose()*p*n
    radius=arb(1)/1024
    # Interval Cholesky on both differences proves the same ball for every box.
    chol(symm(gram-h*(-radius).exp()))
    chol(symm(h*radius.exp()-gram))
    records=[]
    for m in (h,symm(h.inv())):
        vals,counts=evaluate_ball(m,13,5.5,radius)
        assert vals[1]>arb('68.831070127') and vals[2]>arb('26.231529092')
        records.append(dict(third=str(vals[1]),wilson=str(vals[2]),counts=counts))
    result=dict(source=str(src.relative_to(DATA)),minimum_depth=80,boxes=len(boxes),
                gram=K.tolist(),log_radius='1/1024',records=records)
    (DATA/'deep_interval.json').write_text(json.dumps(result,indent=2)+'\n')
    print(len(boxes),records,flush=True)


if __name__=='__main__':
    run()
