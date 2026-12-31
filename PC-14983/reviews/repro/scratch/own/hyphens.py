# which source hyphens end up inside formulas (and are therefore printed as minus signs)?  Uses the author's splitter, read-only analysis in a scratch copy.
import sys,re,importlib.util
sys.argv=['x']; sp=importlib.util.spec_from_file_location('bt','reviews/repro/scratch/typ/build_typst.py'); bt=importlib.util.module_from_spec(sp); sp.loader.exec_module(bt)
n=0
for p in bt.parts:
    for ln,l in enumerate(open('reviews/repro/scratch/typ/'+p,encoding='utf-8'),1):
        l=l.rstrip('\n').replace('**H**',bt.BH)
        if not l.strip() or l.startswith('|') and set(l)<=set('|-: '): continue
        for cell in ([c.strip().replace('\\|','|') for c in re.split(r'(?<!\\)\|',l.strip()[1:-1])] if l.startswith('|') else [l]):
            for seg in re.split(r'(`[^`]*`|https?://[^\s);,]*[^\s);,.])',cell):
                if not seg or seg[0]=='`' or seg.startswith('http'): continue
                try: R=bt.runs(seg)
                except AssertionError: print('assert in',p,ln); continue
                for m,t in R:
                    if m and '-' in t: n+=t.count('-'); print(p,ln,repr(t[:70]))
print('hyphens inside formulas:',n)
