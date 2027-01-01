p='reviews/review4_changes.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)
rep(r'### F1 (gap; items 4, 8). The case of accumulating poles is empty in 6.3(i), (ii), and the question "not decided" can be answered',
    r'### F1 (gap; items 4, 8). Accumulating poles: the hypothesis (A$_O$) of 6.3(i), (ii) can never be satisfied, and for literal PIE there is no such S-matrix at all')
rep(r"but by (b) every one of them violates (A$_O$) on $O\subset D$.",
    r"but by (b) every one of them violates (A$_O$) on $O\subset D$. (This is the failure of (A$_O$), for all zeros together. Whether Assumption 1 or 2 must then fail for a *single* zero function is not shown by (b).)")
rep(r'### F2 (moderate; items 8, 4). "Not decided: whether (A$_D$) can fail for a PIE S-matrix" depends on the reading, and in the reading used in the text itself $M_{\rm I}$ decides it',
    r'### F2 (moderate; items 8, 4). "Not decided: whether (A$_D$) can fail for a PIE S-matrix" depends on the reading of PIE; for the weaker form that the text itself uses as a paraphrase, $M_{\rm I}$ is an example')
open(p,'w').write(s); print('ok')
