"""Repairs after review F (reviews/review_F_final_state.md, objections 1-4). Usage: python3 drafts/apply_revF.py [--write]  (without --write only the counts are checked)."""
import sys
W='--write' in sys.argv; R=''
def edit(path,pairs):
    t=open(R+path,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(path,t.count(a),a[:70]); t=t.replace(a,b)
    if W: open(R+path,'w',encoding='utf-8').write(t)
    print(path,len(pairs),'replacements','written' if W else 'checked')
edit('solution/solution.md',[
 # objection 1: pointer to the reason for UT <= r/4
 ("c(0) = 0, so |c| ≤ UT ≤ r/4. Then for all t ∈ [0,T]","c(0) = 0, so |c| ≤ UT ≤ r/4 (the condition 2UT ≤ ε₀ℓ₀/4 in (B2) gives UT ≤ r₁/1024 = r/512). Then for all t ∈ [0,T]"),
 # objection 4: thresholds rounded down
 ("for α = 0.1 the threshold n₀ of Section 5 is 9.2, 59, 553 and the limiting factor 6.16, 42.0, 402 for θ = (1,2), (1,1.1), (1,1.01).","for α = 0.1 the threshold of Section 5, above which the linearised flow is bounded, is n = 9.24, 59.05, 552.8 (so n₀ = 10, 60, 553), and the limiting factor is 6.16, 42.0, 402, for θ = (1,2), (1,1.1), (1,1.01)."),
])
edit('README.md',[
 ("(Sections 1–4 by A, B, C; Section 8 by D and E)","(Sections 1–4 by A, B, C; Section 8 by D and E; the complete final text by F)"),
 ("`scratch_revD/`, `scratch_revE/`)","`scratch_revD/`, `scratch_revE/`, `scratch_revF/`)"),
 ("`solution_v3_reviewed_by_E.md` by E)","`solution_v3_reviewed_by_E.md` by E, `solution_v7_given_to_F.md` by F)"),
 ("| `scratch_repro/` | reruns of all these scripts from a clean copy, with the comparison scripts `rerun_long.py`, `rerun_pairing.py` |",
  "| `scratch_repro/` | reruns of all these scripts from a clean copy, with the comparison scripts `rerun_long.py`, `rerun_pairing.py`; three scripts changed later, their current reruns are in `scratch_repro/final/` |"),
 # objection 2: two stored runs without a command
 ("python3 two_patches.py $A 1 -1 1e-3 0.1 4 2                 # 5 s    the same at gap 1e-3\n",
  "python3 two_patches.py $A 1 -1 1e-3 0.1 4 2                 # 5 s    the same at gap 1e-3\npython3 two_patches.py $A 1 -1 1e-3 0.1 4 3 2 0.1           # 19 s   refinement of this run (not quoted in the text)\n"),
 ("python3 two_patches.py 0.1 1 1 1e-4 0.1 12 5                # 23 s   alpha = 0.1\n",
  "python3 two_patches.py 0.1 1 1 1e-4 0.1 12 5                # 23 s   alpha = 0.1\npython3 two_patches.py 0.1 1 1 1e-4 0.1 8 2 0.5             # 10 s   half the nodes (not quoted in the text)\n"),
])
