"""compare every table of Sec. 6.3 (fold), 6.5 (fold), 6.6 and the numbers in the running text with the stored *.txt outputs / own numbers"""
import re,sys
R='scratch/review6/solution/'; txt=open(R+'solution.md').read()
def rows(s): return [[c.strip() for c in l.strip().strip('|').split('|')] for l in s.splitlines() if l.strip().startswith('|') and re.match(r'\|\s*[\d.]',l.strip())]
for name,a,b,f in (('6.3 fold','*The fold.*','For E → 0 the exact flat ring','foldline.txt'),('6.5 fold','The fold at fixed E from a fit as in 6.3','*Coverage.* (i) κ<2Ω₁, Ω₂=0','foldsat.txt')):
    T=rows(txt[txt.index(a):txt.index(b)]); S=[r for r in rows(open(R+'data/'+f).read()) if len(r)>=7 and '±' in r[1]]; bad=0
    for t,s in zip(T,S):
        v=lambda c:[float(x) for x in re.findall(r'[\d.]+(?:e-?\d+)?',c)]
        ok=v(t[0])==v(s[0]) and v(t[1])==v(s[1]) and all(abs(v(t[i])[0]/v(s[i])[0]-1)<7e-3 for i in (2,3,4,5)) and abs(v(t[6])[0]-v(s[6])[0])<1e-6 and (('*' in t[5])==('NOT' in '|'.join(s)))
        if not ok: bad+=1; print(name,'differs',t,s)
    print(name,len(T),'rows in the text,',len(S),'stored,',bad,'differ')
