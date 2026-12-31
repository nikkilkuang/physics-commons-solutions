"""README additions queued while review C was running."""
p='scratch_revC/queued/r.md'; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
rep("## Limitations\n\n","## Limitations\n\n- (a) uses Theorem 1.6 of the preprint 2509.01687 (existence, uniqueness, blow-up alternative for separated data) as stated there; its proof was not re-checked. (b) does not depend on it.\n")
rep("python3 two_patches.py $A 1 2 1e-4 0.1 8 5  ","python3 two_patches.py $A 1 1 1e-5 0.1 6 10 1 0.1           # 88 s   time step halved at the smallest gap\npython3 two_patches.py $A 1 2 1e-4 0.1 8 5  ")
rep("the scripts that applied the repairs |","the scripts that applied the repairs (`apply_*.py`) |")
rep("- Not consulted, because they are not on the list of allowed sources: OpenAlex and the Physics Commons site. The accepted Physics Commons results #11220 and #661 are therefore known here only from the brief, which says that neither implies the target.",
"- Not consulted, because they are not on the list of sources allowed in this run: OpenAlex and the Physics Commons site. The instructions for the run mention two accepted Physics Commons results, #11220 and #661, and say that neither implies the target. They were not read, so this could not be checked.")
open(p,'w').write(s); print('README additions applied')
