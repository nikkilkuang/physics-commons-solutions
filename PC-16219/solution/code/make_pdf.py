"""Typeset a Markdown file with Unicode formulas as PDF: python3 code/make_pdf.py IN.md OUT.pdf

Needs `pip install --user typst markdown-it-py`. Only the presentation is changed: x_a, x_{ab}, x^a, x^{ab}
become real sub- and superscripts. The Markdown file remains the authoritative text.
"""
import sys, re, json, unicodedata
from markdown_it import MarkdownIt
import typst

WORDS = ('max',)                       # subscripts of several letters that are written without braces

def lit(s):                            # a string literal; nothing in it is interpreted by typst
    return '#' + json.dumps(s, ensure_ascii=False) + ';' if s else ''

def group(s, i):
    """Argument of '_' or '^' that starts at position i: returns (text, end)."""
    if s[i] == '{':
        depth = 0
        for k in range(i, len(s)):
            depth += (s[k] == '{') - (s[k] == '}')
            if depth == 0: return s[i+1:k], k+1
        raise ValueError('unbalanced braces: ' + s[i:i+40])
    for w in WORDS:
        if s.startswith(w, i): return w, i+len(w)
    k = i+1
    while k < len(s) and 0x300 <= ord(s[k]) <= 0x36f: k += 1     # combining accents
    return s[i:k], k

FUNC = set('log exp sup inf min max lim'.split())
MATH = set(('dr du Cr dt ds CL dv fr Br dD rf qh cr gw dm rg rq qw CT dZ rZ dh ah rh Cu CX uF rr rP Cd dS rW fp fq ab dG fe rN fN '
            'jr Rf CD vr jM BL cs fg rw vm um vX kt tP kT CXs Zdr CTd Yrd rqw rgw CTW abcd '
            'rQ vf vdv dx Rr pq rE Cy CJ dz dX tg nF xr jA jF yF zr nc nx nY uO Idv Ys yv Cv Cs xv vD CvD Ce dT').split())
REL = '=≤≥<>∈∉⊂→≡≈≠↦↓↑≅≢'
TOKEN = re.compile(r"C8[67]a?(?![0-9])|[A-Zv][\u0300-\u036f]|[A-Za-z]+(?![\u0300-\u036f])|[α-ωϱϕ][\u0300-\u036f]*|.", re.S)
ACCENT = {'\u0304': '¯', '\u0303': '˜', '\u0302': 'ˆ', '\u0307': '˙'}      # the font sets these too low on tall letters: placed by hand (acc in HEAD)
TALL = 'βδζθλξ'

def is_word(w): return len(w) > 1 and w not in MATH and w not in FUNC

# In the italic text font the letters v and ν look almost the same. Both are taken from the mathematical font, where they differ clearly.
SPECIAL = {'v': '𝑣', 'ν': '𝜈'}
PRECOMPOSED = 'ÊĖûḡṙẏẽāŜᾱ'          # letters of formulas that are stored as one accented character; à in names stays as it is
def italics(t):
    return ''.join('#mi("' + SPECIAL[x] + '");' if x in SPECIAL else '#text(style: "italic")[' + lit(x) + ']' for x in re.split('([vν])', t) if x)

