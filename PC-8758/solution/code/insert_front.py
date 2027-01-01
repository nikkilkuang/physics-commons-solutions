# insert queue lines (read from stdin) in front of the first not yet started job; atomic replace
import os,sys
J='./data/jobs.txt'; LOG='./data/jobs.log'; st={l.split(' START ')[1].split(' ')[0] for l in open(LOG) if ' START ' in l}
L=open(J).read().split('\n'); i=next((k for k,l in enumerate(L) if l.strip() and not l.startswith('#') and l.split('|')[1].strip() not in st),len(L)); new=[l for l in sys.stdin.read().split('\n') if l.strip()]
L[i:i]=new; open(J+'.tmp','w').write('\n'.join(L)); os.replace(J+'.tmp',J); print('inserted',len(new),'at',i)
