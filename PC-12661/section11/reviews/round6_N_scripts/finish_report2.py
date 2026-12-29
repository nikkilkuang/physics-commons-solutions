import sys
p='/workspace/reviews/round6_N.md'; s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit('occurs %d times: %r'%(n,old[:70]))
    s=s.replace(old,new)
rep("In the version of 09:49 N1-N9 are repaired correctly; two new COSMETIC remarks are in Section 8.",
    "In the version of 09:49 N1-N9 are repaired (N4 and N9 up to two small remarks, L1 and L2 in Section 8, both COSMETIC).")
rep("* N1-N9 are repaired, and the new sentences are correct. In particular:",
    "* N1-N9 are repaired (N4 and N9 up to L1 and L2 below), and the new sentences are correct. In particular:")
open(p,'w',encoding='utf-8').write(s)
