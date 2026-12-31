#!/usr/bin/env python3
"""Build trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the PC-91502 v2 run:
the main agent (trace/session.jsonl.gz) and each of its 15 subagents (trace/subagents/<R>-<agent id>/session.jsonl.gz).

  python3 -I make_trace.py

Sources (read only): publish/PC-091502/_internal/trace_withheld/session.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz,
redacted by the coordinator. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") / V2_PUBLISH_ADDENDUM_PC91502 decision 9:
  0. tools/pre_prep.py (main only): drop the runner prompt (the first user message of the session file; not published);
     tools/sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. tools/trace_filter.py (unchanged copy of the PC-4319 / PC-5854 filter for Claude Code session files);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is then removed from the shipped folder (its sha256 is recorded).
Writes only inside review/draft_scratch/PC-091502/trace_build/.
"""
import glob, gzip, hashlib, json, os, shutil, subprocess
from collections import Counter

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # review/draft_scratch/PC-091502
BASE = os.path.dirname(os.path.dirname(os.path.dirname(S)))            # the project folder
TB = f'{S}/trace_build'
TW = f'{BASE}/publish/PC-091502/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
# subagent id -> (referee label, description of the Agent call in the main session)
SUB = {'af09b9ca081aafe9f': 'M2-first', 'aa7b391ec94af3ba3': 'M2', 'a39ffe650d7a107d8': 'T2', 'ae371330a2798e283': 'T3',
       'a5749f20efb21eeff': 'cert', 'a93c2f957d4329f3b': 'final1', 'a7301ffe8bd059d03': 'final2', 'a0d566b0ae4b94162': 'final3',
       'ac172a81fd19f04d9': 'final4', 'a1ec87056851207d0': 'final5', 'ace09fecc16bebbfa': 'final6', 'a7c18a97275e2c6cc': 'final7',
       'a6ed579f73e2c976f': 'final8', 'a57397fcc33e251e8': 'final9', 'ab68fb35957f70241': 'short'}
# label -> report in reviews/ (M2-first was stopped by the infrastructure error at about 04:04 UTC and wrote no report)
REPORT = {'M2-first': None, 'M2': 'reviews/M2_review.md', 'T2': 'reviews/T2_review.md', 'T3': 'reviews/T3_review.md',
          'cert': 'reviews/cert_review.md', 'short': 'reviews/short_proof_review.md',
          **{f'final{i}': f'reviews/final_review_{i}.md' for i in range(1, 10)}}
CUT_NOTE = ("To keep the file small, long tool outputs and inputs are cut to their first and last halves, each cut marked "
            "'[... N characters cut]': outputs to 1000 characters ({outputs_cut} outputs, {output_chars_cut:,} characters), "
            "outputs that are mostly numbers (tables) to 400 characters ({tables_cut} outputs, {table_chars_cut:,} characters), "
            "and string fields of tool inputs (commands, code) to 2000 characters ({inputs_cut} inputs, {input_chars_cut:,} characters). "
            "Messages and reasoning are not cut.")


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def sh(*c):
    return subprocess.run(c, check=True, capture_output=True, text=True).stdout


