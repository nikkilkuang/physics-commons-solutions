import sys,re
fn,w=sys.argv[1],sys.argv[2:]
T=open(fn,encoding='utf-8').read().split('\n')
for x in w:
    print('==',x)
    for i,l in enumerate(T,1):
        for m in re.finditer(re.escape(x),l): print('  l.%d: ...%s...'%(i,l[max(0,m.start()-150):m.end()+170]))
