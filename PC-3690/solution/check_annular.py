"""Directed replay and exact endpoint census of candidate exclusion intervals."""
import argparse
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
import json
from collections import defaultdict
from flat_support import DATA
from geodesic_outward import run
from annular_cover import TARGET


def replay(job):
    folder,first=job
    dest=folder/'outward'/first.name
    if dest.exists():return first.name,'existing'
    old=json.loads(first.read_text())
    p=folder/'proposals'/first.name
    z=json.loads(p.read_text())
    if old['lower']<=TARGET[z['objective']]:return first.name,'first incomplete'
    rec=run(p,1024,256,23,old['slices']+1,first)
    dest.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    return first.name,rec['lower'],rec['nodes']


def census(folder):
    groups=defaultdict(list)
    for p in sorted((folder/'outward').glob('*.json')):
        z=json.loads((folder/'proposals'/p.name).read_text())
        c=json.loads(p.read_text())
        if c['lower']<=TARGET[z['objective']]:continue
        if z.get('spectral_cell') is not None:continue
        assert c['source']==p.name and c['annulus']==z['annulus']
        groups[z['chart'],z['objective'],z['reverse']].append((*map(lambda x:F(str(x)),z['annulus']),c['lower'],p.name,c['nodes']))
    out={}
    for k,g in groups.items():
        intervals=[]
        for l,h,*rest in sorted(g):
            if intervals and l<=intervals[-1][1]:intervals[-1][1]=max(h,intervals[-1][1])
            else:intervals.append([l,h])
        out['/'.join(map(str,k))]=dict(intervals=[[str(a),str(b)] for a,b in intervals],count=len(g),
                            least=min(t[2] for t in g),nodes=sum(t[4] for t in g),files=[t[3] for t in g])
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dir',type=Path,default=DATA/'annular')
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--census',action='store_true')
    p.add_argument('--out',type=Path);a=p.parse_args()
    (a.dir/'outward').mkdir(parents=True,exist_ok=True)
    if not a.census:
        with ProcessPoolExecutor(a.jobs) as pool:
            for f in as_completed([pool.submit(replay,(a.dir,j)) for j in sorted((a.dir/'checked').glob('*.json'))]):
                print(f.result(),flush=True)
    rec=census(a.dir)
    if a.out:a.out.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    print({k:(v['intervals'],v['least']) for k,v in rec.items()})
