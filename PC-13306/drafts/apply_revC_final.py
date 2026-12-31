"""Objections 1-6 of reviews/review_C_final_text.md that were not covered by the queued scripts."""
import json
def edit(p,pairs):
    s=open(p).read()
    for old,new in pairs:
        assert s.count(old)==1,(p,s.count(old),old[:90]); s=s.replace(old,new)
    open(p,'w').write(s)
edit('solution/solution.md',[
 # objection 3
 ("the statement on the instantaneous growth of the nonlinear problem is a numerical observation.",
  "the statement on the instantaneous growth of the nonlinear problem is a numerical observation. The linearisation is about a flat strip, whereas in the family above the gap varies between (3−√2)/n² and (3+√2)/n². So the statements on the linearised flow show what this regime can give at the linear level; they do not describe the nonlinear evolution of that family."),
])
edit('README.md',[
 # objection 1 (must fix)
 ("The same-sign contact is the cause: for θ₁θ₂ < 0 neither failure occurs, by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof.",
  "The same-sign contact is the cause: for θ₁θ₂ < 0 neither (a) nor (b) occurs, by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof. (Continuity of the solution map in the H² topology is not claimed for that case.)"),
 # objection 2
 ("# 48 s   opposite signs: no growth\n","# 48 s   opposite signs: bounded up to tau = 8\npython3 two_patches.py $A 1 -1 1e-4 0.1 12 5                # 23 s   opposite signs: later growth of the base flow (see solution.md, Section 6)\n"),
 # objection 5
 ("**Claim type: full solution** of the first alternative of the target (local ill-posedness).","**Claim type: full solution.** The question of `task.md` (does the same-sign exterior contact cause local ill-posedness?) is answered with yes, by a proof."),
 ("The first alternative of the target: the authors of 2509.01687 write","The question of `task.md`, posed in 2509.01687: the authors write"),
 # objection 6
 ("(the reviewers' own scripts: `scratch_revA/`, `scratch_revB/`)","(the reviewers' own scripts: `scratch_revA/`, `scratch_revB/`, `scratch_revC/`)"),
 ("| `drafts/` | the version that was reviewed first (`solution_v0_reviewed.md`) and","| `drafts/` | the versions that were reviewed (`solution_v0_reviewed.md` by A and B, `solution_v1_reviewed_by_C.md` by C) and"),
])
print('objections 1, 2, 3, 5, 6 done')
