#!/usr/bin/env python3
"""Build trace_build/trace_ship/ (pc-trace/1) from the redacted Claude Code session files of the whole follow-up run
PC-006437-s2 (the run that was given the first run's folder), from its start to its end: the main agent
(session.jsonl.gz) and its 38 subagents, the referees of the run (subagents/<report>-<agent id>/session.jsonl.gz,
<report> = the name of the report in the run's reviews/ folder that the subagent wrote). The first run's record is in the
trace of the first PC-6437 submission and is not shipped again.

  python3 -I make_trace.py

Source (read only): publish/PC-006437-N/_internal/trace_withheld/ (main.redacted.jsonl.gz and
subagents/*.redacted.jsonl.gz), redacted automatically before we received them. Procedure as in the first and second
PC-6437 packages and the PC-4321, PC-2878, PC-4690, PC-16147 and PC-7363 packages:
  0. pre_prep.py: the runner prompt, its copies and restatements, the note given to the run with its prompt, pieces and
     quotations of the runner instructions, the messages of the stop hook (time remaining and reminder), rule sentences of
     the referee briefs, due times, deadlines and other timing rules, passages that restate what a milestone of the
     runner instructions consists of, the target and fallback restated in the run's plan and summaries, and author
     addresses are replaced by markers (see pre_prep.py; the word
     windows are given to it as sha256 only, in files of our working folder that are not included); sub_paths.py: the
     container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-13306, PC-4321 and PC-2878 packages);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl); the times of the first and last event in the
     notes of the main record are taken from a first conversion;
  4. gzip -n -9; the plain file is kept in the work folder (for the pointers and the checks), the shipped folder has only
     the gzipped file (its plain sha256 is recorded).
Writes only inside review/draft_scratch/PC-006437-N/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))                                 # publish/PC-006437-N/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))   # the project folder
TB = f'{BASE}/review/draft_scratch/PC-006437-N/trace_build'
TWF = f'{BASE}/publish/PC-006437-N/_internal/trace_withheld'
OUT = f'{TB}/trace_ship'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
START, END = '2027-01-01T05:32:06Z', '2027-01-02T05:18:18Z'   # start and end of the run; every source record is in between
W9 = f'{T}/prompt_w9_n.json'
RULES = f'{T}/prompt_rules_n.json'
# subagent id -> the report in the run's reviews/ folder that the subagent wrote (Write tool call or Bash command)
SUB = {'afcc8810eb13c4c1d': 'review_R1_theorem2', 'a52f6a2db8a28bea7': 'review_R2_theorem3',
       'a1f9477a18bf93d6f': 'review_R3a_lemmaNT_sec0-5', 'a1465c830e8ea6218': 'review_R3b_lemmaNT_sec6-7',
       'ae7c1ba9907592064': 'review_R4_theoremP', 'afd20da25d5311a45': 'review_R5_theoremP_E',
       'a591bc867c1df2004': 'review_R6_theoremP_sec3', 'a215ef78335008cbe': 'review_R7_theoremQ',
       'ad0ff0337205111ef': 'review_R8a_nonorientable', 'aae7e663b1f49275a': 'review_R8b_assembled',
       'a045df8d80d89c9b9': 'review_R9_theoremN', 'a6fec78d048f89d63': 'review_R10_theoremN',
       'aaac55629904d1334': 'review_R11a_sections0-3', 'ab0998d1804d49c89': 'review_R11b_sections4-6',
       'ac175bb20cae7bd9b': 'review_R12a_theoremL', 'ae7e72bcc62ff1e31': 'review_R12b_theoremL',
       'a5fb8723868e42ae1': 'review_R12c_section6', 'ae1c554347e39e74a': 'review_R12d_section7',
       'ae6e2cf8a3ae34929': 'review_R13a_sections067', 'a1f298adba728842e': 'review_R13b_theoremL',
       'a13b852b53f0b66d3': 'review_R14_section6', 'aeacb2954b0f1fcd3': 'review_R15_partG',
       'af77a77ab066cfef6': 'review_R16_partH', 'a61c3d4fec628c7bc': 'review_R17a_partH_final',
       'a47d27f6036803faf': 'review_R17b_consistency', 'a74030525d3d7639b': 'review_R18_theoremS',
       'ad73c90c6811ea0eb': 'review_R19_partI', 'ae6dd488e9e56af59': 'review_R20_sectionI6',
       'a0171556c79b7496f': 'review_R21_consistency', 'abab3d7973130d115': 'review_R22a_repairs_EF',
       'add23729eba85e578': 'review_R22b_repairs_GHI', 'aef8ae13b3ad287e3': 'review_R23_sectionI7',
       'a341b56294e042e3e': 'review_R24_corollaryCd', 'a211c07300f431f3e': 'review_R25_summaries',
       'a063a751fe0525476': 'review_R26a_sectionI8', 'a67670f96203482f9': 'review_R26b_sectionI8',
       'a93b8966f060cf91c': 'review_R27_remarkI8', 'a9cadb77f1ad1cc02': 'review_R28_finalI8'}
CUT_NOTE = ("To keep the file small, long tool outputs and inputs are cut to their first and last halves, each cut marked "
            "'[... N characters cut]': outputs to 1000 characters ({outputs_cut} outputs, {output_chars_cut:,} characters), "
            "outputs that are mostly numbers (tables) to 400 characters ({tables_cut} outputs, {table_chars_cut:,} characters), "
            "and string fields of tool inputs (commands, code) to 2000 characters ({inputs_cut} inputs, {input_chars_cut:,} characters). "
            "Messages and reasoning are not cut.")
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')
EMAIL_GROUP = re.compile(r'\}\s*@\s*[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def sh(*c):
    return subprocess.run(c, check=True, capture_output=True, text=True).stdout


def report_written(src, rep):
    """True if the subagent writes reviews/<rep>.md (Write tool, or a Bash command that writes it: a redirection, tee,
    or Python's open())."""
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        d = json.loads(line)
        if d.get('type') != 'assistant':
            continue
        for b in d['message'].get('content') or []:
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                i = b.get('input') or {}
                if b.get('name') == 'Write' and (i.get('file_path') or '').endswith(f'reviews/{rep}.md'):
                    return True
                if b.get('name') == 'Bash' and re.search(r'(>\s*\S*|tee\s+\S*|open\([\'"]\S*)(reviews/)?' + re.escape(rep) +
                                                          r'\.md', i.get('command') or ''):
                    return True
    return False


def build(src, work, out, problem_notes, key):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    main = key == 'main'
    ts = [json.loads(l).get('timestamp') or '' for l in gzip.open(src, 'rt', encoding='utf-8')]
    t_src = max(ts)
    assert START < min(x for x in ts if x) and t_src < END, (key, t_src)
    pp = json.loads(sh('python3', '-I', f'{T}/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json',
                       '--record', 'followup', '--w9', W9, '--rules', RULES, '--log', f'{work}/pre_prep_removed.jsonl',
                       *(['--main'] if main else [])))
    src = f'{work}/src_fixed.jsonl.gz'
    sp = json.loads(sh('python3', '-I', f'{T}/sub_paths.py', src, f'{work}/src_paths.jsonl.gz', f'{work}/sub_paths_counts.json'))
    src = f'{work}/src_paths.jsonl.gz'
    pc = json.loads(sh('python3', '-I', f'{BASE}/runner/pctrace_prep.py', src, f'{work}/prep.jsonl', '--main-only',
                       '--max-output-chars', '1000', '--max-table-chars', '400', '--max-input-chars', '2000'))
    sh('python3', '-I', f'{T}/trace_filter.py', f'{work}/prep.jsonl', f'{work}/prep_filtered.jsonl', f'{work}/filter_counts.json')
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

    def omitted_notes(t_first, t_last):
        return list(problem_notes(pp, n_agent, t_first, t_last)) + [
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

    def convert(o_dir, omitted):
        args = ['python3', '-I', PCT, 'convert', f'{work}/prep.jsonl', '-o', o_dir,
                '--problem', 'PC-6437', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
        for o in omitted:
            args += ['--omitted', o]
        return sh(*args)
    first = f'{work}/pass1'   # a first conversion gives the times of the first and last event for the notes
    shutil.rmtree(first, ignore_errors=True)
    convert(first, omitted_notes('?', '?'))
    ev1 = [json.loads(l) for l in open(f'{first}/session.jsonl', encoding='utf-8')]
    shutil.rmtree(first)
    conv = convert(out, omitted_notes(ev1[0]['t'], ev1[-1]['t']))
    chk = sh('python3', '-I', PCT, 'check', out)
    assert chk.strip().splitlines()[-1].startswith('OK'), chk
    p = f'{out}/session.jsonl'
    shutil.copy(p, f'{work}/session.plain.jsonl')            # kept in the work folder for the pointers and the checks
    with open(p + '.gz', 'wb') as g:
        subprocess.run(['gzip', '-n', '-9', '-c', p], check=True, stdout=g)
    ev = [json.loads(l) for l in open(p, encoding='utf-8')]
    assert (ev[0]['t'], ev[-1]['t'], len(ev)) == (ev1[0]['t'], ev1[-1]['t'], len(ev1)), key
    text = open(p, encoding='utf-8').read()
    info = {'bytes': os.path.getsize(p), 'sha256': sha(p), 'bytes_gz': os.path.getsize(p + '.gz'), 'sha256_gz': sha(p + '.gz'),
            'events': len(ev), 't_first': ev[0]['t'], 't_last': ev[-1]['t'], 't_last_source_record': t_src,
            'types': dict(Counter(e['type'] for e in ev)),
            'tools': dict(Counter(e.get('tool') for e in ev if e['type'] == 'tool_call')),
            'roles_types': {f'{a}/{b}': n for (a, b), n in sorted(Counter((e['role'], e['type']) for e in ev).items())},
            'placeholders': {k: text.count(k) for k in ('<email>', '<ip>', '<fs>', '<path>', '<user>', '<host>', '<REDACTED>',
                                                        '<omitted>', '[removed: email]', '[removed: token]', '/home/[removed]',
                                                        '/' + 'workspace', '/' + 'fsx')},
            'record': 'followup', 'subagent_calls': n_agent, 'thinking_blocks': n_think, 'thinking_blocks_with_text': n_think_text,
            'convert': conv.strip(), 'check': chk.strip(), 'pre_prep': pp, 'sub_paths': sp, 'prep': pc, 'filter': fc}
    info['email_like'] = sorted(set(EMAIL.findall(text)))
    info['email_group'] = EMAIL_GROUP.findall(text)
    info['rot_macro'] = text.count('\\' + 'rot{')
    assert not info['email_like'] and not info['email_group'] and not info['rot_macro'], \
        (info['email_like'], info['email_group'], info['rot_macro'])
    assert not info['placeholders']['/' + 'workspace'] and not info['placeholders']['/' + 'fsx']
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def phr(pp):
    return sum(v for k, v in pp.items() if k.startswith('phrase:'))


def addr_n(pp):
    return sum(v for k, v in pp.items() if k.startswith('addr:'))


def addr(pp):
    return (f'The addresses of the authors in the front matter of the LaTeX sources of papers that the agents read (postal '
            f'addresses; the e-mail addresses were already `<email>`) are replaced by "[author address removed]" '
            f'({addr_n(pp)} places).')


def marker_notes(pp):
    """the markers of steps 5 and 7-11 of pre_prep.py in one session file (for the omitted lines)"""
    out = []
    if pp.get('hook_messages_removed') or pp.get('time_left_removed'):
        out.append('The messages of the stop hook (part of the runner instructions: the time remaining, the focus note and a '
                   'reminder) were replaced by a marker '
                   f'({pp.get("hook_messages_removed", 0)} place(s) in the messages and their copies), and a time remaining '
                   f'quoted elsewhere by "[time remaining removed]" ({pp.get("time_left_removed", 0)} place(s)).')
    if pp.get('focus_notes_removed'):
        out.append(f'The focus note of the stop hook (part of the runner instructions) was replaced by a marker in '
                   f'{pp["focus_notes_removed"]} place(s).')
    if phr(pp):
        out.append(f'Wording of the runner prompt quoted or repeated was replaced by "[wording of the runner prompt removed]" '
                   f'({phr(pp)} place(s)).')
    if pp.get('rule_sentences_removed') or pp.get('rule_lines_removed'):
        out.append('Sentences of the referee briefs (and of their copies) that restate the runner\'s rules on publication and '
                   'network use were replaced by '
                   f'"[rules of the run on publication and network use removed]" '
                   f'({pp.get("rule_sentences_removed", 0) + pp.get("rule_lines_removed", 0)} place(s)).')
    w = pp.get('w9_runs_removed', 0) + pp.get('quote6_removed', 0)
    if w:
        out.append('Quotations of the runner instructions, and runs of nine or more words that copy them, were replaced by '
                   f'"[words of the runner instructions removed]" ({w} place(s): {pp.get("quote6_removed", 0)} quotations, '
                   f'{pp.get("w9_runs_removed", 0)} run(s) of words).')
    pl = pp.get('plan_lines_removed', 0) + pp.get('plan_sentences_removed', 0)
    if pl:
        out.append('Lines of the run\'s plan.md and of its compaction summaries that restate the runner instructions were '
                   f'replaced by "[words of the runner instructions removed]" ({pl} line(s)).')
    names = {'due:deadline': 'deadlines', 'due:milestone_time': 'due times', 'due:milestone_by': 'due times',
             'due:due': 'due times', 'due:refresh': 'due times', 'due:next_update': 'due times', 'due:next_le': 'due times',
             'due:left': 'amounts of time left', 'due:in_left': 'amounts of time left',
             'due:until': 'time notes', 'due:by_about': 'time notes', 'due:timebox': 'time notes',
             'due:limit_at': 'time notes',
             'due:dur_budget_ends': 'time notes', 'due:dur_budget': 'time notes', 'due:limit_dur': 'time notes',
             'due:brief_dur': 'time notes', 'due:write_after': 'time notes', 'due:timebox_dur': 'time notes',
             'due:plan_dur': 'time notes', 'due:from_clock': 'time notes',
             'due:rest_time': 'time notes', 'due:time_left': 'time notes', 'due:deadline_ref': 'time notes',
             'due:is_due': 'time notes', 'due:cadence': 'time notes',
             'due:due_field': '"due" fields of status.json', 'timing:due_time': 'due times',
             'timing:due_last': 'due times', 'timing:timing': 'other timing rules', 'timing:rule': 'other timing rules',
             'timing:clause': 'other timing rules'}
    due = Counter()
    for k, v in pp.items():
        if k in names and v:
            due[names[k]] += v
    if due:
        out.append('Due times, deadlines, amounts of time left, references to the remaining time or the deadline of the run, '
                   'clock-time bounds and durations of its time boxes, plans and referee time limits, and other timing '
                   'rules were replaced by short markers '
                   '("[due time removed]", "[time note withheld]", "[timing rule removed]" and others; '
                   + ', '.join(f'{k}: {v}' for k, v in due.items()) + ').')
    if pp.get('timing:log_clause'):
        out.append('A clause of the run\'s log that restates a timing rule of the runner instructions was removed, with the '
                   f'punctuation before it ({pp["timing:log_clause"]} place(s)).')
    msm = pp.get('milestone:ms_marker', 0) + pp.get('milestone_sentences_removed', 0)
    if msm:
        out.append('Passages that restate what a milestone of the runner instructions consists of were replaced by '
                   f'"[milestone description removed]" ({msm} place(s)).')
    if pp.get('milestone:ms_drop'):
        out.append('In the copies of two lines of the first run\'s log.md, the passages that restate what a milestone of the runner '
                   'instructions consists of were deleted, as in the log.md of the first PC-6437 submission '
                   f'({pp["milestone:ms_drop"]} place(s)).')
    if addr_n(pp):
        out.append(addr(pp))
    return out


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    allinfo = {}

    def main_notes(pp, n_agent, t_first, t_last):
        yield ('This is the session of the main agent of the follow-up run PC-006437-s2, the whole run: from its first event '
               f'({t_first}) to its last event ({t_last}); the run started at {START} and ended at {END}. The run was '
               'given the first run\'s folder (as `prior/`); the first run\'s record is in the trace of the first PC-6437 '
               f'submission. The runner prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} '
               'characters) is not included as a record. The output of the command with which the agent read the note that '
               'came with its runner prompt (part of the runner instructions) is replaced by a marker '
               f'({pp.get("coord_chars_removed", 0):,} characters in the message and its echo). In each of the '
               f'{pp["summaries"]} compaction summaries the bodies of section 1 (which restates the runner prompt), section 6 '
               '(which quotes it) and section 7 (pending tasks, which restate it) are replaced by markers '
               f'({pp["sec1_chars_removed"] + pp["sec6_chars_removed"] + pp["sec7_chars_removed"]:,} characters); the rest of '
               'the summaries (the run\'s own account of its work, its claim and its state) is kept.')
        yield from marker_notes(pp)
        yield (f'The {n_agent} subagents that the main agent launched (its referees, same model, each with a fresh context) are '
               'converted separately, in subagents/ of this folder; their prompts and final reports are also part of this '
               'session as tool calls and results.')

    def sub_notes(pp, n_agent, t_first, t_last, aid=None, lab=None):
        yield (f'This is the session of one subagent of the follow-up run PC-006437-s2, the referee that wrote '
               f'reviews/{lab}.md (agent id {aid}), from its brief (written by the main agent) to its last event; the main '
               'session is ../../session.jsonl.gz.')
        yield from marker_notes(pp)

    allinfo['main'] = build(f'{TWF}/main.redacted.jsonl.gz', f'{TB}/work_main', OUT, main_notes, 'main')
    assert allinfo['main']['subagent_calls'] == len(SUB), allinfo['main']['subagent_calls']
    for aid, lab in SUB.items():
        src = f'{TWF}/subagents/agent-{aid}.redacted.jsonl.gz'
        assert report_written(src, lab), (aid, lab)
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{OUT}/subagents/{lab}-{aid}',
                             lambda pp, n, t1, t2, aid=aid, lab=lab: sub_notes(pp, n, t1, t2, aid, lab), aid)
        allinfo[lab]['agent_id'] = aid
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
