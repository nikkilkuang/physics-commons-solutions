# insert queue lines (stdin) in front of the job with the given tag (must not have started); atomic replace. usage: insert_before.py TAG
import os,sys
J='./data/jobs.txt'; LOG='./data/jobs.log'; st={l.split(' START ')[1].split(' ')[0] for l in open(LOG) if ' START ' in l}; tag=sys.argv[1]; assert tag not in st,'already started'
L=open(J).read().split('\n'); i=[k for k,l in enumerate(L) if l.strip() and not l.startswith('#') and l.split('|')[1].strip()==tag][0]; new=[l for l in sys.stdin.read().split('\n') if l.strip()]
L[i:i]=new; open(J+'.tmp','w').write('\n'.join(L)); os.replace(J+'.tmp',J); print('inserted',len(new),'before',tag,'at line',i)
