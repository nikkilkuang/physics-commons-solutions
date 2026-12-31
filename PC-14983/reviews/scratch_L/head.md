# R13: complete reading of version 9 (audit of hypotheses, quantifiers, dependencies)

Referee: an AI agent with a fresh context (no human expert). Text: `reviews/v9/solution_v9.md`, all 647 lines read twice, sections 0–5 line by line. "L…" = line of this file. Instructions: `v9/BRIEF_R13_complete.md`.
Parts A–C were finished and written down (22:46 UTC) before any other report was opened; for part D only the result paragraphs of R1–R12 were looked at. Own scripts: `reviews/scratch_L/`. Nothing else was changed. Time of this version: @TIME@.

## 1. Result in numbers

| severity | number |
|---|---|
| FATAL | 0 |
| GAP | 0 |
| MINOR | 8 (M1–M3 one missing half-sentence each in sections 1–3; M4–M6 wording in the text; M7, M8 README) |

| claim | verdict |
|---|---|
| Theorem (i): 𝔉 open in the stated sense, nonempty, m continuous | correct, proof complete |
| Theorem (ii): m not constant on open subsets, all values in [0,∞) | correct, proof complete (M4: say what "open subset" means) |
| Theorem (iii): moderately equivalent ⇒ equal m | correct, proof complete (M1–M3 are repaired in one line each and change no statement) |
| Does this answer the question in `task.md`? | yes, affirmatively, with k=12 |
| Lemmas 1–12, Propositions 1–6, (4.1), index formula 3.3, "no elliptic sectors" 1.5 | every one correct; every use satisfies the hypotheses (part A) |

I assumed that a gap exists and looked for it at every place where a statement is used. I did not find one. All eight issues are local; no statement of a lemma, a proposition or the Theorem has to be changed.

## 2. Issues

**M1 (MINOR, L107/L109, Lemma 2, last sentence).** "For α=0 the same analysis gives six separatrices and six hyperbolic sectors." *Reason:* the analysis before uses only |η_1|+|η_2| small. This gives at least one orbit tending to O in each arc J_out, J_in, not exactly one; with more than one there would be parabolic sectors. *Repair:* add "by 1.3 also ∂_θη_2 is small, so (b+η_2)/(a+η_1) is strictly monotone in θ on small arcs, and only one orbit stays in each arc". *Effect:* none, later only the index −2 of v_0 is used (Lemma 3), and this follows directly from the homotopy to v\*.

**M2 (MINOR, L248–254, section 2.5).** "Consider (d,e) small, |e|≤C_3d … If Δ(d,e)=0, then … α∈𝐓 … these are the points e=e_T(d)." *Reason:* C_3 comes from (2.9), i.e. from points that are already known to be in 𝐓. For the existence of the curve the implication Δ=0 ⇒ α∈𝐓 is applied to (d,e_T(d)), for which only |e_T(d)|≤C'd with some other C' is known at this moment. *Repair:* write "Consider (d,e) small" (the implication does not need |e|≤C_3d); then α_T(d)∈𝐓, and (2.9) gives |e_T(d)|≤C_3d afterwards.

**M3 (MINOR, L327, Proposition 2).** "By Proposition 1, u_{α_k} has … near p and near q points of … total multiplicity ≤4." *Reason:* Proposition 1 speaks of u_{α_T(d)} only. For u_{α_k} one needs that the multiplicity is semicontinuous. It is really needed: without it 4 saddles + 2 antisaddles near p and 2 saddles near q would be compatible with all other counts. *Repair:* add "(preparation theorem, as in the proof of Lemma 3)", as it is done at L305.

**M4 (MINOR, L38, Theorem (ii)).** "not constant on any nonempty open subset of 𝔉": 𝔉 is a set of germs, and no topology on it is defined; (i) defines openness only through representatives on B×B'. The paragraph L41 says what is meant. *Repair:* in (ii) add "(open in the sense of (i): for representatives on B×B', C^6-topology, m taken at (α_\*,O_\*))"; in the proof (L94) the perturbation v\*[c,l']−v\*[c,l] is then taken in the coordinates at O_\*.

**M5 (MINOR, L635, section 6.6).** "m=|ln(A_1/A_2)| is not a complete invariant." This is a mathematical statement without proof: the text exhibits no two inequivalent families with the same m. README says correctly "Not investigated: … completeness of the invariant". *Repair:* "it is not claimed that m is a complete invariant; …".

**M6 (MINOR, L43 "Idea"; README, "Method" 2).** "For parameters near 𝐓 the points p and q split into triangles of three saddles" / "Near 𝐓 both points split into triangles of saddles". Not true for all parameters near 𝐓: (d,β^p,β^q,e) are coordinates (Prop. 3 (1)), and for β^p=(0,b), b≠0, p splits into only two saddles (the other two zeros are complex; `t9_split.py`). The proof does not use the sentence. *Repair:* "can split".

**M7 (MINOR, README, l. 5).** "All reviews so far … (none found an error or a gap that affects the proof …)". Not true for the first round: R2 lists six and R3 one missing argument, with severity GAP, as README itself says further below. *Repair:* as in SUMMARY: "none found an error that affects the proof; the seven arguments missing in version 1 were added in version 2".

**M8 (MINOR, README, "Method" 3; also L43).** "The numbers of the two kinds of connections with gap >ε have … the quotient ln λ(γ)/|ln λ(γ')|." It is not said which number is divided by which, and the natural reading (γ first) gives the inverse: by (4.6), (4.7) it is (number for γ')/(number for γ). Harmless for m. *Repair:* add these words.

