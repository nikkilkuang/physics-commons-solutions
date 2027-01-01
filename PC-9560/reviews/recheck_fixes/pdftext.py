"""Crude text extraction from pdfTeX PDFs (read only): inflate the streams, read the TJ/Tj strings.
Used only to compare printed theorem numbers with the numbers obtained by counting the TeX counters.
usage: python3 -I pdftext.py file.pdf pattern [context]"""
import re, sys, zlib
fn, pat = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 200
data = open(fn, 'rb').read()
LIG = {0o13: 'ff', 0o14: 'fi', 0o15: 'fl', 0o16: 'ffi', 0o17: 'ffl', 0o173: '-', 0o174: '--'}
def unesc(b):
    out, i = [], 0
    while i < len(b):
        c = b[i]
        if c == 0x5c and i + 1 < len(b):
            m = re.match(rb'[0-7]{1,3}', b[i+1:i+4])
            if m:
                out.append(int(m.group(), 8)); i += 1 + len(m.group()); continue
            e = b[i+1]
            out.append({ord('n'): 10, ord('r'): 13, ord('t'): 9, ord('b'): 8, ord('f'): 12}.get(e, e)); i += 2; continue
        out.append(c); i += 1
    return ''.join(LIG.get(x, chr(x) if 32 <= x < 127 else '?') for x in out)
def arr(b):
    s, i = '', 0
    for m in re.finditer(rb'\(((?:\\.|[^\\()])*)\)|(-?\d+\.?\d*)', b, re.S):
        if m.group(1) is not None: s += unesc(m.group(1))
        elif float(m.group(2)) < -200: s += ' '
    return s
pages = []
for m in re.finditer(rb'(?<!end)stream\r?\n', data):
    try: t = zlib.decompressobj().decompress(data[m.end():m.end()+4000000])
    except Exception: continue
    if b'TJ' not in t and b'Tj' not in t: continue
    s = ''
    for k in re.finditer(rb'\[((?:\\.|\((?:\\.|[^\\()])*\)|[^\]])*)\]\s*TJ|\(((?:\\.|[^\\()])*)\)\s*Tj|(-?[\d.]+)\s+(-?[\d.]+)\s+T[dD]', t, re.S):
        if k.group(1) is not None: s += arr(k.group(1))
        elif k.group(2) is not None: s += unesc(k.group(2))
        elif abs(float(k.group(4))) > 5: s += '\n'
        else: s += ' ' if float(k.group(3)) > 2 else ''
    pages.append(s)
txt = '\n<<page>>\n'.join(pages)
n = 0
for m in re.finditer(pat, txt):
    n += 1
    print('...', txt[max(0, m.start()-60): m.end()+ctx].replace('\n', ' | '), '\n')
    if n > 25: break
print('matches:', n, 'pages/streams:', len(pages))
