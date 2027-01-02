"""Stream higher-degree exploratory batches, retaining every multiple-action family."""
from pathlib import Path
from collections import Counter
from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,sys,time
HERE=Path(__file__).resolve().parent
COUNTS={33:162,34:115,35:407,36:121279,37:11,38:76,39:306,40:315842,41:10,
        42:9491,43:10,44:2113,45:10923,46:56,47:6}
def main(workers,ns):
    root=HERE/'wide';root.mkdir(exist_ok=True)
    def run(batch):
        n,first,last,data=batch;f=root/f'case-{n}-{first:06d}.txt';log=f.with_suffix('.log')
        if not log.exists():
            p=subprocess.run([HERE/'fixed_word','/dev/stdin',f],input=data,stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT,check=True)
            log.write_bytes(p.stdout)
        line=log.read_text().split();assert line[:3]==['groups',str(last-first+1),'multiplicities']
        return n,first,{int(k):int(v) for k,v in (a.split('=') for a in line[3:])}
    futures=[]
    with ThreadPoolExecutor(workers) as pool:
        for n in ns:
            with (HERE/f'degree-{n}.txt').open('rb') as f:
                first=1;buf=[]
                for i in range(1,COUNTS[n]+1):
                    pos=f.tell()
                    while True:
                        row=f.readline()
                        if row.endswith(b'\n'):break
                        f.seek(pos);time.sleep(1)
                    assert int(row.split(b' ',2)[1])==i
                    buf.append(row)
                    if len(buf)==300 or i==COUNTS[n]:
                        futures.append(pool.submit(run,(n,first,i,b''.join(buf))));buf=[];first=i+1
        total=Counter()
        for i,f in enumerate(as_completed(futures),1):
            n,k,c=f.result();total.update(c)
            if max(c)>=3:print('multiple family',n,k,c,flush=True)
            if i%50==0 or i==len(futures):print('finished',i,'/',len(futures),dict(total),flush=True)
if __name__=='__main__':main(int(sys.argv[1]),list(map(int,sys.argv[2:])))
