"""Last correction of my own report R9_credits.md (exact-match replacements, each must occur once)."""
import subprocess
P = 'reviews/R9_credits.md'
s = open(P, encoding='utf-8').read()

old = ("- No PDF is stored for Hui et al., Sen, Dias et al., Rocha de Farias, Huang et al., Alexakis, Borghini and Mazzieri "
       "(arXiv:1711.07024) and the papers of December 2026 on Einstein metrics. Their section and theorem numbers were counted "
       "from the LaTeX source.")
new = ("- No PDF is stored for Huang et al. and Alexakis; this report gives no theorem numbers from these two papers. For Hui et al., "
       "Sen, Dias et al., Rocha de Farias, Borghini and Mazzieri (arXiv:1711.07024) and the three papers of December 2026 on "
       "Einstein metrics the numbers were first counted from the LaTeX source. PDF files of them were added at 17:57 to 17:59 UTC "
       "(`sources/pdf_v14/`), and the numbers agree: Hui et al., Section 4.3, p. 32 (component h_0: p. 33; h_1: (3.46), p. 17; all Love "
       "numbers vanish for D = 4: p. 39); Sen, Section 2.4, p. 18 (three translational zero modes: p. 19), Appendix A, p. 33; Dias "
       "et al., uniqueness papers, pp. 1 and 4, central configurations with N > 2, pp. 4 and 5; Rocha de Farias, Theorem C, p. 4, "
       "Theorem D, p. 5, Ambrozio's part, pp. 4, 8 and 9, \"numerically, without a rigorous proof\", p. 32; Borghini and Mazzieri, "
       "Definition 2, p. 3, Theorem 1.4(ii), p. 9; arXiv:2612.45148, Proposition 5.1, p. 21; arXiv:2612.45232, Proposition 2.3 and "
       "Remark 2.4, p. 12; arXiv:2612.46732, Proposition 5.1, p. 28, paragraph \"Killing fields\", p. 51.")
assert s.count(old) == 1
s = s.replace(old, new)

first, rest = s.split('\n', 1)
assert first.startswith('Wed Dec 30 18:06:35 UTC 2026 (report finished;')
now = subprocess.run(['date', '-u'], capture_output=True, text=True).stdout.strip()
first = first.replace('Wed Dec 30 18:06:35 UTC 2026', now, 1)
open(P, 'w', encoding='utf-8').write(first + '\n' + rest)
print(first)
