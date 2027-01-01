p='reviews/review8_firstlaw.md'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,(s.count(a),a[:80]); s=s.replace(a,b)
R("608 of the 2063 rings and 147 of the 308 Saturns used are on no such line.","About 600 of the 2063 rings and 150 of the 308 Saturns used are on no such line (spin-up runs, runs at fixed κ, runs along the maxima).")
R("| largest defect / Φ (7 values of κ over the common range) |","| largest defect / Φ (at 7 values of κ over the common range) |")
R("""*Add after "(… 1.6·10⁻³ at worst)":*""","""The value at Ω₁=1.3 is no effect of the S² spin: on the line (1.3,0) the runs with other start values (L13–L23, B22) differ from run A130 by 0.8–2.0·10⁻³, which the one-spin loops already show (largest 2.5·10⁻³).

*Add after "for Saturns (63 tests) to 1.6·10⁻³ at worst.":*""")
R("""*by* "the three Saturn lines without a partner can be compared with Ω₂=0 if a larger step in Ω₂ is allowed: the defect is at most 2·10⁻⁴ for (1.4,0.7), 1.4·10⁻³ for (2,1) and 1.6·10⁻³ for (2,1.8), down to κ=1.55, 2.18 and 2.18". (Details under question 2.)""",
"""*by* "If larger steps in Ω₂ and, as neighbours, the less accurate solutions (z<0.1) are admitted, these three Saturn lines can be followed to their largest S/S*_K as well: the defect is at most 2·10⁻⁴ for (1.4,0.7) against Ω₂=0, 1.4·10⁻³ for (2,1) against Ω₂=0 and 3·10⁻⁴ for (2,1.8) against (2,1); (1.12,1.25) can be followed to κ=0.71 (4.3·10⁻³, against (1.12,1))." (Scripts `sat.py`, `sat3.py`; details under question 2. Then "From these end points on" must be restricted to the rings and to the Saturn (1.12,1.25) at κ<0.71.)""")
R("a second version with the shape known from the spin-up run gives the same within 7·10⁻⁴","a second version with the shape known from the spin-up run gives the same within 4·10⁻⁴")
i=s.index("| comparison | κ | defect / Φ | effect on S/S* |"); j=s.index("## Question 3")
s=s[:i]+"""| comparison | κ | defect / Φ | effect on S/S* |
|---|---|---|---|
| (1.4,0)–(1.4,0.7) | 1.55–2.0 | at most 2·10⁻⁴ | < 0.0001 |
| same, z<0.1 | 1.20 | −6·10⁻⁴ | 0.0001 |
| (2,0)–(2,1) | 2.18–4.0 | −1.4·10⁻³ at the cold end | 0.0003 |
| (2,1)–(2,1.8) | 2.18–4.0 | at most 2·10⁻⁴ | < 0.0001 |
| same, z<0.1 | 1.86 (the maximum) | −2.5·10⁻⁴ | < 0.0001 |
| (2,0)–(2,1.8), z<0.1 | 1.99 | −1.7·10⁻³ | 0.0003 |
| (1.12,1)–(1.12,1.25) | 0.78; 1.14 | −4.3·10⁻³; −4·10⁻⁴ | 0.0008; 0.0001 |
| same, z<0.1 | 0.71 | −4.3·10⁻³ | 0.0008 |

Below κ=1.14 only two lines with Ω₁=1.12 exist, and the two-line interpolation alone costs about 1·10⁻³ at κ=1.14, so the 4·10⁻³ are mostly interpolation. `crude()` stops at κ=1.33 on (1.12,1.25) only because the gap between its solutions with z<0.01 (0.70 to 1.33) is just above its limit; the solutions with z<0.1 fill this gap and give the same defect.
Without any check remains, for the Saturns, only the coldest solution of (1.12,1.25), κ=0.60. Estimated error of S/S* from Φ on all these lines: below 0.001, against a margin of 0.5.

"""+s[j:]
R("recounted: 193 rings with Ω₂ ≥ 1.25, all above the strings, by 0.028–0.074;","recounted: 193 rings with Ω₂ ≥ 1.25, all above the strings, by 0.028–0.074 with the stored ratio of the strings (direct f);")
R("recomputed with an independent S* for 34 solutions: 0.351–0.532.","recomputed with an independent S* for 32 solutions: 0.351–0.532.")
R("(34 of 2371; the full range is the author's output)","(32 of 2371; the full range is from the rerun of the author's script)")
R("It matches l.16, 18 and 33,","It matches l.15, 18 and 33,")
R("@@RERUN@@","byte-identical.")
import subprocess; R("@@END@@",subprocess.run(['date','-u','+%Y-%m-%d %H:%M:%S'],capture_output=True,text=True).stdout.strip())
open(p,'w').write(s)
