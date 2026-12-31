# every {+...+} piece of the diff, and the text around it with the changes carried out, must be in v10;
# every excerpt with the removals kept must NOT be in v10 (otherwise a change was not made)
import re, sys
diff = open('reviews/v10/diff_v9_v10.txt', encoding='utf-8').read()
v10 = open('reviews/v10/solution_v10.md', encoding='utf-8').read()
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
V = norm(v10)
blocks = [b for b in re.split(r'\n\s*\n', diff) if b.strip()][1:]
print('blocks', len(blocks))
for k, b in enumerate(blocks, 1):
    new = re.sub(r'\[-.*?-\]', '', b, flags=re.S)
    new = re.sub(r'\{\+(.*?)\+\}', r'\1', new, flags=re.S)
    new = norm(new).strip('…').strip()
    old = re.sub(r'\{\+.*?\+\}', '', b, flags=re.S)
    old = re.sub(r'\[-(.*?)-\]', r'\1', old, flags=re.S)
    old = norm(old).strip('…').strip()
    nadd = len(re.findall(r'\{\+', b)); nrem = len(re.findall(r'\[-', b))
    print(k, 'added', nadd, 'removed', nrem, 'new text in v10:', new in V, '| old text in v10:', old in V, '|', new[:60])
