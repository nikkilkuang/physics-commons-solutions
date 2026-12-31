# compares every num/out_*.txt with my rerun in scratch_revF/rerun (timing lines and thread counts ignored)
import glob,os,re
N='num/'; R='scratch_revF/rerun/'
def clean(f):
    out=[]
    for l in open(f,'rb').read().replace(b'\x00',b'').decode('utf8','replace').split('\n'):
        if re.match(r'^(real|user|sys)\b',l) or 'wall' in l or not l.strip(): continue
        l=re.sub(r'threads=\d+','',l); l=re.sub(r'\(?\b\d+(\.\d+)? s\)?','',l); out.append(l.rstrip())
    return out
ok=0; files=sorted(glob.glob(N+'out_*.txt'))
for f in files:
    b=os.path.basename(f)[:-4]; s=b[4:]; c=[R+x for x in (f'o_{b}.txt',f'o_{s}.txt') if os.path.exists(R+x)]
    if not c: print(b,'NO RERUN'); continue
    A,B=clean(f),clean(c[0]); same=A==B; ok+=same; print(f'{b:34s} {os.path.basename(c[0]):40s} lines {len(A):4d} identical {same}')
    if not same: print('    first difference:',next(((x,y) for x,y in zip(A,B) if x!=y),(len(A),len(B))))
print(ok,'of',len(files),'identical')
