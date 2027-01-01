import sys
sys.path.append("/home/agent/.local/lib/python3.12/site-packages")
import pymupdf
src, dst = sys.argv[1], sys.argv[2]
doc = pymupdf.open(src)
with open(dst, 'w') as f:
    for i, p in enumerate(doc):
        f.write('\n\n=== page %d ===\n' % (i+1))
        f.write(p.get_text())
print(src, len(doc), 'pages')
