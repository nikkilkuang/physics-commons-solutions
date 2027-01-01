#!/usr/bin/env python3
"""Build trace_build/trace_ship/ (pc-trace/1) from the redacted Claude Code session files of the PC-4690 v3 run, the
complete record to the end of the run: the main agent (session.jsonl.gz) and its 19 subagents, the referees of the run
(subagents/<report>-<agent id>/session.jsonl.gz, <report> = the name of the report in the run's reviews/ folder that the
subagent wrote). The part of the main record up to the cut of the first PC-4690 submission and its two referees are also
in the trace of that submission.

  python3 -I -B make_trace.py

Source (read only): publish/PC-004690-E/_internal/trace_withheld_ext/ (session.redacted.jsonl.gz and
subagents/*.redacted.jsonl.gz), redacted automatically before we received them. Procedure as in the first PC-4690 package
and the PC-6437 packages:
  0. pre_prep.py: the runner prompt (kept as a record whose text is a marker), the note from us that the run read in its
     folder prior/, the sections of the compaction summaries that restate the runner prompt or the brief of a subagent,
     the focus note of the stop hook, pieces, quotations and restatements of the runner instructions, rule sentences of the
     referee briefs, due times, deadlines, time remaining and other timing rules, passages that restate what a milestone
     consists of, process command lines of the runner and author addresses are replaced by markers (see pre_prep.py; the
     word windows and phrases are given to it as sha256 only, in files of our working folder that are not included);
     sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the first PC-4690 package);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl); the times of the first and last event in the
     notes are taken from a first conversion;
  4. gzip -n -9; the plain file is kept in the work folder (for the pointers and the checks), the shipped folder has only
     the gzipped file (its plain sha256 is recorded).
Writes only inside review/draft_scratch/PC-004690-E/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))                                 # publish/PC-004690-E/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))   # the project folder
TB = f'{BASE}/review/draft_scratch/PC-004690-E/trace_build'
TWF = f'{BASE}/publish/PC-004690-E/_internal/trace_withheld_ext'
OUT = f'{TB}/trace_ship'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
LABEL = ('complete record of the run (it ended 2027-01-01 20:00 UTC); the part up to 2026-12-31 22:14 UTC is also in '
         '#17213\'s materials')
W9 = f'{T}/prompt_w9.json'
RULES = f'{T}/prompt_rules.json'
PY = ('python3', '-I', '-B')
# subagent id -> the report in the run's reviews/ folder that the subagent wrote (Write or Bash tool call)
SUB = {'af506a9253b63df50': 'review1_analysis', 'a47e7078c35a8f0f7': 'review1_computer',
       'aceedce9b49cabf0a': 'review2_tail', 'aeede375ff2e69d1b': 'review2_structure', 'a923b6cd4430ce1f6': 'review2_curve',
       'ab61e3333beb4a1ac': 'review3_final', 'adaec5d15618af05f': 'review3_citations',
       'a92b5edb85c86460f': 'review4_changes', 'a210457468b8c757d': 'review5_literature',
       'a972fb8aa1738115d': 'review5_second_program', 'ae223af9ce12138b2': 'review6_slope_large',
       'ab4817b92c99bf02c': 'review6_slope_moderate', 'aa7709b4db574350f': 'review7_tail',
       'a92ffbf873c69ede4': 'review7_cells', 'a322bbca9532fcd9e': 'review8_supplement',
       'ae1e1c86ba3ffaa3a': 'review9_last_check', 'a3b23f092a6994985': 'review10_second_slope',
       'a2d226fbbfceadfb1': 'review11_additions', 'a95390128f0f8de9d': 'review12_without_arb'}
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


def build(src, work, out, problem_notes, key):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    main = key == 'main'
    t_src = max(json.loads(l).get('timestamp') or '' for l in gzip.open(src, 'rt', encoding='utf-8'))
    pp = json.loads(sh(*PY, f'{T}/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json',
                       '--w9', W9, '--rules', RULES, '--log', f'{work}/pre_prep_removed.jsonl', *(['--main'] if main else [])))
    src = f'{work}/src_fixed.jsonl.gz'
    sp = json.loads(sh(*PY, f'{T}/sub_paths.py', src, f'{work}/src_paths.jsonl.gz', f'{work}/sub_paths_counts.json'))
    src = f'{work}/src_paths.jsonl.gz'
    pc = json.loads(sh(*PY, f'{BASE}/runner/pctrace_prep.py', src, f'{work}/prep.jsonl', '--main-only',
                       '--max-output-chars', '1000', '--max-table-chars', '400', '--max-input-chars', '2000'))
    sh(*PY, f'{T}/trace_filter.py', f'{work}/prep.jsonl', f'{work}/prep_filtered.jsonl', f'{work}/filter_counts.json')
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
        args = [*PY, PCT, 'convert', f'{work}/prep.jsonl', '-o', o_dir,
                '--problem', 'PC-4690', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
        for o in omitted:
            args += ['--omitted', o]
        return sh(*args)
    first = f'{work}/pass1'   # a first conversion gives the times of the first and last event for the notes
    shutil.rmtree(first, ignore_errors=True)
    convert(first, omitted_notes('?', '?'))
    ev1 = [json.loads(l) for l in open(f'{first}/session.jsonl', encoding='utf-8')]
    shutil.rmtree(first)
    conv = convert(out, omitted_notes(ev1[0]['t'], ev1[-1]['t']))
    chk = sh(*PY, PCT, 'check', out)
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
            'subagent_calls': n_agent, 'thinking_blocks': n_think, 'thinking_blocks_with_text': n_think_text,
            'convert': conv.strip(), 'check': chk.strip(), 'pre_prep': pp, 'sub_paths': sp, 'prep': pc, 'filter': fc}
    info['email_like'] = sorted(set(EMAIL.findall(text)))   # reported, not edited (the source is as redacted)
    info['email_group'] = EMAIL_GROUP.findall(text)
    assert not info['placeholders']['/' + 'workspace'] and not info['placeholders']['/' + 'fsx']
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def addr_n(pp):
    return sum(v for k, v in pp.items() if k.startswith('addr:'))


def marker_notes(pp):
    """the markers of steps 3 and 5-11 of pre_prep.py in one session file (for the omitted lines)"""
    out = []
    if pp.get('focus_notes_removed'):
        out.append(f'The focus note of the stop hook (part of the runner instructions) was replaced by a marker in '
                   f'{pp["focus_notes_removed"]} place(s); the generic text of the hook is kept.')
    r = pp.get('rule_sentences_removed', 0) + pp.get('rule_lines_removed', 0)
    if r:
        out.append('Sentences of the referee briefs (and of their copies) that restate the runner\'s rules on publication, '
                   'network use, environment variables and timestamps were replaced by "[restatement of rules of the runner '
                   f'instructions removed]" ({r} place(s)).')
    w = pp.get('w9_runs_removed', 0) + pp.get('quote6_removed', 0)
    if w:
        out.append('Quotations of the runner instructions, and runs of nine or more words that copy them, were replaced by '
                   f'"[words of the runner instructions removed]" ({w} place(s): {pp.get("quote6_removed", 0)} quotations, '
                   f'{pp.get("w9_runs_removed", 0)} run(s) of words).')
    if pp.get('w6t_runs_removed'):
        out.append('Runs of words that restate the target section of the runner instructions (six or more words in a row) '
                   f'were replaced by "[restatement of the target of the runner instructions removed]" '
                   f'({pp["w6t_runs_removed"]} place(s)).')
    names = {'due:deadline': 'deadlines', 'due:time_deadline': 'deadlines', 'timing:deadline': 'deadlines',
             'due:milestone_time': 'due times', 'due:milestone_by': 'due times', 'due:due': 'due times',
             'due:refresh': 'due times', 'timing:due_time': 'due times', 'timing:due_last': 'due times',
             'due:due_field': '"due" fields of status.json',
             'due:time_remaining': 'time remaining', 'due:time_left': 'time remaining', 'timing:time_left': 'time remaining',
             'timing:timing': 'other timing rules', 'timing:clause': 'other timing rules'}
    due = Counter()
    for k, v in pp.items():
        if k in names and v:
            due[names[k]] += v
    if due:
        out.append('Due times, deadlines, the time remaining and other timing rules of the runner instructions were replaced '
                   'by short markers (' + ', '.join(f'{k}: {v}' for k, v in due.items()) + ').')
    if pp.get('timing:rule'):
        out.append('Short restatements of other rules of the runner instructions (on citing, timestamps and the sites '
                   f'allowed) were replaced by "[rule of the runner instructions removed]" ({pp["timing:rule"]} place(s)).')
    msm = pp.get('milestone:ms_marker', 0) + pp.get('milestone_sentences_removed', 0)
    if msm:
        out.append('Passages that restate what a milestone of the runner instructions consists of were replaced by '
                   f'"[milestone description removed]" ({msm} place(s)).')
    if pp.get('cmdline_lines_removed'):
        out.append('Lines of process listings that show the command line of the runner process were replaced by a marker '
                   f'({pp["cmdline_lines_removed"]} line(s)).')
    if addr_n(pp):
        out.append('The addresses of the authors in the front matter of the LaTeX sources of papers that the agents read are '
                   f'replaced by "[author address removed]" ({addr_n(pp)} places).')
    return out


def summaries_note(pp, who):
    if not pp.get('summaries'):
        return []
    what = 'the runner prompt' if who == 'main' else 'the brief of the main agent'
    return [f'In each of the {pp["summaries"]} compaction summaries the bodies of section 1 (which restates {what}), '
            f'section 6 (which quotes the user messages) and section 7 (pending tasks, which restate {what}) are replaced by '
            f'markers ({pp["sec1_chars_removed"] + pp["sec6_chars_removed"] + pp["sec7_chars_removed"]:,} characters); the '
            'rest of the summaries (the agent\'s own account of its work and its state) is kept.']


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    allinfo = {}

    def main_notes(pp, n_agent, t_first, t_last):
        yield (f'This is the session of the main agent of the PC-4690 v3 run, from its first event ({t_first}) to its last '
               f'event ({t_last}): {LABEL}. The first user message of the session file is the runner prompt; it is kept '
               f'as a record whose text is a marker ({pp["runner_prompt_chars"]:,} characters removed). The output of the '
               'command with which the agent read prior/COORDINATOR_NOTE.md, a note from us to the run, is replaced by a '
               f'marker ({pp["note_chars_removed"]:,} characters, in the output and its echo).')
        yield from summaries_note(pp, 'main')
        yield from marker_notes(pp)
        yield (f'The {n_agent} subagents that the main agent launched (its referees, the same model as the author, each '
               'with a fresh context, and so not independent) are converted separately, in subagents/ of this folder; '
               'their prompts and final reports are also part of this session as tool calls and results.')

    def sub_notes(pp, n_agent, t_first, t_last, aid=None, lab=None):
        yield (f'This is the session of one subagent of the PC-4690 v3 run, the referee that wrote reviews/{lab}.md (agent id '
               f'{aid}; the same model as the author, with a fresh context), from its brief (written by the main agent) to '
               'its last event; the main session is ../../session.jsonl.gz.')
        yield from summaries_note(pp, 'sub')
        yield from marker_notes(pp)

    allinfo['main'] = build(f'{TWF}/session.redacted.jsonl.gz', f'{TB}/work_main', OUT, main_notes, 'main')
    assert allinfo['main']['subagent_calls'] == len(SUB), allinfo['main']['subagent_calls']
    for aid, lab in SUB.items():
        src = f'{TWF}/subagents/agent-{aid}.redacted.jsonl.gz'
        assert report_written(src, lab), (aid, lab)
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{OUT}/subagents/{lab}-{aid}',
                             lambda pp, n, t1, t2, aid=aid, lab=lab: sub_notes(pp, n, t1, t2, aid, lab), aid)
        allinfo[lab]['agent_id'] = aid
        allinfo[lab]['folder'] = f'{lab}-{aid}'
    json.dump(allinfo, open(f'{TB}/trace_build_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80],
              v['email_like'], v['email_group'])


if __name__ == '__main__':
    main()
