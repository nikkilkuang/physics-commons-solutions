import re, difflib, sys
def load(p):
    s=open(p,'rb').read().replace(b'\x00',b'').decode('utf8')
    s=re.sub(r'\\([_*])',r'\1',s)
    return s
def words(s): return s.split()
a,b=sys.argv[1],sys.argv[2]
A,B=load(a),load(b)
# split into sections by '## '
def secs(s):
    out={}; cur='head'; buf=[]
    for l in s.split('\n'):
        if l.startswith('## '):
            out[cur]='\n'.join(buf); cur=l.strip(); buf=[]
        else: buf.append(l)
    out[cur]='\n'.join(buf)
    return out
SA,SB=secs(A),secs(B)
print('sections A:',[k[:60] for k in SA]); print('sections B:',[k[:60] for k in SB])
for k in SB:
    if k not in SA:
        print('=== NEW/RENAMED section in B:',k); continue
    wa,wb=words(SA[k]),words(SB[k])
    sm=difflib.SequenceMatcher(None,wa,wb,autojunk=False)
    ops=[o for o in sm.get_opcodes() if o[0]!='equal']
    print('===',k[:70],'| words',len(wa),len(wb),'| changes',len(ops))
    for tag,i1,i2,j1,j2 in ops[:40]:
        print('  ',tag,'| OLD:',' '.join(wa[max(0,i1-4):i2+2])[:600],'| NEW:',' '.join(wb[max(0,j1-4):j2+2])[:900])
