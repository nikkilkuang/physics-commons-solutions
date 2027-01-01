"""difference between two data files. usage: compare.py new.npz delivered.npz"""
import sys,numpy as np
a,b=[np.load(f) for f in sys.argv[1:3]]; assert int(a['n'])==int(b['n']) and int(a['ns'])==int(b['ns']) and sorted(a.files)==sorted(b.files)
for g in ('Y','z','s'): k=[x for x in a.files if x[0]==g and x[1:].isdigit()]; print('%s: largest coefficient %.3e, largest difference %.1e, L2 difference %.1e'%(g,max(abs(b[x]).max() for x in k),max(abs(a[x]-b[x]).max() for x in k),np.sqrt(sum(((a[x]-b[x])**2).sum() for x in k))))
