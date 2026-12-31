"""Flatten a stream-json trace: one record per tool_use (time, parent, name, input) and its result text."""
import json, sys
src, out = sys.argv[1], sys.argv[2]
uses = {}; order = []; last_ts = None
with open(src) as f:
    for line in f:
        try: d = json.loads(line)
        except Exception: continue
        ts = d.get('timestamp') or d.get('written_at') or last_ts
        last_ts = ts
        m = d.get('message')
        if d.get('type') == 'assistant' and isinstance(m, dict):
            for c in m.get('content', []):
                if c.get('type') == 'tool_use':
                    uses[c['id']] = {'ts': ts, 'parent': d.get('parent_tool_use_id'), 'name': c['name'], 'input': c['input'], 'result': None}
                    order.append(c['id'])
        elif d.get('type') == 'user' and isinstance(m, dict):
            cont = m.get('content')
            if isinstance(cont, list):
                for c in cont:
                    if isinstance(c, dict) and c.get('type') == 'tool_result' and c.get('tool_use_id') in uses:
                        r = c.get('content')
                        if isinstance(r, list):
                            r = '\n'.join(x.get('text', '') for x in r if isinstance(x, dict))
                        uses[c['tool_use_id']]['result'] = r
                        uses[c['tool_use_id']]['rts'] = ts
        elif d.get('type') == 'system' and d.get('subtype') == 'permission_denied':
            print('PERMISSION_DENIED', json.dumps(d)[:2000])
with open(out, 'w') as g:
    for i in order:
        u = uses[i]; u['id'] = i
        g.write(json.dumps(u) + '\n')
print(len(order), 'tool uses')
