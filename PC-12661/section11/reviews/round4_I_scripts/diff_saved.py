import difflib, re
O = open('/tmp/refI_round4/carryover.md', encoding='utf8').read().split('\n'); N = open('/workspace/section11/carryover.md', encoding='utf8').read().split('\n')
print(len(O), len(N))
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, O, N, autojunk=False).get_opcodes():
    if tag == 'equal': continue
    A, B = '\n'.join(O[i1:i2]), '\n'.join(N[j1:j2]); wa, wb = re.split(r'(\s+)', A), re.split(r'(\s+)', B)
    print('==', tag, 'old', i1+1, i2, 'new', j1+1, j2)
    for t, a1, a2, b1, b2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if t != 'equal': print('   [', ''.join(wa[max(0, a1-10):a1])[-60:], '] OLD:', repr(''.join(wa[a1:a2])), ' NEW:', repr(''.join(wb[b1:b2])))