def build(src, work, out, problem_notes, drop_prompt):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    pp = None
    if drop_prompt:
        pp = json.loads(sh('python3', '-I', f'{S}/tools/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json'))
        src = f'{work}/src_fixed.jsonl.gz'
    sp = json.loads(sh('python3', '-I', f'{S}/tools/sub_paths.py', src, f'{work}/src_paths.jsonl.gz', f'{work}/sub_paths_counts.json'))
    src = f'{work}/src_paths.jsonl.gz'
    pc = json.loads(sh('python3', '-I', f'{BASE}/runner/pctrace_prep.py', src, f'{work}/prep.jsonl', '--main-only',
                       '--max-output-chars', '1000', '--max-table-chars', '400', '--max-input-chars', '2000'))
    sh('python3', '-I', f'{S}/tools/trace_filter.py', f'{work}/prep.jsonl', f'{work}/prep_filtered.jsonl', f'{work}/filter_counts.json')
    fc = json.load(open(f'{work}/filter_counts.json'))
    os.replace(f'{work}/prep_filtered.jsonl', f'{work}/prep.jsonl')
    c = Counter({'outputs_cut': 0, 'output_chars_cut': 0, 'tables_cut': 0, 'table_chars_cut': 0, 'inputs_cut': 0, 'input_chars_cut': 0})
    c.update(fc['cuts_in_kept_records'])
    rec = fc['records']
    dropped = sum(v for k, v in rec.items() if k.startswith('dropped:'))
    sys_other = sum(v for k, v in rec.items() if k.startswith('kept:system:') and k not in ('kept:system:init', 'kept:system:compact_boundary'))
    n_agent = n_think = n_think_text = 0
    for line in open(f'{work}/prep.jsonl', encoding='utf-8'):
        d = json.loads(line)
        for b in ((d.get('message') or {}).get('content') or []) if isinstance(d.get('message'), dict) else []:
            if isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('name') in ('Agent', 'Task'):
                n_agent += 1
            if isinstance(b, dict) and b.get('type') in ('thinking', 'redacted_thinking'):
                n_think += 1
                n_think_text += bool(b.get('thinking'))
    omitted = list(problem_notes(pp, n_agent)) + [
        CUT_NOTE.format(**c),
        f'The absolute path of the container working directory of the run was replaced by <run> in all string values '
        f'({sp["replacements"]:,} replacements in {sp["records_changed"]:,} records of the session file), before the other steps.',
        f'Dropped before conversion: {dropped:,} internal records of the session file (copies of API requests with the system '
        'prompt and tool listings, call-started copies of tool calls, routing, cost and queue records, and attachments such as '
        'environment, listings and reminders); attachments of type queued_command (notifications of finished background '
        f'commands and subagents) are kept as system notes. {sys_other} status records of type system (stop-hook summaries and '
        'similar) are not converted by pc_trace.py; the stop-hook messages themselves are kept as user messages.',
        'Redacted before conversion: keys and tokens, private paths, user and host names, IP addresses, e-mail addresses and '
        'file-system names were replaced; encrypted thinking signatures and binary attachments (images, PDF pages) were omitted. '
        f'Of the {n_think} reasoning blocks of the session file, {n_think - n_think_text} are stored without text and do not '
        f'appear; the other {n_think_text} are included.']
    args = ['python3', '-I', PCT, 'convert', f'{work}/prep.jsonl', '-o', out,
            '--problem', 'PC-91502', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
    for o in omitted:
        args += ['--omitted', o]
    conv = sh(*args)
    chk = sh('python3', '-I', PCT, 'check', out)
    assert chk.strip().splitlines()[-1].startswith('OK'), chk
    p = f'{out}/session.jsonl'
    with open(p + '.gz', 'wb') as g:
        subprocess.run(['gzip', '-n', '-9', '-c', p], check=True, stdout=g)
    ev = [json.loads(l) for l in open(p, encoding='utf-8')]
    text = open(p, encoding='utf-8').read()
    info = {'bytes': os.path.getsize(p), 'sha256': sha(p), 'bytes_gz': os.path.getsize(p + '.gz'), 'sha256_gz': sha(p + '.gz'),
            'events': len(ev), 't_first': ev[0]['t'], 't_last': ev[-1]['t'], 'types': dict(Counter(e['type'] for e in ev)),
            'tools': dict(Counter(e.get('tool') for e in ev if e['type'] == 'tool_call')),
            'roles_types': {f'{a}/{b}': n for (a, b), n in sorted(Counter((e['role'], e['type']) for e in ev).items())},
            'placeholders': {k: text.count(k) for k in ('<email>', '<ip>', '<fs>', '<path>', '<user>', '<host>', '<REDACTED>',
                                                        '<omitted>', '[removed: email]', '[removed: token]', '/home/[removed]', '/' + 'workspace', '/' + 'fsx')},
            'subagent_calls': n_agent, 'thinking_blocks': n_think, 'thinking_blocks_with_text': n_think_text,
            'convert': conv.strip(), 'check': chk.strip(), 'pre_prep': pp, 'sub_paths': sp, 'prep': pc, 'filter': fc}
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}
    def main_notes(pp, n_agent):
        yield ('The session of the main agent of the run is included, from the session start (2026-12-31T01:51Z) to its last '
               'event (2026-12-31T13:04:59Z, a response stopped by a safety classifier); the session file has no later conversation '
               'record, and we stopped the run at 14:22:52Z. The runner prompt (the first user message of the '
               f'session file, {pp["runner_prompt_chars"]:,} characters) is not included as a record, but the compaction summaries '
               'quote parts of it; the agent reads the public task.md in its first tool calls. The short message of the runner after '
               'the one resume (an infrastructure error, 2026-12-31 04:05Z) is included. Some API calls were refused by a safety '
               'classifier and retried; these harness messages are included. '
               f'The {n_agent} subagents that the main agent launched (its referees) are converted separately, in subagents/ of this '
               'folder; their prompts and final reports are also part of this session as tool calls and results.')
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', main_notes, True)
    for aid, lab in SUB.items():
        def sub_notes(pp, n_agent, aid=aid, lab=lab):
            yield (f'This is the session of one subagent of the run, the referee "{lab}" (agent id {aid}; report: '
                   f'{REPORT[lab] or "none, stopped with the session by the infrastructure error at about 04:04 UTC"}), from its brief '
                   '(written by the main agent) to its last event; the main session is ../../session.jsonl.gz.')
        src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}', sub_notes, False)
        allinfo[lab]['agent_id'] = aid
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
