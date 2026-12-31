# compare letters/digits/operators of every changed passage of v10 with the PDF text.
# both sides are reduced to a sequence of plain characters: markup, white space, sub/superscript marks,
# math-alphabet variants and combining marks are removed (NFKD), so only the order of glyphs is compared.
import re, unicodedata, difflib
pdf = open('reviews/scratch_M/pdf.txt', encoding='utf-8').read()
diff = open('reviews/v10/diff_v9_v10.txt', encoding='utf-8').read()
pdf = re.sub(r'\n=====PAGE (\d+)=====\n', '\n', pdf)
def red(s):
    s = s.replace('**', '')
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace('ϱ','ρ').replace('ϕ','φ').replace('ϑ','θ').replace('ς','σ').replace('ϵ','ε').replace('−','-').replace('∖','\\').replace('⋅','·')
    s = re.sub(r'[\s_^{}*>`˙\u00ad\u200b]', '', s)
    return s
P = red(pdf)
blocks = [b for b in re.split(r'\n\s*\n', diff) if b.strip()][1:]
for k, b in enumerate(blocks, 1):
    new = re.sub(r'\[-.*?-\]', '', b, flags=re.S)
    new = re.sub(r'\{\+(.*?)\+\}', r'\1', new, flags=re.S).strip().strip('…')
    R = red(new)
    # locate: best anchor = longest exact match
    sm = difflib.SequenceMatcher(None, P, R, autojunk=False)
    m = sm.find_longest_match(0, len(P), 0, len(R))
    lo = max(0, m.a - m.b - 400); hi = min(len(P), m.a + (len(R) - m.b) + 400)
    W = P[lo:hi]
    sm2 = difflib.SequenceMatcher(None, W, R, autojunk=False)
    match = sum(x.size for x in sm2.get_matching_blocks())
    print(f'--- block {k}: {len(R)} glyphs, matched in order {match}')
    ops = [(t, W[a:b2], R[c:d]) for t, a, b2, c, d in sm2.get_opcodes() if t != 'equal']
    # drop the surplus at both ends of the window
    for t, x, y in ops:
        if len(x) > 80 and y == '': continue
        print('   ', t, 'PDF:', repr(x), ' v10:', repr(y))
