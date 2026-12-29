# Corrects my own report /workspace/reviews/round6_N.md (exact replacements, each must occur once)
import sys
p='/workspace/reviews/round6_N.md'; s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit('occurs %d times: %r'%(n,old[:70]))
    s=s.replace(old,new)

rep("""Started 2026-12-29 09:32 UTC, text finished about 09:50 UTC (from `date -u`). Object: `carryover.md` (09:30), `short_version.md` (09:30), `README.md` (09:31), copied to `/tmp/refN_round6` at the start. Line numbers `l.` refer to `carryover.md`.

**Result: FATAL 0, GAP 0, MINOR 4, COSMETIC 6.** I tried to refute the short proofs (b1)-(b14) and the attributions in (a) and could not. What I found are omissions that can be closed by one sentence each.""",
"""Started 2026-12-29 09:32:09 UTC. First complete text of this report 09:46; after that I compared its quotations and references once more with the files and sources, corrected three of them, and added Section 8; end about @@TIME@@ UTC (`date -u`).

**Object:** the versions `carryover.md` (09:30:31, md5 33db07f8...), `short_version.md` (09:30:31, md5 dc9921da...), `README.md` (09:31:44, md5 6aedde9b...), copied to `/tmp/refN_round6` at the start. Sections 0-7 are about these versions, and line numbers `l.` refer to this `carryover.md`. All three files were changed (not by me) at 09:48-09:49, while I was checking this report. Section 8 is a short check of these changes.

**Result: FATAL 0, GAP 0, MINOR 4, COSMETIC 6.** I tried to refute the short proofs (b1)-(b14) and the attributions in (a) and could not. What I found are omissions that can be closed by one sentence each. In the version of 09:49 N1-N9 are repaired correctly; two new COSMETIC remarks are in Section 8.""")

rep("""*Fix:* add this sentence to (b3).""",
"""*Fix:* add this sentence to (b3). (I count this as MINOR and not as GAP, because the missing case is the same argument once more and (B0.1) is true as stated.)""")

rep("""* (b3): correct; coefficients a = -k_1 t^2, b = 2k_1, c = k_2 plus the trace part, consistent with h_tt, h_{t phi}, h_{phi phi} in B0. Missing 1-form: N1.""",
"""* (b3): correct. With the trace part T delta and k = k_1 + i k_2 one gets the form used in B0 with a = T - k_1 t^2, b = 2k_1, c = k_2, i.e. h_tt = a + b t^2, h_{t phi} = c t^3, h_{phi phi} = a t^2. Missing 1-form: N1.""")

rep(""""It is known that the inverse mapping is again K-quasiconformal" is on p. 6.""",
"""The inverse: "it is known that the inverse mapping to phi is again K-quasiconformal" (p. 6, proof of Lemma 2.1); also in the Wikipedia article.""")

rep("""
END OF REPORT
""","""
## 8. The later version (`carryover.md` of 09:49:11, md5 02c5a1b3...)

I read only the lines that differ from the version of 09:30 (l. 21, B.R; one paragraph and one table row in `README.md`; the last paragraph of `short_version.md`; the script `check_br_facts.py`).

* N1-N9 are repaired, and the new sentences are correct. In particular: the 1-form in (b3) (Re k t dt + Im k t^2 dphi, verified independently, also its invariance in Cartesian form); the metric in the item on arXiv:1903.11301 (A^{-1} is conformal to qbar; I compared (1.6) for A with the classical Beltrami coefficient of qbar for 40 random metrics); "F and F^{-1} map null sets to null sets, and the usual formula for the change of variables holds" (for F by the area formula on open sets and absolute continuity of the integral; for F^{-1} one has to apply the theorem to F^{-1}, which is quasiconformal, too); the uniformization theorem in Step 1; the five facts in (c). N10 was not taken up; that is not necessary.
* `check_br_facts.py`, run from a copy: 6.2 s, all 14 checks PASS, output identical to the saved one. The new check tests what its name says. My checks: `/tmp/refN_round6/scripts/later_version_checks.py`, 7 x PASS.

Two remarks, both COSMETIC:

* **L1**, B.R, second paragraph (l. 366), list of the results of A.R that "do not occur in (a)". "apart from the divergence theorem" can be read as if (a) contained the divergence theorem; meant is that the list is complete except for it. It is not quite complete: "uniqueness for (5.2) by the maximum principle" (A.R, used in B6, Step 4, l. 301) is missing, and the maximum principle in {r>R} is also used in B2 (l. 139 and l. 145). *Fix:* "Besides the divergence theorem, the following results ... do not occur in (a): ... (B1a, B2, Proposition B.6) ... and the uniqueness for (5.2) by the maximum principle (B6)".
* **L2**, l. 21, last sentences. "The others" can be read as "the other results of A.R", and the elementary facts of (c), which have neither a source nor a proof, are not mentioned (`README.md` and `short_version.md` do mention them). *Fix:* "Those that are not in A.R are listed in B.R, with a source, of which I read only the statement, or with a short proof; a few elementary facts are only named."

Verdicts for the later version: (a) NOT REFUTED, (b1)-(b14) NOT REFUTED, (c) NOT REFUTED, (d) NOT REFUTED. Changes made after 09:49:11 are not covered.

END OF REPORT
""")
s=s.replace('@@TIME@@',sys.argv[1])
open(p,'w',encoding='utf-8').write(s)
print('written',len(s))
