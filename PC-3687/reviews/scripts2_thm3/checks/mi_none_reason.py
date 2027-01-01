"""Referee: for k<=6 distinguish 'no critical point found' from 'Newton failed' in the author's mi_branch.crit (both are printed as None there)."""
import os,sys; os.environ["OMP_NUM_THREADS"]="1"
sys.path.insert(0,"reviews/scripts2_thm3/pack/code")
import mpmath as mp, mi_branch as m
for k in range(1,7):
    for sg in (-1,1):
        try: c=m.crit(k,sg); r="critical point %s"%mp.nstr(c[1],10) if c is not None else "no sign change of T' at the start or in the whole range"
        except ValueError as e: r="ValueError: %s"%e
        print(k,sg,r,flush=True)
