"""Recheck direct negative Hessian exits with integer directions and fresh charge packets."""
from argparse import ArgumentParser
import json
import numpy as np
from flint import ctx

from ambient import bounds
from check_hermitian_mirrors import check_box, rectangle
from critical_three_cover import read
from hermitian_local_cover import OUT
from hermitian_local_space import model


def run(families):
    ctx.prec=164
    for i in families:
        out=[]
        for mode in ("models","bernstein"):
            for src in sorted((OUT/mode).glob(f"chart_{i:02d}_*/*.json.gz")):
                doc=read(src)
                if "saddle" not in doc["tally"]:
                    continue
                c=model(i,doc["j"])
                rows={k:(t,v) for k,t,*v in doc["records"]}
                for key,(kind,v) in rows.items():
                    if kind!="saddle":
                        continue
                    direction=np.rint(32*np.array(v[0])).astype(np.int64)
                    assert any(direction)
                    l,h=rectangle(rows,key,c)
                    lower,_=c.lower_metrics(l,h)
                    vc,rc=13.,5.75
                    packet=c.packet((l+h)/2,False,rc,vc,lower_pair=lower)
                    todo=[("",l,h)]
                    bounds_out=[]
                    while todo:
                        code,a,b=todo.pop()
                        z=check_box(c,a,b,direction,packet,vc,rc)
                        if z is not None and z<0:
                            bounds_out.append((code, *bounds(z)))
                            continue
                        assert len(code)<17,(i,key,code,z)
                        todo.extend((code+str(j),x,y) for j,(x,y) in enumerate(c.split(a,b)))
                    row=dict(mode=mode,chart=doc["j"],patch=doc["head"],key=key,
                             direction=direction.tolist(),pieces=len(bounds_out),upper=max(v[2] for v in bounds_out),
                             cells=bounds_out)
                    out.append(row)
                    print(i,mode,key,row["pieces"],row["upper"], flush=True)
        (OUT/f"curvature_check_{i}.json").write_text(json.dumps(out,separators=(",",":"))+"\n")


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("families",type=int,nargs="+")
    run(parser.parse_args().families)