def styled(s, before='', after='', top=True):
    """Letters of formulas in italics, minus signs, thin spaces around relations. before/after: neighbouring text."""
    s = ''.join(unicodedata.normalize('NFD', c) if c in PRECOMPOSED else c for c in s)
    full = before + s + after; off = len(before); out = []; buf = ''
    def flush():
        nonlocal buf
        if buf: out.append(lit(buf)); buf = ''
    toks = [(m.group(), m.start()+off) for m in TOKEN.finditer(s)]
    for t, i in toks:
        prev, nxt = full[:i], full[i+len(t):]
        italic = False
        if t[0].isascii() and t.isalpha():
            if len(t) == 1:
                italic = True
                label = re.search(r'(?:^|[\s,;\[–"])\($', prev) and re.match(r'\d?\)', nxt)
                label = label or (re.search(r'\(\d$', prev) and nxt[:1] == ')')
                named = re.search(r'(Theorem|Theorems|Lemma|Proposition|Corollary|Corollaries|Appendix|and|Route|C,) $', prev) and t in 'ABCD' and not re.match(r'\w|[_^(=≤≥]| large', nxt)
                named = named or (re.search(r'(Theorem|Theorems|Theorems E and) $', prev) and t in 'EF' and not re.match(r'\w|[_^(=≤≥]', nxt))
                article = t in 'aAI' and re.match(r' [A-Za-z*C]', nxt) and not re.match(r' large\b', nxt) and not re.search(r'[=≤≥<>+·/]\s?$', prev)
                genitive = t == 's' and prev.endswith("'") and len(prev) > 1 and prev[-2].isalpha()
                abbrev = re.match(r'\.[a-z]\.', nxt) or re.search(r'\b[ei]\.$', prev)
                number = t in 'AB' and re.match(r'\.\d', nxt) and not re.search(r'[\w=+·/]$', prev)           # A.1, (B.3)
                if label or named or article or genitive or abbrev or number: italic = False
            else: italic = t in MATH
        elif re.match(r'[α-ωϱϕ]', t): italic = True
        if t == '-':
            w = re.match(r'[A-Za-z]+', nxt)
            date = re.search(r'\d{4}(-\d\d)?$', prev) and re.match(r'\d\d', nxt)
            if not (w and is_word(w.group()) and prev[-1:].strip()) and not date: t = '−'
        if len(t) == 2 and t[1] in ACCENT and t[0] in SPECIAL:
            flush(); out.append('#accs("' + SPECIAL[t[0]] + '", ' + json.dumps(ACCENT[t[1]], ensure_ascii=False) + ');')
        elif len(t) == 2 and t[1] in ACCENT and (t[0] in TALL or 'A' <= t[0] <= 'Z'):
            flush(); out.append('#acc(' + json.dumps(t[0], ensure_ascii=False) + ', ' + json.dumps(ACCENT[t[1]], ensure_ascii=False) + ');')
        elif italic:
            flush(); out.append(italics(t))
        elif top and t in REL and prev[-1:] not in ('', ' ') and nxt[:1] not in ('', ' '):
            if t == '=' and buf.endswith(':'): buf = buf[:-1]; t = ':='
            buf += '\u202f' + t + ('' if nxt[:1] == ':' else '\u2009')
        else: buf += t
    flush()
    return ''.join(out)

SIZE = [1.0, 0.70, 0.54, 0.45]                    # size of level 0, 1, 2, 3 relative to the line
def formula(s, level=0, shift=0.0):
    """level: nesting depth; shift: baseline shift of this group in units of the line's font size."""
    out, buf, i, start = [], '', 0, 0
    def flush(end):
        nonlocal buf
        if buf: out.append(styled(buf, s[max(0, start-40):start], s[end:end+40], level == 0)); buf = ''
    while i < len(s):
        c = s[i]
        if c in '_^' and i > 0 and i+1 < len(s) and not s[i-1].isspace() and not s[i+1].isspace():
            flush(i)
            arg, j = group(s, i+1)
            if level == 0 and j < len(s)-1 and s[j] in '_^' and s[j] != c and not s[j+1].isspace():      # both: stacked
                arg2, j = group(s, j+1)
                b, t = (arg, arg2) if c == '_' else (arg2, arg)
                out.append('#box($attach(#box(width: 0pt), b: #[' + formula(b, 1, 0) + '], t: #[' + formula(t, 1, 0) + '])$)')
            else:
                n = min(level+1, 3)
                sh = shift + SIZE[level]*(0.22 if c == '_' else -0.40)
                out.append(f'#text(size: {SIZE[n]/SIZE[level]:.3f}em, baseline: {sh/SIZE[n]:.3f}em)[' + formula(arg, n, sh) + ']')
            i = start = j
        else:
            if not buf: start = i
            buf += c; i += 1
    flush(len(s))
    return ''.join(out)

FILE = re.compile(r'((?:code|reviews|solution|scratch|lean)/[A-Za-z0-9_./-]*[A-Za-z0-9]|\b[a-z]+(?:_[a-z0-9]+)+\.(?:py|md|json))')
def text(s):
    parts = FILE.split(s)
    return ''.join('#raw(' + json.dumps(p) + ');' if k % 2 else formula(p) for k, p in enumerate(parts))

