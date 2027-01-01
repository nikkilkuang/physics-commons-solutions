# move all not-started queue lines whose tag starts with PREFIX in front of the not-started job TAG; writes a backup first, atomic replace. usage: move_before.py PREFIX TAG
import os,sys,time,shutil
J='./data/jobs.txt'; LOG='./data/jobs.log'; st={l.split(' START ')[1].split(' ')[0] for l in open(LOG) if ' START ' in l}; pre,tag=sys.argv[1:3]; assert tag not in st,'target already started'
b=f"./data/jobs_backup_{time.strftime('%H%M%S',time.gmtime())}.txt"; shutil.copy(J,b); L=open(J).read().split('\n'); T=lambda l:l.split('|')[1].strip() if l.strip() and not l.startswith('#') else ''
mv=[l for l in L if T(l).startswith(pre) and T(l) not in st]; rest=[l for l in L if l not in mv]; i=[k for k,l in enumerate(rest) if T(l)==tag][0]; new=rest[:i]+mv+rest[i:]; assert sorted(new)==sorted(L)
open(J+'.tmp','w').write('\n'.join(new)); os.replace(J+'.tmp',J); print('moved',len(mv),'jobs before',tag,'; backup',b)
