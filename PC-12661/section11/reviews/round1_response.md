# Review round 1: what was done about each point

The three reports are `round1_A.md` (B0, B1a, B1b, B2), `round1_B.md` (B3, B4) and `round1_C.md` (B5-B9, B.R, map).
"Checked" means that I compared the point with `proof.md` and re-derived it before changing anything.

## Reviewer A

Verdicts on A1 (both halves) and A2: not refuted; no FATAL, no GAP. The reviewer's tests share no code with `section11/checks` (copies in `reviews/round1_A_scripts/`).

| Finding | Checked | What was done |
|---|---|---|
| 1 MINOR: (4.5) in (S3) is a use of (2.9) that B2 does not list | correct (l. 809) | added to "Used in" of B2, with the remark that E' is finite without (2.9) |
| 2 MINOR: wrong reason for the weak form in Remark (1) of B1a | correct: inputs are C^2, so the structure is C^1 up to sigma | sentence corrected |
| 3 MINOR: B.R incomplete for B0-B2, one label wrong | correct | four items added (W^{1,2} under quasiconformal maps, traces and odd extension, fixed point sets, topology of plane domains); label of the degree argument corrected |
| 4 MINOR: (2.9) needs r > R too | correct (I had found the same) | sentence added at the end of B2: Y is bounded for r >= R |
| 5 COSMETIC: test function min(rho_bar, 0) has unbounded support a priori | correct | clause added after (B0.3) |
| 6 COSMETIC: outcome table | correct | both cells changed |
| 7 COSMETIC: "locally Lipschitz" in the second proof of Lemma 11.3 | correct (exceptional orbits of order >= 3) | "absolutely continuous on all but finitely many lines", with the reason |
| 8 COSMETIC: notation | correct | O* renamed O_{>0} (O* is the mirror copy in [A 12.1]); omega renamed; quarter plane at the poles added in Lemma B.3(b); the letter t keeps the meanings it has in A1 and in Lemma 6.1, now said explicitly |

## Reviewer C

| Finding | Checked | What was done |
|---|---|---|
| 1 GAP: the cut-off of (11.13) must be Lipschitz | correct | B4 now lists 11.6 under "Used in" and proves it: rho_bar = b Y, Y in C^infinity on the compact manifold (Lemma B.7), b Lipschitz. Both tables of the map changed. |
| 2 MINOR: 11.4 uses the regularity of U | correct | added to "Used in" of B4 with the argument, and to the map |
| 3 MINOR: B6 Step 2 tests with a function of unbounded support | correct | the weak equation is continuous in the test function; functions with bounded support are dense (one-line proof added) |
| 4 COSMETIC: five omissions in the map | correct | five rows added to Table 1, marked (*), and Table 2 corrected. The flux of the explicit map Psi_0 is checked by `check_f5_flux.py`. |
| 5 COSMETIC: table B8 incomplete, two meanings of gamma | correct | table rewritten with every constant of 11.6, a paragraph on 11.5 added; the exponent is now gamma' |
| 6 COSMETIC: isothermal charts at sigma not listed | correct | Fermi coordinates based on sigma are enough; said in B7 |
| 7 COSMETIC: Rellich and trace theorem need a Lipschitz boundary | correct | changed in B6 and B.R (corner angles are pi/2) |
| 8 COSMETIC: wording | correct | changed |

## Reviewer B (B3, B4: repairs A3 and A4)

Report: `round1_B.md`; scripts and outputs: `round1_B_scripts/`. No FATAL finding, 1 GAP, 3 MINOR, 4 COSMETIC. Every point was checked against `proof.md` and is correct.

| Finding | What was done |
|---|---|
| 1 GAP: the example in Proposition B.6 has only the geometric properties of 10.3; it is flat outside a ball, so it cannot satisfy the constraints and theta_+ <= 0 | Proposition B.6 was replaced by a stronger one: (a) for every data set as in 10.3 for which the function rho_bar of f = 0 has an interior critical point, (b) with an explicit data set that satisfies all hypotheses of Theorem 3 (K = E = B = 0, wormhole with a second end). The idea of the proof is the reviewer's; it was re-derived and written out in full (the winding number of the limit is not needed). New check: `check_wormhole.py` (own code), which agrees with the reviewer's program; two of the reviewer's runs were repeated with the same result |
| 2 MINOR: A3 is true if the compactified orbit surface is a disc | already in the prepared changes; the reviewer's index formula was added as (B3.1) with a proof |
| 3 MINOR: Y > 0 at a pole does not follow from Lemma B.3(a) | the proof of Lemma B.7 now uses Lemma 11.1(iii) (Hopf lemma, with f = T on sigma) and says why B.3(a) is not enough |
| 4 MINOR: X near the points where the axis meets the interface, from outside | polar coordinates, both sides (Lemma B.7, last paragraph; "The other uses") |
| 5 COSMETIC: relation Q = beta~^2 at t = 0 in (B0.2) | added |
| 6 COSMETIC: "Used in" lists | added: 11.5 Step 1 and 12.4 for A3 (with the argument in B3, item 3), 11.3 second item and (11.13) for A4; also in map.md |
| 7 COSMETIC: B.R | isothermal coordinates up to a smooth boundary and the Hopf lemma added |
| 8 COSMETIC: notation in B.6 | the new proof uses letters that are not used elsewhere |

## Changes that no reviewer has seen yet

(B2.2) and its consequences; (B3.1); Proposition B.6 in the new form; Proposition B.6' (solutions with large R have no critical point on r = R); Lemma B.7 at the poles and at the interface. They are the subject of round 2.
