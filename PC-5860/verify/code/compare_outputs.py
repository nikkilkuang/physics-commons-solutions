"""Compare the outputs of run_all.sh / run_charged.sh with the stored ones.   usage: compare_outputs.py OUTDIR [REFDIR, default ../data]
same       equal up to run times
rounding   same text, and all numbers agree to a relative 1e-3 or are both smaller than 1e-9 (other library versions or hardware)
DIFFERENT  anything else; the first differing lines are shown
Most scripts print True/False and end with exit status 0 in both cases, so every line with 'False' that is not marked as a control is listed, too.
Exit status 0 only if nothing is different, without a stored counterpart, or False.   Only reads text files; standard library only."""
import pathlib, re, sys
here=pathlib.Path(__file__).resolve().parent; A=pathlib.Path(sys.argv[1]); B=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else here.parent/'data'
tm=re.compile(r'\b\d+(\.\d+)?\s*(s|sec|seconds|min|ms)\b'); nb=re.compile(r'(?<![A-Za-z_])[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?')
ok=re.compile(r'control|must be False|orientation \+1')                        # places where False is the expected answer
def close(x,y):
    x,y=float(x),float(y); return abs(x-y)<=1e-3*max(abs(x),abs(y)) or max(abs(x),abs(y))<1e-9
def compare(ta,tb):
    a=[tm.sub('T',l.rstrip()) for l in ta.splitlines()]; b=[tm.sub('T',l.rstrip()) for l in tb.splitlines()]
    if a==b: return 'same',[]
    bad=[(x,y) for x,y in zip(a,b) if x!=y and not (nb.sub('#',x)==nb.sub('#',y) and all(close(s,t) for s,t in zip(nb.findall(x),nb.findall(y))))]
    if len(a)!=len(b): bad.append(('%d lines'%len(a),'%d lines'%len(b)))
    return ('DIFFERENT' if bad else 'rounding'),bad
new=sorted(p for p in A.glob('*.txt') if not p.name.startswith('_')); res={'same':[],'rounding':[],'DIFFERENT':[],'no stored output':[]}; false=[]
for p in new:
    text=p.read_text(encoding='utf-8',errors='replace'); false+=[(p.name,l) for l in text.splitlines() if 'False' in l and not ok.search(l)]
    if not (B/p.name).exists(): res['no stored output'].append(p.name); continue
    kind,bad=compare(text,(B/p.name).read_text(encoding='utf-8',errors='replace')); res[kind].append(p.name)
    if kind=='DIFFERENT':
        print('DIFFERENT: '+p.name)
        for x,y in bad[:3]: print('   new    '+x[:300]); print('   stored '+y[:300])
print('%d outputs: %s'%(len(new),', '.join('%d %s'%(len(v),k) for k,v in res.items())))
if res['rounding']: print('rounding: '+' '.join(res['rounding']))
if res['no stored output']: print('no stored output: '+' '.join(res['no stored output']))
print('lines with an unexpected False: %d'%len(false))
for n,l in false: print('   %s: %s'%(n,l[:300]))
sys.exit(0 if new and not (res['DIFFERENT'] or res['no stored output'] or false) else 1)
