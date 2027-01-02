"""Run the subgroup-partition enumeration and compare every catalogue entry."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from subprocess import run
import sys

HERE=Path(__file__).resolve().parent
ARCHIVE=HERE/'partitions'
SOURCE=HERE.parent/'small_degree'/'degree-40.txt'
TOTAL=315842

def compare(first,n,rows):
    ids=list(range(first,first+n))
    assert sorted(rows)==ids
    expected={i:1 for i in ids}
    with (HERE/'batches'/f'{first:06d}.txt').open() as f:
        for line in f:
            i,order,m,k,d=map(int,line.split())
            assert i in expected and expected[i]==1 and d==40 and m>=2
            expected[i]=m
            for _ in range(m*k):
                assert len(next(f).split())==40
    assert expected==rows,[(i,expected[i],rows[i]) for i in ids if expected[i]!=rows[i]]

def batch(first,inp,read_saved):
    out=ARCHIVE/f'{first:06d}.txt'
    if not read_saved or not out.exists():
        p=run([HERE/'partition_audit','/dev/stdin'],input=b''.join(inp),capture_output=True,check=True)
        assert not p.stderr,p.stderr
        data=p.stdout
    else:data=out.read_bytes()
    rows={int(i):int(m) for i,m in (s.split() for s in data.splitlines())}
    compare(first,len(inp),rows)
    if not read_saved or not out.exists():out.write_bytes(data)
    return Counter(rows.values())

def main(workers,read_saved=True):
    ARCHIVE.mkdir(exist_ok=True);futures=[]
    with ThreadPoolExecutor(workers) as pool, SOURCE.open('rb') as f:
        chunk=[];totals=Counter()
        for i,row in enumerate(f,1):
            assert int(row.split(b' ',2)[1])==i
            chunk.append(row)
            if len(chunk)==300 or i==TOTAL:
                futures.append(pool.submit(batch,i-len(chunk)+1,chunk,read_saved))
                chunk=[]
        assert i==TOTAL and not chunk and len(futures)==1053
        for n,j in enumerate(as_completed(futures),1):
            totals.update(j.result())
            if n%25==0 or n==len(futures):print(n,'batches checked',sum(totals.values()),sorted(totals.items()),flush=True)

if __name__=='__main__':main(int(sys.argv[1]),'--rerun' not in sys.argv)
