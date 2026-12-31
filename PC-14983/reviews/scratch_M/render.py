# render crops of the changed places of the delivered PDF
import sys
sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import pymupdf
doc = pymupdf.open('solution/solution.pdf')
jobs = {  # page: (search text for the top, search text for the bottom, name)
 2: [('Theorem. (i)', 'are moderately equivalent, then', 'p02_theorem'), ('Idea.', 'Letting the parameters', 'p02_idea')],
 5: [('Proof of (ii)', 'takes every value', 'p05_ii'), ('Lemma 2.', None, 'p05_lemma2')],
 6: [(None, 'six hyperbolic sectors', 'p06_lemma2')],
 11: [('Consider (', None, 'p11_25')],
 12: [(None, 'By continuity', 'p12_25')],
 13: [(None, 'uniformly on', 'p13_lemma7')],
 16: [('By Proposition 1', 'By Lemma 7 all nine', 'p16_prop2')],
 31: [(None, 'It is not claimed', 'p31_top'), ('It is not claimed', None, 'p31_refs')],
}
for pn, lst in jobs.items():
    p = doc[pn-1]
    for top, bot, name in lst:
        y0, y1 = 0, p.rect.height
        if top:
            r = p.search_for(top); y0 = r[0].y0 - 6 if r else 0
            if not r: print('top not found', pn, top)
        if bot:
            r = [q for q in p.search_for(bot) if q.y1 > y0]; y1 = r[0].y1 + 16 if r else p.rect.height
            if not r: print('bottom not found', pn, bot)
        clip = pymupdf.Rect(0, y0, p.rect.width, y1)
        p.get_pixmap(dpi=130, clip=clip).save(f'reviews/scratch_M/{name}.png')
        print(name, clip)
