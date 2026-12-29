import json, difflib, re, sys
fn = '/home/agent/.claude/projects/-workspace/16daed91-5852-4f30-baf4-de78ecc22082/subagents/agent-a86d176b6d31764ae.jsonl'
want = {'sed -n \'1,60p\' /workspace/section11/carryover.md': (1, 60), "sed -n '61,116p' /workspace/section11/carryover.md": (61, 116), "sed -n '116,176p' /workspace/section11/carryover.md": (116, 176),
        "sed -n '177,232p' /workspace/section11/carryover.md": (177, 232), "sed -n '232,290p' /workspace/section11/carryover.md": (232, 290), "sed -n '291,376p' /workspace/section11/carryover.md": (291, 376)}
ids = {}; res = {}
for l in open(fn, encoding='utf8'):
    try: d = json.loads(l)
    except ValueError: continue
    m = d.get('message', {}); c = m.get('content')
    if not isinstance(c, list): continue
    for b in c:
        if b.get('type') == 'tool_use' and b.get('input', {}).get('command') in want: ids[b['id']] = want[b['input']['command']]
        if b.get('type') == 'tool_result' and b.get('tool_use_id') in ids:
            t = b['content']; t = t if isinstance(t, str) else ''.join(x.get('text', '') for x in t); res[ids[b['tool_use_id']]] = t.split('\n')
old = {}
for (a, b), L in res.items():
    if len(L) < b-a+1: print('short', (a, b), len(L))
    for i in range(a, b+1):
        if i-a < len(L): old[i] = L[i-a]
print('recovered lines', len(old), 'of 376')
O = [old.get(i, '') for i in range(1, 377)]; N = open('/workspace/section11/carryover.md', encoding='utf8').read().split('\n')
open('/tmp/refI_round4/old_carryover.md', 'w', encoding='utf8').write('\n'.join(O)+'\n')
print('new file lines', len(N))
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, O, N, autojunk=False).get_opcodes():
    if tag == 'equal': continue
    print('====', tag, 'old', i1+1, i2, 'new', j1+1, j2)
    A, B = '\n'.join(O[i1:i2]), '\n'.join(N[j1:j2]); wa, wb = re.split(r'(\s+)', A), re.split(r'(\s+)', B)
    for t, a1, a2, b1, b2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if t != 'equal': print('   [', ''.join(wa[max(0, a1-12):a1])[-80:], '] OLD:', repr(''.join(wa[a1:a2])), ' NEW:', repr(''.join(wb[b1:b2])))
