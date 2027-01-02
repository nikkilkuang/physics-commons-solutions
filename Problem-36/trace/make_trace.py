#!/usr/bin/env python3
"""Build trace_build/trace/ (pc-trace/1) from the coordinator-redacted Claude Code session files of the
stellarator-coil-reconstruction run (Problem 36), the whole run (2026-12-31 02:20 UTC to 2027-01-02 02:17 UTC): the main agent
(trace/session.jsonl.gz) and its 2 subagents (trace/subagents/<label>-<agent id>/session.jsonl.gz).

  python3 -I make_trace.py

Sources (read only): publish/stellarator-coil-reconstruction/_internal/trace_withheld/session.redacted.jsonl.gz and
subagents/agent-*.redacted.jsonl.gz. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") and the data precedents
(publish/PC-090883, publish/PC-002878):
  0. pre_prep.py (this folder): the runner prompt, its copies in the compaction summaries, the Stop-hook texts, the runner's
     process command line and the remaining 9-word windows of the runner instructions are replaced by markers;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (copy in this folder, checked equal);
  2. trace_filter.py (unchanged copy of the PC-1680-v2 / PC-13306 filter for Claude Code session files, checked equal);
  3. the site's pc_trace.py convert --model claude-opus-5-6 and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is kept in the work folder, the shipped folder has only the gzipped file.
Reads the instruction files only to pass them to pre_prep.py. Writes only inside
review/draft_scratch/stellarator-coil-reconstruction/trace_build/.
"""
import gzip, hashlib, json, os, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(T, '..', '..', '..', '..'))  # the project folder: this file is in publish/<package>/_internal/tools/
TB = f'{BASE}/review/draft_scratch/stellarator-coil-reconstruction/trace_build'
TW = f'{BASE}/publish/stellarator-coil-reconstruction/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
WARGS = ['--w-src', f'{BASE}/runs_meta_hx/stellarator-coil-reconstruction/prompt.txt',
         '--w-src', f'{BASE}/runner/hx/stellarator-coil-reconstruction.prompt.md',
         '--w-focus', f'{BASE}/runner/hx/stellarator-coil-reconstruction.stop_focus.txt',
         '--w-focus', f'{BASE}/review/draft_scratch/stellarator-coil-reconstruction/hook_fixed.txt',
         '--task', f'{BASE}/hepex/tasks/stellarator-coil-reconstruction/task.md']
SUB = {'a943d0275f771729f': ('review_0912', 'the fresh-context reviewer of the finished result that the main agent started on '
                             '2027-01-01 at 09:12 UTC (read-only review of the code, the numbers and the claims)'),
       'a64db2f139c2ff71d': ('final_read_2341', 'the fresh-context last reader of the report that the main agent started on '
                             '2027-01-01 at 23:41 UTC (read-only review of README.md and statement_draft.md)')}
SUMMARIES = {'main': 20, 'a943d0275f771729f': 1, 'a64db2f139c2ff71d': 0}
HOOKS, CMD_RECORDS = 4, 5
HARNESS = 'Claude Code 2.1.358'
CUT_NOTE = ("To keep the file small, long tool outputs and inputs are cut to their first and last halves, each cut marked "
            "'[... N characters cut]': outputs to 1000 characters ({outputs_cut} outputs, {output_chars_cut:,} characters), "
            "outputs that are mostly numbers (tables) to 400 characters ({tables_cut} outputs, {table_chars_cut:,} characters), "
            "and string fields of tool inputs (commands, code) to 2000 characters ({inputs_cut} inputs, {input_chars_cut:,} characters). "
            "Messages and reasoning are not cut.")


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def sh(*c):
    return subprocess.run(c, check=True, capture_output=True, text=True).stdout


