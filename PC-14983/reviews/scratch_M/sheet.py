import sys
sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import pymupdf
doc = pymupdf.open('solution/solution.pdf')
for s in range(2):
    out = pymupdf.open(); W, H = 8*150, 2*212
    pg = out.new_page(width=W, height=H)
    for k in range(16):
        i = 16*s + k
        if i < doc.page_count:
            r = pymupdf.Rect((k % 8)*150, (k//8)*212, (k % 8)*150+148, (k//8)*212+210)
            pg.show_pdf_page(r, doc, i); pg.draw_rect(r, width=0.3)
    pg.get_pixmap(dpi=110).save(f'reviews/scratch_M/sheet{s+1}.png')
# text blocks reaching outside the page or images overlapping text
for i, p in enumerate(doc, 1):
    im = [pymupdf.Rect(b['bbox']) for b in p.get_text('dict')['blocks'] if b['type'] == 1]
    tx = [pymupdf.Rect(b['bbox']) for b in p.get_text('dict')['blocks'] if b['type'] == 0]
    for r in tx:
        if r.x1 > p.rect.width - 20 or r.x0 < 20 or r.y1 > p.rect.height - 20: print('page', i, 'text near the edge', r)
        for q in im:
            if (r & q).get_area() > 5: print('page', i, 'text/image overlap', r, q)
    if im: print('page', i, 'images', len(im))
