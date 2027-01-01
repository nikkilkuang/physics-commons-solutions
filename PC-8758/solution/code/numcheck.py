#!/usr/bin/env python3
"""lists numbers typed by hand in the text pieces of solution/ that do not occur in any table (solution/tables/*.txt) or, rounded, in the headline files. Not an error list: numbers from log.md and from papers are not in the tables; it shows what has to be checked by eye when data change.
 usage: numcheck.py [regular expression for file names]"""
import re,sys,glob,json,os
S='./solution/'; pat=re.compile(sys.argv[1] if len(sys.argv)>1 else '.')
T=' '.join(open(f,errors='replace').read() for f in glob.glob(S+'tables/*.txt')); num=set(re.findall(r'\d+\.\d+',T)); vals=[]
def walk(o):
    if isinstance(o,dict): [walk(v) for v in o.values()]
    elif isinstance(o,list): [walk(v) for v in o]
    elif isinstance(o,(int,float)): vals.append(float(o))
for f in glob.glob(S+'tables/headline_d*.json'): walk(json.load(open(f)))
allv=sorted({abs(float(x)) for x in num}|{abs(v) for v in vals})
import bisect
def known(s):
    if s in num: return True
    d=len(s.split('.')[1]); v=float(s); h=.5000001*10**-d; i=bisect.bisect_left(allv,v-h); return i<len(allv) and allv[i]<=v+h
used=[]
def pieces(f):
    used.append(f); t=open(S+f).read()
    for g in re.findall(r'@@F:([^@]+)@@',t): pieces(g)
pieces('template.md'); used+=[f for f in ('statement.md','README_template.md','status_template.json') if os.path.exists(S+f)]
for f in dict.fromkeys(used):
    if not pat.search(f): continue
    for n,l in enumerate(open(S+f),1):
        if l.lstrip().startswith('|') and f not in ('statement.md','README_template.md'): continue
        l=re.sub(r'@@[^@]*@@','@',l); l=re.sub(r'arXiv:\S+|\d{4}\.\d{5}|doi:\S+|https?://\S+|\d\d:\d\d','',l)
        m=[x for x in re.findall(r'(?<![\d.])\d+\.\d{3,}(?!\d)',l) if not known(x)]
        if m: print(f'{f}:{n}: '+', '.join(m)+'   | '+re.sub(r'\s+',' ',l)[:0])