def build(src, work, out, key, notes):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    main = key == 'main'
    mods = Counter(json.loads(l).get('message', {}).get('model') for l in gzip.open(src, 'rt', encoding='utf-8')
                   if json.loads(l).get('type') == 'assistant')
    assert set(mods) == {'claude-opus-5-6'}, mods
    args = ['python3', '-I', f'{T}/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json', *WARGS,
            '--summaries', str(SUMMARIES[key])]
    if main:
        args += ['--main', '--hooks', str(HOOKS), '--cmd-records', str(CMD_RECORDS)]
    pp = json.loads(sh(*args))
    pc = json.loads(sh('python3', '-I', f'{T}/pctrace_prep.py', f'{work}/src_fixed.jsonl.gz', f'{work}/prep.jsonl', '--main-only',
                       '--max-output-chars', '1000', '--max-table-chars', '400', '--max-input-chars', '2000'))
    sh('python3', '-I', f'{T}/trace_filter.py', f'{work}/prep.jsonl', f'{work}/prep_filtered.jsonl', f'{work}/filter_counts.json')
    fc = json.load(open(f'{work}/filter_counts.json'))
    os.replace(f'{work}/prep_filtered.jsonl', f'{work}/prep.jsonl')
    c = Counter({'outputs_cut': 0, 'output_chars_cut': 0, 'tables_cut': 0, 'table_chars_cut': 0, 'inputs_cut': 0, 'input_chars_cut': 0})
    c.update(fc['cuts_in_kept_records'])
    rec = fc['records']
    dropped = sum(v for k, v in rec.items() if k.startswith('dropped:'))
    n_agent = n_think = n_think_text = 0
    for line in open(f'{work}/prep.jsonl', encoding='utf-8'):
        d = json.loads(line)
        for b in ((d.get('message') or {}).get('content') or []) if isinstance(d.get('message'), dict) else []:
            if isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('name') in ('Agent', 'Task'):
                n_agent += 1
            if isinstance(b, dict) and b.get('type') in ('thinking', 'redacted_thinking'):
                n_think += 1
                n_think_text += bool(b.get('thinking'))
    omitted = list(notes(pp)) + [
        CUT_NOTE.format(**c),
        f'Dropped before conversion: {dropped:,} internal records of the session file (copies of API requests with the system '
        'prompt and tool listings, call-started copies of tool calls, routing, cost and queue records, and attachments such as '
        'environment, listings and reminders); attachments of type queued_command (notifications of finished background '
        'commands and subagents) are kept as system notes.',
        'Redacted by the coordinator before these steps: keys and tokens, private paths, user and host names, IP addresses and '
        'e-mail addresses were replaced by placeholders. '
        f'Of the {n_think} reasoning blocks of the session file, {n_think - n_think_text} are stored without text and do not '
        f'appear; the other {n_think_text} are included.']
    args = ['python3', '-I', PCT, 'convert', f'{work}/prep.jsonl', '-o', out, '--problem', 'Problem 36', '--model',
            'claude-opus-5-6', '--harness', HARNESS]
    for o in omitted:
        args += ['--omitted', o]
    conv = sh(*args)
    chk = sh('python3', '-I', PCT, 'check', out)
    assert chk.strip().splitlines()[-1].startswith('OK'), chk
    p = f'{out}/session.jsonl'
    shutil.copy(p, f'{work}/session.plain.jsonl')
    with open(p + '.gz', 'wb') as g:
        subprocess.run(['gzip', '-n', '-9', '-c', p], check=True, stdout=g)
    ev = [json.loads(l) for l in open(p, encoding='utf-8')]
    text = open(p, encoding='utf-8').read()
    info = {'bytes': os.path.getsize(p), 'sha256': sha(p), 'bytes_gz': os.path.getsize(p + '.gz'), 'sha256_gz': sha(p + '.gz'),
            'events': len(ev), 't_first': ev[0]['t'], 't_last': ev[-1]['t'], 'assistant_records': mods['claude-opus-5-6'],
            'types': dict(Counter(e['type'] for e in ev)),
            'tools': dict(Counter(e.get('tool') for e in ev if e['type'] == 'tool_call')),
            'placeholders': {k: text.count(k) for k in ('<email>', '<ip>', '<fs>', '<path>', '<user>', '<host>', '<REDACTED>',
                                                        '[removed: email]', '[removed: token]', '/home/[removed]', '/' + 'fsx')},
            'subagent_calls': n_agent, 'thinking_blocks': n_think, 'thinking_blocks_with_text': n_think_text,
            'convert': conv.strip(), 'check': chk.strip(), 'pre_prep': pp, 'prep': pc, 'filter': fc}
    os.remove(p)
    return info


