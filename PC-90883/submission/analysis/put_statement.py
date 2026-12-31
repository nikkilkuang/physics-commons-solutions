"""Writes statement.txt of the submission from statement_draft.md, after the same checks as in assemble.py, and compares the numbers of runs in it with trials.jsonl.   python put_statement.py [submission folder]"""
import json, os, sys
O = sys.argv[1] if len(sys.argv) > 1 else '/workspace/submission'
text = [l for l in open('/workspace/statement_draft.md').read().splitlines() if l.strip() and not l.startswith('<!--')]; whole = '\n'.join(text)
assert [l[:2] for l in text if l[:2] in ('1.', '2.', '3.', '4.')] == ['1.', '2.', '3.', '4.'] and text[0].startswith('1.') and text[-1] == 'Signed: <name of the submitter>' and '[' not in whole, 'form of the statement'
R = [json.loads(l) for l in open('/workspace/trials.jsonl') if l.strip()]; count = lambda p: sum(r['name'].startswith(p) for r in R)  # noqa: E731
want = [f"{count('ablation_')} runs of the ablation", f"{count('learning_')} runs for the learning curve"] + (['one run of a larger network'] if count('larger_') else []); missing = [w for w in want if w not in whole]
assert not missing, f'not in the statement: {missing}'
open(os.path.join(O, 'statement.txt'), 'w').write(whole + '\n'); print('statement.txt written;', '; '.join(want))
