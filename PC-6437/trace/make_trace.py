#!/usr/bin/env python3
"""Build trace_build/trace_ship/ (pc-trace/1) from the redacted Claude Code session files of the two PC-6437 runs:
- the first run (from its start to its stop): the main agent (session.jsonl.gz) and its 40
  subagents, the referees of the run (subagents/<report>-<agent id>/session.jsonl.gz, <report> = the name of the report in
  the run's reviews/ folder that the subagent wrote or was to write);
- the follow-up run, which was given the first run's folder (cut by us while it was still going): followup/session.jsonl.gz and its 2 subagents in followup/subagents/.

  python3 -I make_trace.py

Sources (read only): publish/PC-006437/_internal/trace_withheld_prior_full/ and trace_withheld_s2/ (session.redacted.jsonl.gz
and subagents/*.redacted.jsonl.gz), redacted automatically before we received them. Procedure as in the earlier PC-6437
package and the PC-4321, PC-2878, PC-4690, PC-16147 and PC-7363 packages:
  0. pre_prep.py: the runner prompts, their copies and restatements, the note given to the follow-up run with its prompt,
     the focus notes of the stop hook, pieces and quotations of the runner instructions, rule sentences of the referee
     briefs, due times, deadlines and other timing rules, passages that restate what a milestone of the runner
     instructions consists of, the target and fallback restated in the follow-up run's plan, and author
     addresses are replaced by markers (see pre_prep.py; the word windows are given to it as sha256 only, in files of our
     working folder that are not included); sub_paths.py: the container working directory path -> <run> in all string
     values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-13306, PC-4321 and PC-2878 packages);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is kept in the work folder (for the pointers and the checks), the shipped folder has only
     the gzipped file (its plain sha256 is recorded).
Writes only inside review/draft_scratch/PC-006437/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))                                 # publish/PC-006437/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))   # the project folder
TB = f'{BASE}/review/draft_scratch/PC-006437/trace_build'
TWP = f'{BASE}/publish/PC-006437/_internal/trace_withheld_prior_full'
TWF = f'{BASE}/publish/PC-006437/_internal/trace_withheld_s2'
OUT = f'{TB}/trace_ship'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
CUT = {'prior': '2027-01-01T05:29:09Z', 'followup': '2027-01-01T09:33:11Z'}   # every source record is earlier
W9 = {'prior': f'{T}/prompt_w9_prior.json', 'followup': f'{T}/prompt_w9_s2.json'}
RULES = f'{T}/prompt_rules.json'
# subagent id -> the report in the run's reviews/ folder (the report that the subagent wrote with a Write or Bash tool call;
# for a644a99d102e8f8b9 and a823c9222e287ef5b the main agent saved the subagent's final message as the report)
SUB = {'af338148cdcd38cbb': 'review1_rigidity', 'a01015eb6e998af88': 'review2_contact_case',
       'ad32967817b318f32': 'review3_full_text', 'a8f143cad41730315': 'review4_overlap_class',
       'ae9e12d56f1e778cf': 'review5_complete_text', 'a5cf65a0e798a6e3c': 'review6_theorem2_and_section4',
       'a925b3d8adbd5bf39': 'review7_caseA', 'aadb7c99c60ed371f': 'review8_theorem4',
       'adabb0df1e103126c': 'review9_theorem2_changes', 'a66d5bc7a8b663ebb': 'review10_latest_changes',
       'ae6566f247fb2aa6e': 'review11_theorem5', 'a43ae0876af6a6804': 'review12_weaker_A',
       'a2999ca72b836a05b': 'review13_theorem5_area', 'aad564c3e15154739': 'review14_theorem6',
       'ad95fa075ac7ce64a': 'review15_theorem6_new', 'a9aafbd4f9d5db47b': 'review16_handles',
       'ae5a3ff6566c85953': 'review17_sections0-2', 'a76ab7c4de09b8d9a': 'review18_sections3-5',
       'acc4a0a610883c7b6': 'review19_small_overlap_4.12', 'a6b0802b23b428eed': 'review20_small_overlap_4.13',
       'a5efd416afade5cb9': 'review21_theorem7_complete', 'a2ac910fb59a5cd75': 'review22_claims_and_changes',
       'a6fee6408a7973840': 'review23_theorem6_handles', 'a1e04a5b36e39d7e3': 'review24_theorem6_v2',
       'ae6cae4304c1e864d': 'review25a_chimney_case_a', 'a7cdc9017596f4223': 'review25b_exit_case_b',
       'a02abd8ce34db77e3': 'review26_consistency_theorem8', 'add318e440e80ddec': 'review27a_thin_layer',
       'a735dd799b6a602e2': 'review27b_compactness', 'a644a99d102e8f8b9': 'review27c_sources',
       'a37773c1bc34f35d4': 'review28a_theorem9_complete', 'a823c9222e287ef5b': 'review28b_consistency',
       'acfaceebee2c7062b': 'review29a_theorem10', 'a2beab2310e1b28da': 'review29b_theorem10',
       'ab415281a0ed56181': 'review30a_sections0-3', 'a62078de2289fd37b': 'review31a_complete',
       'a8ce16739c3704181': 'review31b_complete', 'a378160daef9c576d': 'review32_changes_and_claims',
       'a02efae16913ef45a': 'review33a_strict_theorem2', 'a675e350a365cd85b': 'review33b_strict_theorem3'}
SAVED_BY_MAIN = {'a644a99d102e8f8b9', 'a823c9222e287ef5b'}
NOT_FINISHED = {'a02efae16913ef45a', 'a675e350a365cd85b'}   # stopped with the run before they wrote
SUB_F = {'afcc8810eb13c4c1d': 'review_R1_theorem2', 'a52f6a2db8a28bea7': 'review_R2_theorem3'}   # the follow-up run's referees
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
                if b.get('name') == 'Bash' and re.search(r'(>\s*\S*|tee\s+\S*)reviews/' + re.escape(rep) + r'\.md',
                                                          i.get('command') or ''):
                    return True
    return False


def build(src, work, out, problem_notes, key, record):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    main = key == 'main'
    t_src = max(json.loads(l).get('timestamp') or '' for l in gzip.open(src, 'rt', encoding='utf-8'))
    assert t_src < CUT[record], (key, t_src)
    pp = json.loads(sh('python3', '-I', f'{T}/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json',
                       '--record', record, '--w9', W9[record], '--rules', RULES, '--log', f'{work}/pre_prep_removed.jsonl', *(['--main'] if main else [])))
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
            '--problem', 'PC-6437', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
    for o in omitted:
        args += ['--omitted', o]
    conv = sh(*args)
    chk = sh('python3', '-I', PCT, 'check', out)
    assert chk.strip().splitlines()[-1].startswith('OK'), chk
    p = f'{out}/session.jsonl'
    shutil.copy(p, f'{work}/session.plain.jsonl')            # kept in the work folder for the pointers and the checks
    with open(p + '.gz', 'wb') as g:
        subprocess.run(['gzip', '-n', '-9', '-c', p], check=True, stdout=g)
    ev = [json.loads(l) for l in open(p, encoding='utf-8')]
    text = open(p, encoding='utf-8').read()
    info = {'bytes': os.path.getsize(p), 'sha256': sha(p), 'bytes_gz': os.path.getsize(p + '.gz'), 'sha256_gz': sha(p + '.gz'),
            'events': len(ev), 't_first': ev[0]['t'], 't_last': ev[-1]['t'], 't_last_source_record': t_src,
            'types': dict(Counter(e['type'] for e in ev)),
            'tools': dict(Counter(e.get('tool') for e in ev if e['type'] == 'tool_call')),
            'roles_types': {f'{a}/{b}': n for (a, b), n in sorted(Counter((e['role'], e['type']) for e in ev).items())},
            'placeholders': {k: text.count(k) for k in ('<email>', '<ip>', '<fs>', '<path>', '<user>', '<host>', '<REDACTED>',
                                                        '<omitted>', '[removed: email]', '[removed: token]', '/home/[removed]',
                                                        '/' + 'workspace', '/' + 'fsx')},
            'record': record, 'subagent_calls': n_agent, 'thinking_blocks': n_think, 'thinking_blocks_with_text': n_think_text,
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
        out.append('Lines of the run\'s plan.md and of its compaction summary that restate the runner instructions were '
                   f'replaced by "[words of the runner instructions removed]" ({pl} line(s)).')
    names = {'due:deadline': 'deadlines', 'due:milestone_time': 'due times', 'due:milestone_by': 'due times',
             'due:due': 'due times', 'due:refresh': 'due times', 'due:due_field': '"due" fields of status.json', 'timing:due_time': 'due times',
             'timing:due_last': 'due times', 'timing:timing': 'other timing rules', 'timing:rule': 'other timing rules',
             'timing:clause': 'other timing rules'}
    due = Counter()
    for k, v in pp.items():
        if k in names and v:
            due[names[k]] += v
    if due:
        out.append('Due times, deadlines and other timing rules of the runner instructions were replaced by short markers ('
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
                   'instructions consists of were deleted, as in the log.md of the submission '
                   f'({pp["milestone:ms_drop"]} place(s)).')
    if addr_n(pp):
        out.append(addr(pp))
    return out


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    allinfo = {}

    def prior_notes(pp, n_agent):
        yield ('This is the session of the main agent of the first run, from its first record (2026-12-30T10:08:54Z) to its last record '
               '(2027-01-01T05:29:08Z): the run was stopped at 05:29 UTC so that a follow-up run could continue it (the '
               'follow-up record is in followup/). The runner '
               f'prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} characters) is not included as a '
               'record. The message of the runner that resumed the session after an infrastructure error (an API call failed) '
               f'at {pp["resume_records"][0][:19]}Z is replaced by a marker. In each of the {pp["summaries"]} compaction summaries '
               'the body of section 1 (which restates the runner prompt and quotes its rules, together with the public problem '
               f'statement; {pp["sec1_chars_removed"]:,} characters in all), of section 6 (which lists and quotes the user '
               f'messages, that is, the messages of the runner; {pp["sec6_chars_removed"]:,} characters in all) and of section 7 '
               '(the lists of pending tasks, which mix the next steps with restatements of the rules and milestones of the '
               f'runner prompt; {pp["sec7_chars_removed"]:,} characters in all) is replaced by a marker; the rest of the summaries '
               '(the run\'s own account of its work, its claim and its state) is kept. The agent reads the public task.md in its '
               'first tool calls. Two tool outputs in which the agent printed parts of its own '
               f'session file, which contain pieces of the runner prompt, are replaced by markers ({pp["self_chars_removed"]:,} '
               'characters).')
        yield from marker_notes(pp)
        yield (f'The {n_agent} subagents that the main agent launched (its referees, same model, each with a fresh context) are '
               'converted separately, in subagents/ of this folder; their prompts and final reports are also part of this '
               'session as tool calls and results.')

    def followup_notes(pp, n_agent):
        yield ('This is the session of the main agent of the follow-up run, from its first record (2027-01-01T05:32:09Z) to its last '
               'record before the cut made by us at 2027-01-01T09:33:11Z: the follow-up run was still going when this record was '
               'cut (09:33 UTC); it covers the review of Theorems 2 and 3, the minor fixes and the comparison with #16152. The '
               'run was given the first run\'s folder (as `prior/`). The runner prompt (the first user message of the session '
               f'file, {pp["runner_prompt_chars"]:,} characters) is not included as a record. The output of the command with '
               'which the agent read the note that came with its runner prompt (part of the runner instructions) is replaced by '
               f'a marker ({pp.get("coord_chars_removed", 0):,} characters in the message and its echo). In the compaction '
               'summary the bodies of section 1 (which restates the runner prompt), section 6 (which quotes it) and section 7 '
               '(pending tasks, which restate it) are replaced by markers '
               f'({pp["sec1_chars_removed"] + pp["sec6_chars_removed"] + pp["sec7_chars_removed"]:,} characters).')
        yield from marker_notes(pp)
        yield (f'The {n_agent} subagents that the main agent launched (its referees, same model, each with a fresh context) are '
               'converted separately, in subagents/ of this folder.')

    def sub_notes_for(rec):
        def sub_notes(pp, n_agent, aid=None, lab=None):
            if rec == 'prior':
                how = ('whose final message the main agent saved as' if aid in SAVED_BY_MAIN else
                       'that was to write' if aid in NOT_FINISHED else 'that wrote')
                yield (f'This is the session of one subagent of the first run, the referee {how} reviews/{lab}.md of the run (agent id '
                       f'{aid}), from its brief (written by the main agent) to its last event'
                       + (' (it was stopped with the run at 05:29 UTC before it had finished)' if aid in NOT_FINISHED else '')
                       + '; the main session is ../../session.jsonl.gz.')
            else:
                yield (f'This is the session of one subagent of the follow-up run, the referee that wrote reviews/{lab}.md (agent '
                       f'id {aid}), from its brief (written by the main agent) to its last event; the main session is '
                       '../../session.jsonl.gz.')
            yield from marker_notes(pp)
        return sub_notes

    allinfo['main'] = build(f'{TWP}/session.redacted.jsonl.gz', f'{TB}/work_main', OUT, prior_notes, 'main', 'prior')
    assert allinfo['main']['subagent_calls'] == len(SUB), allinfo['main']['subagent_calls']
    for aid, lab in SUB.items():
        src = f'{TWP}/subagents/agent-{aid}.redacted.jsonl.gz'
        assert report_written(src, lab) == (aid not in SAVED_BY_MAIN | NOT_FINISHED), (aid, lab)
        sn = sub_notes_for('prior')
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{OUT}/subagents/{lab}-{aid}',
                             lambda pp, n, aid=aid, lab=lab: sn(pp, n, aid, lab), aid, 'prior')
        allinfo[lab]['agent_id'] = aid
    allinfo['followup:main'] = build(f'{TWF}/session.redacted.jsonl.gz', f'{TB}/work_followup_main', f'{OUT}/followup',
                                     followup_notes, 'main', 'followup')
    assert allinfo['followup:main']['subagent_calls'] == len(SUB_F)
    for aid, lab in SUB_F.items():
        src = f'{TWF}/subagents/agent-{aid}.redacted.jsonl.gz'
        assert report_written(src, lab), (aid, lab)
        sn = sub_notes_for('followup')
        allinfo['followup:' + lab] = build(src, f'{TB}/work_followup_{lab}', f'{OUT}/followup/subagents/{lab}-{aid}',
                                           lambda pp, n, aid=aid, lab=lab: sn(pp, n, aid, lab), aid, 'followup')
        allinfo['followup:' + lab]['agent_id'] = aid
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
