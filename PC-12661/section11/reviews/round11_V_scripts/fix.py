p='/tmp/refV_round11/part2.md'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rep("""**COSMETIC (9): named in carryover.md or a mere consequence, but no line in map.md.**""",
"""(For fairness: B8, "The boundary term", says in general that Proposition 11.4 uses "the frame, Stokes' theorem and the regularity of rho_bar up to sigma". This includes M1 and M2 in substance, without naming (11.7) or (11.8). B8 also mentions Caccioppoli's inequality for (11.13), but not the identity in M3.)

**COSMETIC (10): named in carryover.md or a mere consequence, but no line in map.md.**""")
rep("""

Entries of my list that are named in map.md,""","""
| C11 | 1311-1312, "u = 0 near infinity"; 1481, U' tends to 0 at infinity (not in my list either; found in Part 2) | A2, the step "(A2.1) holds" | U -> 0 uniformly up to the axis needs rho_bar = rho h with h -> 1; it is in B0 (rho_bar - rho = O(rho/r^2)) and B2 (h - 1 = O(r^-2)). An ingredient of A2, not its statement |

Entries of my list that are named in map.md,""")
rep("GAP 0, MINOR 3 (M1-M3), COSMETIC 10 (C1-C10).","GAP 0, MINOR 3 (M1-M3), COSMETIC 11 (C1-C11).")
rep("""* Part 1 was made in about two minutes of reading time per part of the text; my own misses in (b) show that a single blind list is not complete either. So a place that both lists overlook is possible.""",
"""* Part 1 was made in one pass between 12:02:25 and 12:04:27 UTC. My own misses in (b), and C11, show that this blind list is not complete either. So a place that both lists overlook is possible.""")
rep("(for the bound of z_bar only a text search: it is used in l. 915-917 and nowhere else before l. 1249)","(for the bound of z_bar only a text search for 8R and abs(z_bar): apart from Lemma 2.2 it occurs in l. 915-917 only)")
open(p,'w').write(t)
