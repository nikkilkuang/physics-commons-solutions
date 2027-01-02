"""Profile the reviewed transformed physical energy on actual retained reflection boxes."""
import json
import os
from pathlib import Path

from flint import arb,ctx

from ambient import bounds
from pivot_chart import OUT
from pivot_fronts import checked_run
from pivot_replay_build import TARGET


def make():
    ctx.prec=160;old=OUT/'10_0_13_all_floors300';new=OUT/'10_0_13_all_heat300'
    new.mkdir(exist_ok=True);tube=new/'tube_300';tube.mkdir(exist_ok=True)
    for f in old.iterdir():
        if f.is_file() and not (new/f.name).exists():os.link(f,new/f.name)
    if not (tube/'input.txt').exists():os.link(old/'tube_300/input.txt',tube/'input.txt')
    directory=OUT.parent/'marked_tree/convex_heat/table7'
    rows=(old/'tube_300/packets.txt').read_text().splitlines()
    n,_,_=rows[0].split()
    base=list(map(float,(directory/'base.txt').read_text().split()))
    floor=[bounds(arb(x)-m*(arb(3)/10)**4/24)[0] for x,m in zip(base,(399,149))]
    rows[0]=' '.join([n,*[format(x,'.17g') for x in floor]])
    (tube/'packets.txt').write_text('\n'.join(rows)+'\n')
    return tube,directory/'table.txt'


if __name__=='__main__':
    tube,tab=make();st=OUT/'10_0_13_all_cert/floor_pilot'
    for k in range(8):
        sample=st/f'{k}_floors300.json'
        if not sample.exists():continue
        rec=json.loads(sample.read_text());cmd=rec['command']
        z=checked_run(tube/'input.txt',tube/'packets.txt',tab,Path(cmd[4]),int(cmd[5]),int(cmd[6]),
                      int(cmd[7]),int(cmd[8]),st/f'{k}_heat',0,TARGET/'batch_vertices')
        print(k,rec['nodes'],rec['open'],z['nodes'],z['open'],z['seconds'],flush=True)
