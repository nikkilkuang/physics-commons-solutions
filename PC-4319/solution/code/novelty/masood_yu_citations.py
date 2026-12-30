"""INSPIRE-HEP: record of Masood-ul-Alam and Yu, Comm. Anal. Geom. 23 (2015) 377-387, its publication data (an erratum would be
listed there), the papers citing it, and all later papers of the first author. One request every 6 s.
usage: python3 -I masood_yu_citations.py OUT.tsv"""
import json, sys, time, urllib.parse, urllib.request

F = 'titles,arxiv_eprints,earliest_date,authors.full_name,control_number,publication_info,dois,document_type,number_of_pages'

def get(q, size=100):
    url = 'https://inspirehep.net/api/literature?' + urllib.parse.urlencode({'q': q, 'size': size, 'sort': 'mostrecent', 'fields': F})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-agent/1.0'}), timeout=40) as r:
                d = json.load(r)
            time.sleep(6)
            return d['hits']
        except Exception as e:
            code = getattr(e, 'code', None)
            print('ERROR', code, type(e).__name__, '|', q, flush=True)
            time.sleep(65 if code == 429 else 10)
    return None

def line(m):
    ax = (m.get('arxiv_eprints') or [{}])[0].get('value', '-')
    pub = ' | '.join(' '.join(str(p.get(k, '')) for k in ('journal_title', 'journal_volume', 'year', 'page_start', 'artid', 'material')).strip()
                     for p in m.get('publication_info', []))
    doi = ' '.join(d['value'] + (' (' + d['material'] + ')' if d.get('material') else '') for d in m.get('dois', []))
    return '\t'.join([str(m['control_number']), m.get('earliest_date', '-'), ax, m['titles'][0]['title'].replace('\n', ' '),
                      '; '.join(a['full_name'] for a in m.get('authors', [])[:4]), pub, doi])

with open(sys.argv[1], 'w', encoding='utf-8') as fh:
    def dump(label, h):
        head = f"# {label}: " + ('FAILED' if h is None else f"{h['total']} records")
        print(head); fh.write(head + '\n')
        for x in (h or {'hits': []})['hits']:
            print('  ' + line(x['metadata'])); fh.write(line(x['metadata']) + '\n')
    h = get('doi:10.4310/CAG.2015.v23.n2.a7')
    dump('doi:10.4310/CAG.2015.v23.n2.a7', h)
    if not h or h['total'] == 0:
        h = get('t "Uniqueness of de Sitter and Schwarzschild-de Sitter spacetimes"')
        dump('title', h)
    for x in (h or {'hits': []})['hits']:
        r = x['metadata']['control_number']
        dump(f'refersto:recid:{r}', get(f'refersto:recid:{r}'))
    dump('a Masood-ul-Alam and date > 2010', get('a Masood-ul-Alam and date > 2010'))
    dump('title erratum de Sitter uniqueness', get('t erratum and t uniqueness and t "de Sitter"'))
print('DONE')
