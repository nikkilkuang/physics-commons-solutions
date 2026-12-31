#!/usr/bin/env python3
"""Build trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the PC-7995 v2 run:
the main agent (trace/session.jsonl.gz) and each of its 15 subagents, the referees that wrote the 15 reports in reviews/
(trace/subagents/<report>-<agent id>/session.jsonl.gz).

  python3 -I make_trace.py

Sources (read only): publish/PC-007995/_internal/trace_withheld/session.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz,
redacted by the coordinator. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") / V2_PUBLISH_ADDENDUM_PC7995 decision 10,
as in the PC-13306 package:
  0. tools/pre_prep.py: in the main session, drop the runner prompt (the first user message; not published) and the copy of
     it in the 14 compaction summaries; in the main session and in three subagent sessions, replace the runner's process
     command line (which holds the prompt) in the process listings that show it;
     tools/sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. tools/trace_filter.py (unchanged copy of the PC-13306 filter for Claude Code session files);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is then removed from the shipped folder (its sha256 is recorded).
Writes only inside review/draft_scratch/PC-007995/trace_build/.
"""
import glob, gzip, hashlib, json, os, shutil, subprocess
from collections import Counter

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # review/draft_scratch/PC-007995
BASE = os.path.dirname(os.path.dirname(os.path.dirname(S)))            # the project folder
TB = f'{S}/trace_build'
TW = f'{BASE}/publish/PC-007995/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
# subagent id -> report in reviews/ (from the brief of each subagent, its first user message, which names the report file)
SUB = {'a27042949e6b18a5f': 'review1_theoremA', 'a9dbd5b6e052f0151': 'review1_theoremB',
       'aa880ad2b0de3f7d4': 'review1_sections2_7_citations', 'a299389562a2f48b3': 'review2_theoremC',
       'a778d18c64fa00231': 'review3_core', 'a90aa734647f0b32f': 'review3_final', 'ab976d1498b11cb37': 'review4_changes',
       'a08177019b11dccda': 'review5_dataclass', 'a5fb5735be16b8595': 'review6_slices', 'ab4e63b7d31373ef6': 'review7_final',
       'ab9c5c0b37d629698': 'review8_sec76', 'a324118582f912f4a': 'review9_edits', 'a6993f1a2904b09e4': 'review10_complete',
       'a02702c5249c788ec': 'review11_changes', 'a1f82cab2ec788e25': 'review12_additions'}
# number of user/assistant/system records with the runner's process command line, per session file (asserted in pre_prep.py)
CMD_RECORDS = {'main': 5, 'a27042949e6b18a5f': 1, 'a9dbd5b6e052f0151': 2, 'a02702c5249c788ec': 2}
# strings that must not occur in any converted file (asserted below): quotes of the runner prompt and of the runner options,
# private names and paths. The list is read from our working folder and is not published, because it quotes the prompt.
LEAK = json.load(open(f'{S}/tools/leak_terms.json', encoding='utf-8'))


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
    key = 'main' if drop_prompt else os.path.basename(out).rsplit('-', 1)[1]
    pp = json.loads(sh('python3', '-I', f'{S}/tools/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json',
                       '--cmd-records', str(CMD_RECORDS.get(key, 0)), *(['--main'] if drop_prompt else [])))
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
            '--problem', 'PC-7995', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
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
    info['leak_check'] = {k: text.count(k) for k in LEAK}
    assert not any(info['leak_check'].values()), info['leak_check']
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}
    def main_notes(pp, n_agent):
        yield ('The session of the main agent of the run is included, from the session start (2026-12-31T14:18Z) to its last '
               'event (its final message, 2026-12-31T21:08Z); the run ended by itself at 21:08:55Z. There was no resume. The runner '
               f'prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} characters) is not included as a '
               f'record, and the {pp["summaries"]} compaction summaries each had a section that copies it; the body of that section '
               f'was replaced by a marker ({pp["summary_chars_removed"]:,} characters in all). The rest of the summaries, which '
               'paraphrase parts of the prompt, is kept. The agent reads the public task.md in its first tool calls. In '
               f'{len(pp["cmdline_records"])} tool outputs (process listings at 15:16Z, 15:40Z, 15:53Z, 18:39Z and 20:24Z) the command line '
               'of the runner process, which holds the runner prompt, was replaced by a marker '
               f'({pp["cmdline_chars_removed"]:,} characters removed). '
               f'The {n_agent} subagents that the main agent launched (its referees, reports in reviews/) are converted separately, '
               'in subagents/ of this folder; their prompts and final reports are also part of this session as tool calls and results.')
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', main_notes, True)
    for aid, lab in SUB.items():
        def sub_notes(pp, n_agent, aid=aid, lab=lab):
            yield (f'This is the session of one subagent of the run, the referee that wrote reviews/{lab}.md (agent id {aid}), '
                   'from its brief (written by the main agent) to its last event; the main session is ../../session.jsonl.gz.')
            if pp['cmdline_records']:
                yield (f'In {len(pp["cmdline_records"])} tool output(s) of this subagent (process listings) the command line of the '
                       'runner process, which holds the runner prompt and the runner options, was replaced by a marker '
                       f'({pp["cmdline_chars_removed"]:,} characters removed).')
        src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}', sub_notes, False)
        allinfo[lab]['agent_id'] = aid
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
