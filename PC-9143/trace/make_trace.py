#!/usr/bin/env python3
"""Build trace_build/trace_ship/ (pc-trace/1) from the redacted Claude Code session files of the PC-9143 run (one run, the
whole run, no resume, no cut): the main agent (session.jsonl.gz) and its 53 subagents, the referees of the run
(subagents/<report>-<agent id>/session.jsonl.gz, <report> = the name of the report in the run's reviews/ folder that the
subagent wrote).

  python3 -I make_trace.py

Sources (read only): publish/PC-009143/_internal/trace_withheld/ (main.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz),
redacted automatically before we received them. Procedure as in the PC-6437 and PC-2878 packages:
  0. pre_prep.py: the runner prompt, its copies and restatements, the Stop-hook texts, the lines of the run's memory notes
     that restate the runner's rules and the lines of its memory index, the runner's process command line, rule clauses
     of the referee briefs, milestone descriptions, due times, the time remaining and other timing rules, the restated
     stretch goal, pieces and quotations of the runner instructions, and author addresses are replaced by markers (see
     pre_prep.py; the word windows and the other texts are given to it as sha256 only, in files of our working folder that
     are not included); sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-6437 and PC-2878 packages);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is kept in the work folder (for the pointers and the checks), the shipped folder has only
     the gzipped file (its plain sha256 is recorded).
Writes only inside review/draft_scratch/PC-009143/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))                                          # publish/PC-009143/_internal/tools/trace
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T)))))   # the project folder
TB = f'{BASE}/review/draft_scratch/PC-009143/trace_build'
TW = f'{BASE}/publish/PC-009143/_internal/trace_withheld'
OUT = f'{TB}/trace_ship'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
W9 = f'{T}/prompt_w9.json'
RULES = f'{T}/prompt_rules.json'
# subagent id -> the report in the run's reviews/ folder that the subagent wrote (Write tool, or a shell or Python command)
SUB = {'a451023210dd9543b': 'R1_dynamics', 'a652817e8e6c6591d': 'R2_reduction', 'a2427872c72f27f64': 'R3_counting',
       'aa9de461c62275233': 'R4_ends', 'adbc4c6941a046175': 'R5_attributions', 'aabc6076e9c4c366e': 'R6_changed_steps',
       'ad6fd9ebfd26a92f9': 'R7_whole_chain', 'ad3b91f840f46c565': 'R8_conic_ends', 'a79fbed1273cc0c31': 'R9_proposition7',
       'a9de9f19d446188b1': 'R10_final_text', 'aa85ff647c90276a0': 'R11_lemma84_claims',
       'a5869b01ce6346a8a': 'R12_last_changes', 'ad7a79a2563a11b6f': 'R13_prop8', 'afa13f76df84ae8e5': 'R14_final',
       'ad5fdd6032e6044dc': 'R15_class', 'acf9f35d5608af908': 'R16_front_matter', 'aad0ae9de8e051c50': 'R17_appendixB',
       'a0615931d4f4f3879': 'R18_appendixC', 'a48b9912b24f7d08c': 'R19_appendixB_v2', 'a0467f0e6388dc2e9': 'R20_appendixC_v2',
       'a941dfa34b14f8655': 'R21_complete_final', 'af47406e03dcc60ad': 'R22_changes_after_R21',
       'ae94e7952226e18f7': 'R23_NSZ11_audit', 'a5565f716ae5a71bc': 'R24_lemma22', 'a351431c374cb7572': 'R25_draft19_changes',
       'aeeb80a5480dc7a16': 'R26_theorem1_complete', 'a11ae845f7ac71f1e': 'R27_draft20_changes',
       'af624af75ab3363e3': 'R28_draft21_changes', 'a5f726e21ab3dcc0c': 'R29_theorem6', 'aa75a199612136565': 'R30_changes',
       'a68a62d32e37c6773': 'R31_changes', 'ab7dd136d967c99c8': 'R32_front_matter', 'a728eb9cf42d17c9e': 'R33_theorem1_final',
       'ab74e961d9572bc9b': 'R34_draft27_changes', 'af882d8ac396bfd13': 'R35_appendixC_final',
       'a5bbf621e534a3611': 'R36_ends_final', 'a2000bf403976a969': 'R37_theorem6_final', 'ab4824b62847df591': 'R38_assembly',
       'a9f91933dc8ccd79a': 'R39_appendixD', 'ab6e654924f179548': 'R40_appendixD_final',
       'a29708eecd1af0325': 'R41_draft32_files', 'a148c611dcbd66c5c': 'R42_route_theorem1',
       'a543c651c42f4f10d': 'R43_D9_second_reading', 'a197e08c785af409d': 'R44_draft34_changes',
       'ad7294ebd3055ffdb': 'R45_draft35_final', 'ac1ba0956176020de': 'R46_final_short_version',
       'aa69c416542c759cb': 'R47_draft36_final', 'aa058d88b91c6f230': 'R48_final_manuscript',
       'acad969de4e224e14': 'R49_front_matter', 'a4d54f80718870d76': 'R50_quoted_facts', 'a3cc244c6fb454fdb': 'R51_changes_d38',
       'abb0e87b2e4789b4e': 'R52_last_changes', 'af19cb8ed83af920d': 'R53_final_passages'}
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
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f'{" ".join(c[:4])} ... failed:\n{r.stderr[-3000:]}')
    return r.stdout


def report_written(src, rep):
    """True if a tool call of the subagent writes reviews/<rep>.md (Write or Edit, a shell redirection or tee, or a Python
    command that names the file and writes)."""
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        d = json.loads(line)
        if d.get('type') != 'assistant':
            continue
        for b in d['message'].get('content') or []:
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                i = b.get('input') or {}
                if b.get('name') in ('Write', 'Edit') and (i.get('file_path') or '').endswith(f'reviews/{rep}.md'):
                    return True
                c = i.get('command') or ''
                if b.get('name') == 'Bash' and (re.search(r'(>\s*\S*|tee\s+(?:-a\s+)?\S*)reviews/' + re.escape(rep) + r'\.md', c)
                                                or (f'reviews/{rep}.md' in c and 'python' in c and re.search(r"open\([^)]*'w'|\.write\(", c))):
                    return True
    return False


def addr_n(pp):
    return sum(v for k, v in pp.items() if k.startswith('addr:'))


def marker_notes(pp):
    """the markers of steps 2 and 5-12 of pre_prep.py in one session file (for the omitted lines)"""
    out = []
    hc = sum(v for k, v in pp.items() if k.startswith('hook_copies_removed:'))
    if hc:
        out.append(f'Copies of the Stop-hook texts (part of the runner instructions) in status records of the session file were '
                   f'replaced by "[Stop-hook text removed (N characters)]" ({hc} place(s)).')
    if pp.get('cmdline_lines_removed'):
        out.append('Lines of process listings that show the runner\'s own process (whose command line holds the runner prompt) '
                   'were replaced by "[command line of the runner process removed: ...]" '
                   f'({pp["cmdline_lines_removed"]} line(s), {pp["cmdline_chars_removed"]:,} characters).')
    m = {k.split(':')[1]: v for k, v in pp.items() if k.startswith('memo_removed:')}
    if m:
        out.append('The run\'s memory notes (written and printed by the main agent): lines that restate rules of the runner '
                   'instructions, clauses that restate them, and the two lines of the index of the notes were replaced by '
                   f'markers ({m.get("line", 0)} lines, {m.get("clause", 0)} clauses, {m.get("index", 0)} index lines, counted in '
                   'all records of the session file, including the internal records that are dropped below).')
    if pp.get('rule_clauses_removed'):
        out.append('Clauses of the referee briefs (and of their copies) that state the rules on network use and publication were '
                   'replaced by "[rules of the run on publication and network use removed]" '
                   f'({pp["rule_clauses_removed"]} place(s)).')
    msm = pp.get('milestone_evidence_removed', 0) + pp.get('milestone:ms_marker', 0)
    if msm:
        out.append('Passages that say what a milestone of the runner instructions consisted of (the "evidence" texts of the '
                   'milestones in status.json, and a few sentences of the log and of the agent) were replaced by '
                   f'"[milestone description removed]" ({msm} place(s)); the labels M1 and M2 are kept.')
    names = {'due:deadline': 'deadlines', 'due:milestone_time': 'due times', 'due:milestone_by': 'due times',
             'due:due': 'due times', 'due:due_field': '"due" fields of status.json', 'timing:due_time': 'due times',
             'timing:due_last': 'due times', 'due:time_remaining': 'time remaining', 'due:time_left': 'time remaining',
             'timing:timing': 'other timing rules', 'timing:rule': 'other rules of the runner instructions',
             'timing:clause': 'other timing rules'}
    due = Counter()
    for k, v in pp.items():
        if k in names and v:
            due[names[k]] += v
    if due:
        out.append('Due times, the time remaining, and other timing rules and rule numbers of the runner instructions were '
                   'replaced by short markers (' + ', '.join(f'{k}: {v}' for k, v in due.items()) + ').')
    tn = sum(v for k, v in pp.items() if k.startswith('due:time_note'))
    if tn:
        out.append('Other amounts of time left, and the end of a time box or of a time budget given as a clock time, were replaced by '
                   f'"[time note withheld]" ({tn} place(s)).')
    pl = pp.get('plan:plan', 0) + pp.get('plan_lines_removed', 0) + pp.get('plan_sentences_removed', 0)
    if pl:
        out.append('Sentences of the run\'s plan.md that restate the stretch goal of the runner instructions were replaced by '
                   f'"[words of the runner instructions removed]" ({pl} place(s)).')
    w = pp.get('w9_runs_removed', 0) + pp.get('quote6_removed', 0)
    if w:
        out.append('Quotations of the runner instructions, and runs of nine or more words that copy them, were replaced by '
                   f'"[words of the runner instructions removed]" ({w} place(s): {pp.get("quote6_removed", 0)} quotation(s), '
                   f'{pp.get("w9_runs_removed", 0)} run(s) of words).')
    if addr_n(pp):
        out.append(f'The addresses of the authors in the front matter of the LaTeX sources of papers that the agents read (postal '
                   f'addresses; the e-mail addresses were already `<email>`) are replaced by "[author address removed]" '
                   f'({addr_n(pp)} places).')
    return out


def build(src, work, out, notes, key):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    main = key == 'main'
    ts = [json.loads(l).get('timestamp') or '' for l in gzip.open(src, 'rt', encoding='utf-8')]
    t_src = max(ts)
    t_src0 = min(t for t in ts if t)
    pp = json.loads(sh('python3', '-I', f'{T}/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json',
                       '--w9', W9, '--rules', RULES, '--log', f'{work}/pre_prep_removed.jsonl', *(['--main'] if main else [])))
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
    omitted = list(notes(pp, n_agent, t_src0, t_src)) + [
        CUT_NOTE.format(**c),
        f'The absolute path of the container working directory of the run was replaced by <run> in all string values '
        f'({sp["replacements"]:,} replacements in {sp["records_changed"]:,} records of the session file), before the other steps.',
        f'Dropped before conversion: {dropped:,} internal records of the session file (copies of API requests with the system '
        'prompt and tool listings, call-started copies of tool calls, routing, cost and queue records, and attachments such as '
        'environment, listings, memory and reminders); attachments of type queued_command (notifications of finished background '
        f'commands and subagents) are kept as system notes. {sys_other} status records of type system (stop-hook summaries and '
        'similar) are not converted by pc_trace.py.',
        'Redacted before conversion: keys and tokens, private paths, user and host names, IP addresses, e-mail addresses and '
        'file-system names were replaced; encrypted thinking signatures and binary attachments (images, PDF pages) were omitted. '
        f'Of the {n_think} reasoning blocks of the session file, {n_think - n_think_text} are stored without text and do not '
        f'appear; the other {n_think_text} are included.']
    args = ['python3', '-I', PCT, 'convert', f'{work}/prep.jsonl', '-o', out,
            '--problem', 'PC-9143', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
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
            'events': len(ev), 't_first': ev[0]['t'], 't_last': ev[-1]['t'], 't_first_source_record': t_src0,
            't_last_source_record': t_src, 'types': dict(Counter(e['type'] for e in ev)),
            'tools': dict(Counter(e.get('tool') for e in ev if e['type'] == 'tool_call')),
            'roles_types': {f'{a}/{b}': n for (a, b), n in sorted(Counter((e['role'], e['type']) for e in ev).items())},
            'placeholders': {k: text.count(k) for k in ('<email>', '<ip>', '<fs>', '<path>', '<user>', '<host>', '<REDACTED>',
                                                        '<omitted>', '[removed: email]', '[removed: token]', '/home/[removed]',
                                                        '/' + 'workspace', '/' + 'fsx')},
            'subagent_calls': n_agent, 'thinking_blocks': n_think, 'thinking_blocks_with_text': n_think_text,
            'convert': conv.strip(), 'check': chk.strip(), 'pre_prep': pp, 'sub_paths': sp, 'prep': pc, 'filter': fc}
    info['email_like'] = sorted(set(EMAIL.findall(text)))
    info['email_group'] = EMAIL_GROUP.findall(text)
    assert not info['email_like'] and not info['email_group'], (info['email_like'], info['email_group'])
    assert not info['placeholders']['/' + 'workspace'] and not info['placeholders']['/' + 'fsx']
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def main_notes(pp, n_agent, t0, t1):
    yield ('This is the session of the main agent of the run, the whole run, from its first record '
           f'({t0[:19]}Z) to its last record ({t1[:19]}Z); the run ended by itself (exit code 0), it was not resumed and '
           f'not cut. The runner prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} characters) '
           'is not included as a record. In each of the '
           f'{pp.get("hook_messages_replaced:focus", 0) + pp.get("hook_messages_replaced:idle", 0)} messages of the runner\'s '
           'Stop hook (when the agent tried to end its turn) the time remaining and the fixed text of the runner are replaced '
           f'by a marker ({pp["hook_message_chars_removed"]:,} characters). In each of the {pp["summaries"]} compaction '
           'summaries the body of section 1 (which restates the runner prompt and quotes its rules, together with the public '
           f'problem statement; {pp["sec1_chars_removed"]:,} characters in all), of section 6 (which lists and quotes the '
           f'user messages, that is, the runner prompt and the Stop-hook messages; {pp["sec6_chars_removed"]:,} characters in '
           'all), of section 7 (the lists of pending tasks, which mix the next steps with restatements of the rules, '
           f'milestones and due times of the runner prompt; {pp["sec7_chars_removed"]:,} characters in all) and of section 9 '
           f'(the next step, which quotes the latest user messages; {pp["sec9_chars_removed"]:,} characters in all) is '
           'replaced by a marker; the rest of the summaries (the run\'s own account of its work, its claim and its state) is '
           'kept. The agent reads the public task.md in its first tool calls. Four tool outputs in which the agent printed '
           f'parts of its own session file, which contain the runner prompt, are replaced by markers ({pp["self_chars_removed"]:,} '
           'characters in the messages and their echoes).')
    yield from marker_notes(pp)
    yield (f'The {n_agent} subagents that the main agent launched (its referees, same model, each with a fresh context) are '
           'converted separately, in subagents/ of this folder; their prompts and final reports are also part of this '
           'session as tool calls and results.')


def sub_notes(pp, n_agent, t0, t1, aid=None, lab=None):
    yield (f'This is the session of one subagent of the run, the referee that wrote reviews/{lab}.md of the run (agent id '
           f'{aid}), from its brief (written by the main agent) to its last event; the main session is ../../session.jsonl.gz. '
           'At its start Claude Code showed the subagent the two lines of the index of the main agent\'s memory notes; that '
           'record (an attachment) is dropped below, as in the main session.')
    yield from marker_notes(pp)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    allinfo = {'main': build(f'{TW}/main.redacted.jsonl.gz', f'{TB}/work_main', OUT, main_notes, 'main')}
    assert allinfo['main']['subagent_calls'] == len(SUB), allinfo['main']['subagent_calls']
    have = {os.path.basename(p)[len('agent-'):-len('.redacted.jsonl.gz')] for p in os.listdir(f'{TW}/subagents')}
    assert have == set(SUB), have ^ set(SUB)
    for aid, lab in SUB.items():
        src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
        assert report_written(src, lab), (aid, lab)
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{OUT}/subagents/{lab}-{aid}',
                             lambda pp, n, t0, t1, aid=aid, lab=lab: sub_notes(pp, n, t0, t1, aid, lab), aid)
        allinfo[lab]['agent_id'] = aid
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
