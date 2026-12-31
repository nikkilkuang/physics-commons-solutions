#!/usr/bin/env python3
"""Readable word-level diff. Usage: worddiff.py old.md new.md > diff.txt   ([-removed-] {+added+}, with context)"""
import re,subprocess,sys
s=subprocess.run(['git','--no-pager','diff','--no-index','--word-diff=plain','--unified=0',sys.argv[1],sys.argv[2]],capture_output=True,text=True).stdout
print(f'Changes from {sys.argv[1]} to {sys.argv[2]}: [-removed-] {{+added+}}; everything else is identical.\n')
for h in re.split(r'^@@.*?@@.*$',s,flags=re.M)[1:]:
    h=h.strip('\n'); ms=[m for m in re.finditer(r'\[-.*?-\]|\{\+.*?\+\}',h,flags=re.S)]
    if not ms: continue
    # merge neighbouring changes, keep 160 characters of context
    a=max(0,ms[0].start()-160); b=min(len(h),ms[-1].end()+160); t=h[a:b]; print(('…' if a else '')+t.replace('\n',' ')+('…' if b<len(h) else '')+'\n')
