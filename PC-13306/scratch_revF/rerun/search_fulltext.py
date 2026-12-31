"""Full-text search of the downloaded papers that cannot skip a file: NUL bytes removed, ligatures resolved (NFKC), white space collapsed.
A word broken at a line end is searched in both readings, with the hyphen (same-sign) and without it (contact); each place is counted once.
Usage: python3 -I num/search_fulltext.py REGEX [context]   (searches src/*/paper.txt)"""
import sys,re,glob,unicodedata as U
def load(f,joiner):
    t=open(f,'rb').read().decode('utf-8','replace').replace('\x00',''); t=U.normalize('NFKC',t)
    P=re.split(r'=+PAGE (\d+)=+',t); out=[]                                  # P = [head, '1', text1, '2', text2, ...]
    for n,x in zip(P[1::2],P[2::2]): x=re.sub(r'(\w)-\s*\n\s*(\w)',r'\1'+joiner+r'\2',x); out.append((int(n),re.sub(r'\s+',' ',x)))
    return out
def hits(f,rx,c):
    found={}                                                                 # key: page and position counted without hyphens and blanks
    for joiner in '-','':
        for n,x in load(f,joiner):
            for m in rx.finditer(x): found.setdefault((n,len(re.sub(r'[- ]','',x[:m.start()]))),x[max(0,m.start()-c):m.end()+c])
    return sorted(found.items())
if __name__=='__main__':
    rx=re.compile(sys.argv[1],re.I); c=int(sys.argv[2]) if len(sys.argv)>2 else 90
    for f in sorted(glob.glob('src/*/paper.txt')):
        pages=load(f,'-'); H=hits(f,rx,c)
        print(f'== {f.split("/")[-2]}: {len(pages)} pages, {sum(len(x) for _,x in pages)} characters, {len(H)} hits')
        for (n,_),h in H: print(f'   p.{n}: ...{h}...')
