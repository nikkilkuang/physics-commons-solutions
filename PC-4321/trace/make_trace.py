#!/usr/bin/env python3
"""Build trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the PC-4321 v2 run:
the main agent (trace/session.jsonl.gz) and each of its 29 subagents, the referees that wrote the 29 reports in reviews/
(trace/subagents/<report>-<agent id>/session.jsonl.gz).

  python3 -I make_trace.py

Sources (read only): publish/PC-004321/_internal/trace_withheld/session.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz,
redacted by the coordinator. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") / V2_PUBLISH_ADDENDUM_PC4321 decision 7,
as in the PC-7995 package:
  0. pre_prep.py: in the main session, drop the runner prompt (the first user message; not published), the copy of
     it in the 46 compaction summaries and the passages of the summaries that restate or quote it; in the main session and in four subagent sessions, replace the runner's process
     command line (which holds the prompt) in the process listings that show it; in the main session, replace the focus
     note of the stop hook (part of the runner instructions) wherever it occurs;
     sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-13306 and PC-7995 packages for Claude Code session files);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is then removed from the shipped folder (its sha256 is recorded).
Writes only inside review/draft_scratch/PC-004321/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # review/draft_scratch/PC-004321
BASE = os.path.dirname(os.path.dirname(os.path.dirname(S)))            # the project folder
TB = f'{S}/trace_build'
TW = f'{BASE}/publish/PC-004321/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
# subagent id -> report in reviews/ (the report file that the subagent writes with a Write or Bash tool call)
SUB = {'a51289486203abdd6': 'review_A_1', 'a6eafa598456b2dc0': 'review_BD_1', 'a7d9eb9d25c560f5e': 'review_C_1',
       'a826566e576310454': 'review_E_1', 'af7911996edf5ddac': 'review_F_1', 'aba583cbb03bcde38': 'review_F_2',
       'a7f9d19270a0e9e4b': 'review_B2_1', 'a4c1828d86ca35cae': 'review_F_3', 'a40b81d27e6a47545': 'review_claims_repro',
       'a47d90f6c8e2b8a2d': 'review_final_1', 'a611904678e3e3418': 'review_F6_1', 'ab096e4e6fd06419a': 'review_F8_1',
       'a041e958f6f795b7d': 'review_E2_1', 'ac80b4270a3915c58': 'review_G_1', 'a790a1c5f8429ffed': 'review_G2_1',
       'a1ab8d150911e4fb6': 'review_H_1', 'af795020b81f0b3dc': 'review_F9_1', 'af7a728cd606fbbf8': 'review_J_1',
       'a6c38e7618d88b98d': 'review_final_2', 'a09b7118fc500b619': 'review_N_1', 'a95548ed5e9bdd530': 'review_K_1',
       'a9a7f5f5d125c2805': 'review_K_2', 'a283cee5df5c314af': 'review_L_1', 'adf7236470b224e7f': 'review_final_3',
       'aff4a1b28e5a2300b': 'review_rest_1', 'a1271735c4e21966f': 'review_L_2', 'a692966d4b3e9818a': 'review_M_1',
       'af24444877250296e': 'review_M_2', 'ae7a538d524d91f41': 'review_M_3'}
# number of user/assistant/system records with the runner's process command line, per session file (asserted in pre_prep.py)
CMD_RECORDS = {'main': 7, 'a1ab8d150911e4fb6': 1, 'a283cee5df5c314af': 1, 'a6c38e7618d88b98d': 1, 'af24444877250296e': 1}
# strings that must not occur in any converted file (asserted below): quotes of the runner prompt, of the focus note of the
# stop hook and of the runner options, private names and paths. The list is read from our working folder and is not
# published, because it quotes the prompt.
LEAK = json.load(open(f'{S}/tools/leak_terms.json', encoding='utf-8'))
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')
EMAIL_GROUP = re.compile(r'\}\s*@\s*[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')
EMAIL_OK = {'noreply' + '@' + 'anthropic.com'}   # allowed if present (written split, so that this file holds no address)


CUT_NOTE = ("To keep the file small, long tool outputs and inputs are cut to their first and last halves, each cut marked "
            "'[... N characters cut]': outputs to 1000 characters ({outputs_cut} outputs, {output_chars_cut:,} characters), "
            "outputs that are mostly numbers (tables) to 400 characters ({tables_cut} outputs, {table_chars_cut:,} characters), "
            "and string fields of tool inputs (commands, code) to 2000 characters ({inputs_cut} inputs, {input_chars_cut:,} characters). "
            "Messages and reasoning are not cut.")


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def sh(*c):
    return subprocess.run(c, check=True, capture_output=True, text=True).stdout


def report_written(src, rep):
    """True if the subagent writes reviews/<rep>.md (Write tool, or a Bash command that writes it)."""
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        d = json.loads(line)
        if d.get('type') != 'assistant':
            continue
        for b in d['message'].get('content') or []:
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                i = b.get('input') or {}
                if b.get('name') == 'Write' and (i.get('file_path') or '').endswith(f'reviews/{rep}.md'):
                    return True
                if b.get('name') == 'Bash' and re.search(r'(>\s*\S*|tee\s+\S*)reviews/' + re.escape(rep) + r'\.md|reviews/'
                                                          + re.escape(rep) + r'\.md\s*<<', i.get('command') or ''):
                    return True
    return False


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
            '--problem', 'PC-4321', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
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
    # e-mail addresses: plain ones (expected: none), TeX brace groups of several names before the at sign, and the TeX
    # obfuscation macro rot (backslash, 'rot', opening brace)
    info['email_like'] = sorted(set(EMAIL.findall(text)))
    info['email_group'] = EMAIL_GROUP.findall(text)
    info['rot_macro'] = text.count('\\' + 'rot{')
    assert set(info['email_like']) <= EMAIL_OK and not info['email_group'] and not info['rot_macro'], \
        (info['email_like'], info['email_group'], info['rot_macro'])
    shutil.copy(p, f'{work}/session.plain.jsonl')   # kept in the work folder for the seq pointers of gen_docs.py
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}

    def main_notes(pp, n_agent):
        yield ('The session of the main agent of the run is included, from the session start (2026-12-30T08:04Z) to its last '
               'event (2026-12-31T23:01:51Z); the run was stopped by us at 23:02:29Z after its last addition was re-run. There '
               'was no resume. The runner '
               f'prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} characters) is not included as a '
               f'record, and the {pp["summaries"]} compaction summaries each had a section that copies it; the body of that section '
               f'was replaced by a marker ({pp["summary_chars_removed"]:,} characters in all). The passages of the summaries that '
               'restate or quote the prompt are replaced by markers in the same way as the copies: in each summary the opening '
               'paragraph of the section "Primary Request and Intent" and the list after it (the task as given, the budget, the '
               f'milestones, the deliverables; {pp["intent_chars_removed"]:,} characters in all), {pp["quotes_removed"]} quotations '
               f'of the prompt and {sum(v for k, v in pp.items() if k.startswith("phrase:"))} short pieces of its wording. The rest of '
               'the summaries (the run\'s own account of its work, its claim and its state) is kept. The agent reads the public task.md in its first tool calls. In '
               f'{len(pp["cmdline_records"])} tool outputs (process listings) the command line '
               'of the runner process, which holds the runner prompt, was replaced by a marker '
               f'({pp["cmdline_chars_removed"]:,} characters removed). The focus note that the stop hook appends to its "Time '
               'remaining" message (a part of the runner instructions) was replaced by a marker in each of its '
               f'{pp["focus_notes_removed"]} occurrences in the session file ({len(pp["focus_user_messages"])} Stop-hook messages, '
               'the compaction summaries after them and the hook\'s status records). '
               f'The {n_agent} subagents that the main agent launched (its referees, reports in reviews/) are converted separately, '
               'in subagents/ of this folder; their prompts and final reports are also part of this session as tool calls and results.')
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', main_notes, True)
    assert allinfo['main']['subagent_calls'] == len(SUB), allinfo['main']['subagent_calls']
    for aid, lab in SUB.items():
        src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
        assert report_written(src, lab), (aid, lab)

        def sub_notes(pp, n_agent, aid=aid, lab=lab):
            yield (f'This is the session of one subagent of the run, the referee that wrote reviews/{lab}.md (agent id {aid}), '
                   'from its brief (written by the main agent) to its last event; the main session is ../../session.jsonl.gz.')
            if pp['cmdline_records']:
                yield (f'In {len(pp["cmdline_records"])} tool output(s) of this subagent (process listings) the command line of the '
                       'runner process, which holds the runner prompt and the runner options, was replaced by a marker '
                       f'({pp["cmdline_chars_removed"]:,} characters removed).')
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}', sub_notes, False)
        allinfo[lab]['agent_id'] = aid
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
