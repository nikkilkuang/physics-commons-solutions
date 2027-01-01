# insert validation jobs (naive reference code) right before the d6m1 first look; atomic replace of the queue file
import os
J='./data/jobs.txt'; L=open(J).read().split('\n'); i=[k for k,l in enumerate(L) if '| d6m1_L8_a0 |' in l][0]; new=[]; sd=9001
for s in range(4): new.append(f'1 | nv_d6m1_L8_{s} | bin2/naive_p 6 1 8 0 211 400 33 {sd} 4'); sd+=1
for s in range(3): new.append(f'1 | nv_d6m0_L8_{s} | bin2/naive_p 6 0 8 0 211 400 33 {sd} 4'); sd+=1
for m,p in ((1,2),(1,6),(1,7),(2,6),(2,7),(0,6)): new.append(f'1 | nv_d5m{m}p{p}_L8 | bin2/naive_p 5 {m} 8 0 200 3000 32 {sd} {p}'); sd+=1
L[i:i]=new; open(J+'.tmp','w').write('\n'.join(L)); os.replace(J+'.tmp',J); print(len(new),'jobs inserted')
