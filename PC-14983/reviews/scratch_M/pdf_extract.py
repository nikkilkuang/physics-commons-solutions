# extracts the text of the delivered PDF (read only) page by page
import sys
sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import pymupdf
src, out = sys.argv[1], sys.argv[2]
doc = pymupdf.open(src)
print('pages', doc.page_count, 'metadata', {k: v for k, v in doc.metadata.items() if v})
with open(out, 'w', encoding='utf-8') as f:
    for i, p in enumerate(doc, 1):
        f.write(f'\n=====PAGE {i}=====\n')
        f.write(p.get_text())
