"""Search mixed-order models first, independently of the full degrees-of-two ranges."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
from subprocess import run
from run_catalogue import PACKAGE,CHUNK,TOTAL,HERE,ROOT,STORE,partition
import re
import sys

OUT=HERE/'mixed-order'
def order_blocks():
    s=(PACKAGE/'trans32.grp').read_text().split('TRANSSIZES[32]:=')[1].split(';')[0]
    pairs=[tuple(map(int,x)) for x in re.findall(r'\[(\d+),(\d+)\]',s)]
    own=Counter()
    start=1
    for size,count in pairs:
        stop=start+count-1
        if size&(size-1):
            for j in range((start-1)//CHUNK,(stop-1)//CHUNK+1):
                u=j*CHUNK+1
                own[u]+=min(stop,u+CHUNK-1)-max(u,start)+1
        start=stop+1
    assert start==TOTAL+1 and sum(own.values())==63789
    return own

def search(first,number):
    end=min(first+CHUNK-1,TOTAL)
    file=partition(first,end)
    partial=[]
    with file.open('rb') as f:
        for row in f:
            order=int(row.split(b' ',3)[2])
            if order&(order-1):partial.append(row)
    assert len(partial)==number
    out=OUT/f'mates-{first:07d}.txt';log=out.with_suffix('.log')
    if not log.exists():
        dest=out.with_suffix('.partial')
        p=run([ROOT/'search/forty_gluings/fast_mates','/dev/stdin',dest],input=b''.join(partial),capture_output=True,check=True)
        assert not p.stderr
        dest.replace(out);log.write_bytes(p.stdout)
    w=log.read_text().split();assert w[:3]==['groups',str(number),'multiplicities']
    return first,Counter({int(k):int(v) for k,v in (p.split('=') for p in w[3:])})

def main(jobs):
    STORE.mkdir(exist_ok=True);OUT.mkdir(exist_ok=True);group=order_blocks()
    total=Counter()
    with ThreadPoolExecutor(jobs) as pool:
        futures=[pool.submit(search,a,b) for a,b in sorted(group.items())]
        for j,f in enumerate(as_completed(futures),1):
            first,c=f.result();total.update(c)
            print('completed',j,'of',len(group),'start',first,'total',sum(total.values()),'classes',sorted(total.items()),flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
