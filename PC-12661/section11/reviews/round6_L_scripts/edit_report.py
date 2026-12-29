p='/workspace/reviews/round6_L.md'
s=open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(s.count(old),old[:80]); s=s.replace(old,new)
rep("""(md5 c9ccda75…, 98afc4d3…, 22be8345…, 397d21d8…) in /tmp/refL_round6.
""","""(md5 c9ccda75…, 98afc4d3…, 22be8345…, 397d21d8…) in /tmp/refL_round6. The report is about this version (08:13 UTC).
Three of the files were changed while I was working; the new version is treated in the section "The files changed during this review".
""")
rep("""## Part 4. Form
""","""### Additional test: the mass formula (2.8) with (11.4) in genus 1, f=0 and f not 0

Second handle surface: a1=0.9+0.8i, a2=0.95-0.75i, both radii 0.3, c=e^{0.7i}, no Sigma. q=|dZ|^2 and b=rho for r>=1.8; near the glued circles b=0.9 and q=0.09|dZ|^2/|Z-a_j|^2 (so both are smooth on the glued surface). So m=0. N=1, f=t p(r)[1-s(r)(1-cos 2n theta)/2] in the ring 1.9<r<3.8, f=t inside, f=0 outside, n=40. Both critical points (order 1) are in the interior; for t=0 they are 0.66185-0.85717i and 1.18481+0.89815i. All terms were computed by quadrature (`mass.py`, `mass2.py`), rho_bar with the coupled harmonics:

| t | max abs(df) | int e^U R dV of g_bar | 2 int abs(grad U)^2 dx | 2P | sum (must be 16 pi m = 0) |
|---|---|---|---|---|---|
| 0 | 0 | -224.9349 | 69.3985 | 155.5363 | -3.2e-6 |
| 0.05 | 0.76 | -233.2097 | 72.6425 | 160.5690 | 1.7e-3 |
| 0.15 | 2.29 | -273.9526 | 94.4818 | 179.4743 | 3.5e-3 (9.5e-3 with twice the step in r) |

So Lemma 11.2 with the term 2P of (11.4), and with it A2, is confirmed on a surface of genus 1, where neither the project nor the package has a direct test of the mass formula. (The interface is not tested here: f vanishes to second order at r=R.)

## Part 4. Form
""")
rep("""**FATAL: 0. GAP: 0. MINOR: 1. COSMETIC: 5.**
""","""**FATAL: 0. GAP: 0. MINOR: 1. COSMETIC: 5.** (For the version of 08:13 UTC. In the version of 08:53 UTC all six are settled, see the next section; nothing is open.)
""")
rep("""## What I checked and what I did not check
""","""## The files changed during this review

I had saved this report early. At 08:58 UTC I found that carryover.md, short_version.md and README.md had been changed at 08:52-08:53 UTC (md5 now 15c26e3c…, fd91ae5c…, 5cd40f0a…); map.md is the same. I compared the two versions line by line (8 changed lines in carryover.md, 1 in short_version.md, 15 in README.md) and read the new carryover.md once more from the beginning to the end. The changes in the mathematical text correspond to the findings above:

* M1: Proposition B.6(a) now says "for every sufficiently large R there is a function f", with the coordinates and R0 chosen before; Step 1 says "and then any R that is larger than 4R0 and larger than |Z| at all critical points of rho_bar_0 in Omega". This is what the proof gives (R is a fixed number in Steps 2-5, n and t are chosen after it). short_version.md and README.md say the same.
* C1: "C^1 functions of all variables, which are bounded together with their first derivatives, independently of R, c, kappa, y_0". Correct for abs(grad u_d) <= 1 and kappa R^2 <= 1.
* C2: no reference to `reviews/` is left in carryover.md; the header says where the maintainer's remark is stated (B1a, Remark (1): correct).
* C3: the coefficients at Gamma are now gamma_ss, gamma_s phi, gamma_phi phi. G=gamma_ss-t^2 gamma_s phi^2/gamma_phi phi and b^2=t^2 gamma_phi phi are correct. The header has a sentence on the sans serif letters.
* C4: the reason is given, with [A 10.3] (l. 1230 of proof.md: sigma_i is a closed arc whose end points are the poles of Sigma_i; correct).
* C5: README names l. 114.

The other changes in README.md concern run times, the number of threads and the statement that the commands were run again at 08:23-08:37 UTC. I did not check run times; the eight programs that I ran give the saved output. In the new version I found no new error, and the verdicts below hold for it as well.

## What I checked and what I did not check
""")
rep("""the numbers and references of the four files; the three attacks above.
""","""the numbers and references of the four files; the three attacks and the additional test above; the changes of 08:52-08:53 UTC.
""")
rep("""NOT REFUTED (Prop. B.6(a) should say that R can be large, M1)""","""NOT REFUTED (M1: Prop. B.6(a) should say that R can be large; the version of 08:53 says it)""")
open(p,'w',encoding='utf-8').write(s)
