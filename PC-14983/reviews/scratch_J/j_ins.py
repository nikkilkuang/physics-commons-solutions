import re
t=open('reviews/v7/diff_v6_v7.txt',encoding='utf-8').read().split('\n')
n=0
for i,l in enumerate(t,1):
    for m in re.finditer(r'(\[-(?P<d>.*?)-\])?(\{\+(?P<a>.*?)\+\})?',l):
        if m.group(0)=='' : continue
        n+=1; print(f"[{n}] line {i}: -- {m.group('d')!s:.140}\n        ++ {m.group('a')!s:.300}")
print(n)
