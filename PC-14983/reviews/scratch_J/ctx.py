# context printer: python3 ctx.py file regex [width]
import re,sys
txt=open(sys.argv[1],encoding='utf-8').read().split('\n')
rx=re.compile(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 30
n=0
for i,l in enumerate(txt,1):
    for m in rx.finditer(l):
        n+=1
        print(f"{i}: ...{l[max(0,m.start()-w):m.start()]}[[{m.group()}]]{l[m.end():m.end()+w]}...")
print('total',n)