def main():
    for f, ref in (('pctrace_prep.py', f'{BASE}/runner/pctrace_prep.py'),
                   ('trace_filter.py', f'{BASE}/publish/PC-001680-v2/trace/trace_filter.py')):
        assert sha(f'{T}/{f}') == sha(ref), f
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}

    def main_notes(pp):
        yield ('The whole run is included: the session of the main agent from its first record (2026-12-31T02:20:35Z) to its '
               'last (2027-01-02T02:17:20Z); the run ended at 2027-01-02T02:17:22Z with exit status 0 and was never resumed. '
               f'The runner prompt (the first user message, {PROMPT_CHARS:,} characters) is replaced by a marker. '
               'The agent reads the public task.md in its first tool calls.')
        yield (f'In the {pp["summaries"]} compaction summaries of the main agent three sections were replaced by markers: the '
               f'copy of the user messages (section 6, {pp["sec6_chars"]:,} characters), the restatement of the request '
               f'(section 1, {pp["sec1_chars"]:,} characters) and the next step, which quotes the user messages (section 9, '
               f'{pp["sec9_chars"]:,} characters). The rest of the summaries (the agent\'s notes on its work) is kept.')
        yield (f'The text of the {pp["hooks"]} messages of the runner\'s Stop hook after their first line was replaced by a '
               f'marker (the time remaining is not kept), and {pp.get("focus_copies", 0)} copies of its standing reminder in other records '
               f'were replaced by a short marker. In {pp["cmd_records"]} tool outputs (process listings) the command line of the '
               f'runner process, which holds the runner prompt ({pp["cmd_lines"]} lines, {pp["cmd_chars"]:,} characters), was '
               f'replaced by a marker. Remaining word sequences of the runner instructions (any 9 consecutive words that are '
               f'not also in the public task.md) were replaced by a marker in {pp["w9_runs"]} places ({pp["w9_chars"]:,} '
               'characters), mostly quotations in the agent\'s reasoning and in the subagent briefs; the same was done for any 6 '
               'consecutive words of the target and milestone parts of the runner prompt that are not in task.md, in '
               f'{pp.get("w6_runs", 0)} places ({pp.get("w6_chars", 0):,} characters). Notes of the time left (an amount '
               'of time followed by "left", "remaining" or "before the deadline", and the time of the deadline) were replaced '
               f'by "[time note withheld]" in {pp.get("time_notes", 0)} places of the source session (before the cuts below), '
               'and the agent\'s paraphrase of the hook\'s request by the marker of the '
               f'runner instructions in {pp.get("hook_para", 0)} places. Notes of the cadence of the status updates and of the '
               f'remaining time were replaced by "[time note withheld]" in {pp.get("cadence_time", 0)} places, and the agent\'s '
               f'restatements of the runner\'s rule on the status file by the marker of the runner instructions in '
               f'{pp.get("cadence_rule", 0)} places.')
        yield ('The 2 subagents that the main agent launched (fresh-context reviewers of the same model) are converted '
               'separately, in subagents/ of this folder; their prompts and final reports are also part of this session as '
               'tool calls and results.')
    PROMPT_CHARS = 11374
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', 'main', main_notes)
    assert allinfo['main']['subagent_calls'] == len(SUB) == 2, allinfo['main']['subagent_calls']
    for aid, (lab, what) in SUB.items():
        def sub_notes(pp, aid=aid, what=what):
            yield (f'This is the session of one subagent of the run, {what} (agent id {aid}), from its prompt (written by the '
                   'main agent) to its last event; the main session is ../../session.jsonl.gz.')
            if pp.get('summaries'):
                yield (f'In its compaction summary three sections were replaced by markers: the copy of the user messages '
                       f'(section 6, {pp["sec6_chars"]:,} characters), the restatement of the request (section 1, '
                       f'{pp["sec1_chars"]:,} characters) and the next step (section 9, {pp["sec9_chars"]:,} characters).')
            if pp.get('w9_runs') or pp.get('w6_runs'):
                yield (f'Word sequences of the runner instructions (any 9 consecutive words not also in the public task.md) '
                       f'were replaced by a marker in {pp.get("w9_runs", 0)} places ({pp.get("w9_chars", 0):,} characters), and '
                       'any 6 consecutive words of the target and milestone parts of the runner prompt that are not in task.md '
                       f'in {pp.get("w6_runs", 0)} places ({pp.get("w6_chars", 0):,} characters).')
        allinfo[lab] = build(f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz', f'{TB}/work_{lab}',
                             f'{TB}/trace/subagents/{lab}-{aid}', aid, sub_notes)
        allinfo[lab]['agent_id'] = aid
        allinfo[lab]['what'] = what
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:90],
              {a: b for a, b in v['placeholders'].items() if b})


if __name__ == '__main__':
    main()