def inline(tok):
    out = []; skip = 0
    # join neighbouring text tokens, so that an escaped '_' is seen together with its context
    toks = []
    for t in tok.children:
        if t.type in ('text', 'text_special'):
            if toks and toks[-1][0] == 'text': toks[-1] = ('text', toks[-1][1] + t.content); continue
            toks.append(('text', t.content))
        else: toks.append((t.type, t))
    for ty, t in toks:
        if ty == 'text': out.append(text(t))
        elif ty == 'softbreak': out.append(lit(' '))
        elif ty == 'hardbreak': out.append('#linebreak();')
        elif ty == 'code_inline': out.append('#raw(' + json.dumps(t.content, ensure_ascii=False) + ');')
        elif ty == 'strong_open': out.append('#strong[')
        elif ty == 'em_open': out.append('#emph[')
        elif ty == 'link_open': out.append('#link(' + json.dumps(t.attrs['href']) + ')[')
        elif ty in ('strong_close', 'em_close', 'link_close'): out.append(']')
        else: raise ValueError(ty)
    return ''.join(out)

def convert(md):
    out = []; cols = 0
    toks = MarkdownIt('commonmark').enable('table').parse(md)
    for t in toks:
        ty = t.type
        if ty == 'heading_open': out.append(f'#heading(level: {t.tag[1:]})[')
        elif ty == 'heading_close': out.append(']\n\n')
        elif ty == 'paragraph_open': out.append('' if t.hidden else '#par[')
        elif ty == 'paragraph_close': out.append('' if t.hidden else ']\n\n')
        elif ty == 'inline': out.append(inline(t))
        elif ty == 'blockquote_open': out.append('#block(inset: (left: 9pt, right: 4pt, y: 5pt), stroke: (left: 2pt + rgb("#7a8aa0")), fill: rgb("#f5f7fa"), width: 100%)[')
        elif ty == 'blockquote_close': out.append(']\n\n')
        elif ty == 'bullet_list_open': out.append('#list(')
        elif ty == 'ordered_list_open': out.append(f'#enum(start: {t.attrs.get("start", 1)}, ')
        elif ty in ('bullet_list_close', 'ordered_list_close'): out.append(')\n\n')
        elif ty == 'list_item_open': out.append('[')
        elif ty == 'list_item_close': out.append('], ')
        elif ty == 'table_open': out.append('\x00'); cols = 0
        elif ty == 'th_open': cols += 1; out.append('[#strong[')
        elif ty == 'th_close': out.append(']], ')
        elif ty == 'td_open': out.append('[')
        elif ty == 'td_close': out.append('], ')
        elif ty == 'table_close':
            out.append(')\n\n'); k = max(i for i, x in enumerate(out) if x == '\x00')
            out[k] = f'#table(columns: {cols}, inset: 5pt, stroke: 0.4pt + rgb("#999999"), '
        elif ty in ('fence', 'code_block'): out.append('#raw(block: true, ' + json.dumps(t.content, ensure_ascii=False) + ')\n\n')
        elif ty == 'hr': out.append('#line(length: 100%)\n\n')
        elif ty in ('thead_open','thead_close','tbody_open','tbody_close','tr_open','tr_close'): pass
        else: raise ValueError(ty)
    return ''.join(out)

HEAD = '''#set page(paper: "a4", margin: (x: 2.1cm, y: 2.2cm), numbering: "1")
#set text(font: ("Libertinus Serif", "New Computer Modern Math", "DejaVu Sans Mono"), size: 10.5pt, lang: "en", features: (calt: 0, liga: 0, dlig: 0))
#set par(leading: 0.68em, spacing: 0.95em)
#show heading.where(level: 1): set text(size: 15pt)
#show heading.where(level: 2): set text(size: 12.5pt)
#show heading: set block(above: 1.3em, below: 0.8em)
#set raw(theme: none)
#let acc(b, m) = box({ text(style: "italic", b); place(top + center, dx: 0.08em, dy: -0.17em, text(m)) })
#let mi(x) = text(font: "New Computer Modern Math", style: "normal", weight: 450, x)
#let accs(b, m) = box({ mi(b); place(top + center, dx: 0.04em, dy: 0em, text(m)) })
'''
if __name__ == '__main__':
    src = open(sys.argv[1], encoding='utf-8').read()
    typ = HEAD + convert(src)
    if len(sys.argv) > 3: open(sys.argv[3], 'w', encoding='utf-8').write(typ)
    pdf = typst.compile(typ.encode('utf-8'))
    open(sys.argv[2], 'wb').write(pdf); print('written', sys.argv[2], len(pdf), 'bytes')
