#!/usr/bin/env python3
"""Build review/draft_scratch/PC-006469/trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the
finished PC-6469 v2 run (one session, from its first event to the end of the run, which ended by itself; the runner did not
restart the agent): the main agent (trace/session.jsonl.gz) and each of its 15 subagents, the referees of the run
(trace/subagents/<label>-<agent id>/session.jsonl.gz; the label is the name of the report the referee writes, as it is
named in reviews/ of the materials).

  python3 -I make_trace.py

Sources (read only): publish/PC-006469/_internal/trace_withheld/session.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz,
redacted by the coordinator. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") / V2_PUBLISH_ADDENDUM_PC6469 decision 7,
adapted from the make_trace.py of the PC-7363 package (paths, labels and notes changed; no restart messages; every time in
the notes is taken from the records):
  0. pre_prep.py: the runner prompt, its copies and restatements, the runner's command line in process listings, the
     focus note of the stop hook, quotations of the runner's instructions and every remaining run of words of them are
     replaced by markers; so are sentences of the compaction summaries that restate the instructions, the plan's
     restatement of the target, restatements of rules of the instructions, printed deadlines, due times and the status
     cadence (see pre_prep.py); the windows, phrases and clock times are given to it as sha256 only (prompt_w9.json,
     internal); sub_paths.py: the container working directory path -> <run> in all string values;
  1. pctrace_prep.py (runner/pctrace_prep.py with a generic usage line) --main-only with the cut limits 1000 / 400 / 2000
     (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-7363, PC-8758, PC-4933, PC-3687, PC-4321 and PC-2878 packages);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is then removed from the shipped folder (its sha256 is recorded).
Writes only inside review/draft_scratch/PC-006469/trace_build/.
"""
import glob, gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))                                  # publish/PC-006469/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))    # the project folder
S = f'{BASE}/review/draft_scratch/PC-006469'
TB = f'{S}/trace_build'
TW = f'{BASE}/publish/PC-006469/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
W9 = f'{T}/prompt_w9.json'
# the report each referee writes: (name in the run's reviews/, label = name in the materials' reviews/ without .md). Three
# reports are renamed in the materials (labels of intermediate steps are removed from file names); the run's names of
# these three are recognised by the sha256 of the name, so that this file does not hold them.
REPORTS = ['review4a_analysis', 'review4b_numerics', 'review5a_final', 'review5b_final', 'review6a_recheck',
           'review6b_recheck', 'review7_fixes', 'review8_firstlaw', 'review9a_additions', 'review9b_analysis',
           'review9c_final', 'review9d_lastedits']
RENAMED = {'8885e6272e8013a0d2c2f42ab8068977b50127527d2ba62a28a879b35a6be0ed': 'review1',
           'c47f908a8220e8ed36acd1e7f952aa7c638a3c04d981caf21bf3c71af391022e': 'review2',
           'b313d1c6c1d59d319cfaf22a01df9c0268d0a5fb63431c7f8c0a6e0af3cd8350': 'review3'}
N_SUB = 15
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


REP = re.compile(r'reviews/(review\w+)\.md\b')
REPB = re.compile(r'(?:>\s*|tee\s+)\S*?(review\w+)\.md\b')


def label_of(name):
    if name in REPORTS:
        return name
    return RENAMED.get(hashlib.sha256(name.encode('utf-8')).hexdigest())


def reports_written(src):
    """labels of the reports reviews/<name>.md that the session writes (Write tool, or a Bash command that writes it)"""
    out = set()
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        d = json.loads(line)
        if d.get('type') != 'assistant':
            continue
        for b in d['message'].get('content') or []:
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                i = b.get('input') or {}
                if b.get('name') in ('Write', 'Edit') and REP.search(i.get('file_path') or ''):
                    out.add(REP.search(i['file_path']).group(1))
                cm = i.get('command') or ''
                if b.get('name') == 'Bash':
                    for m in REPB.finditer(cm):
                        out.add(m.group(1))
    return {label_of(n) for n in out} - {None}


def more_notes(pp):
    """Notes on the markers of pre_prep.py steps 2c, 3, 6, 8 and 9 (main session and subagents)."""
    if pp.get('summary_sentences_removed'):
        yield (f'In the kept parts of the compaction summaries, {pp["summary_sentences_removed"]} sentence(s) that restate the '
               'runner instructions (they share a run of 4 words with them that is neither in task.md nor in the run\'s own '
               'write-up, or one of a few short phrases of them) were replaced by a marker '
               f'({pp["summary_sentences_removed_chars"]:,} characters).')
    if pp.get('memo_bodies_removed') or pp.get('memory_reads_removed'):
        yield (f'The description and body of a memory note (it restates the runner instructions) were '
               f'replaced by a marker ({pp.get("memo_bodies_removed", 0)} copies, {pp.get("memo_chars_removed", 0):,} '
               f'characters), and {pp.get("memory_reads_removed", 0)} tool output(s) of commands that show it '
               'were replaced by a marker.')
    if pp.get('target_paragraphs_removed'):
        yield (f'The section of plan.md in which the run restates the target set in the runner instructions was replaced by a '
               f'marker wherever the plan is shown or written ({pp["target_paragraphs_removed"]} places, '
               f'{pp["target_chars_removed"]:,} characters); the question itself is the one of the public task.md.')
    n = pp.get('env_sentences_removed', 0)
    if n:
        yield (f'{n} line(s) or sentence(s) that note the rules of the runner for the tool environment (which sites may be '
               f'used) were replaced by a marker ({pp.get("env_sentences_removed_chars", 0):,} characters).')
    nd = pp.get('due_json_removed', 0) + pp.get('due_text_removed', 0)
    if nd or pp.get('msdue_removed') or pp.get('deadline_removed') or pp.get('cadence_text_removed'):
        yield (f'{pp.get("deadline_removed", 0)} printed deadline(s) of the run (or times relative to it) were replaced by '
               f'"[deadline removed]", {nd} due time(s) of intermediate steps and of the next status update set in the runner '
               'instructions (in status.json and in the text) by "[due time '
               f'removed]", {pp.get("msdue_removed", 0)} label(s) of intermediate steps written with their due time by a '
               f'marker, and {pp.get("cadence_text_removed", 0)} mention(s) of the status cadence set in the instructions by '
               '"[cadence removed]" (all patterns case-insensitive).')
    ntl = pp.get('time_left_hook_removed', 0) + pp.get('time_left_text_removed', 0)
    if ntl:
        yield (f'{ntl} value(s) of the time remaining were replaced by "[time remaining removed]": '
               f'{pp.get("time_left_hook_removed", 0)} in the time-remaining line of the Stop-hook messages and '
               f'{pp.get("time_left_text_removed", 0)} in the run\'s own printouts of the time left.')
    if pp.get('target_clauses_removed'):
        yield (f'{pp["target_clauses_removed"]} clause(s) in which the run restates what the target or fallback of its '
               'instructions asks for were replaced by a marker '
               f'({pp["target_clauses_removed_chars"]:,} characters).')
    if pp.get('citation_count_removed'):
        yield (f'{pp["citation_count_removed"]} passage(s) in which the run repeats a citation count that it took from its '
               'instructions, or says where that count came from, were replaced by a marker '
               f'({pp["citation_count_removed_chars"]:,} characters).')
    if pp.get('rule_phrases_removed'):
        yield (f'{pp["rule_phrases_removed"]} passage(s) in which the run restates other rules of the runner instructions (on '
               'reviews before a claim is raised, on side results, on the target) were replaced by a marker.')


def build(src, work, out, problem_notes, main):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    key = 'main' if main else os.path.basename(out).rsplit('-', 1)[1]
    pp = json.loads(sh('python3', '-I', f'{T}/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json',
                       '--w9', W9, *(['--main'] if main else [])))
    pp = json.load(open(f'{work}/pre_prep_counts.json'))
    src = f'{work}/src_fixed.jsonl.gz'
    sp = json.loads(sh('python3', '-I', f'{T}/sub_paths.py', src, f'{work}/src_paths.jsonl.gz', f'{work}/sub_paths_counts.json'))
    src = f'{work}/src_paths.jsonl.gz'
    pc = json.loads(sh('python3', '-I', f'{T}/pctrace_prep.py', src, f'{work}/prep.jsonl', '--main-only',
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
    ts = []
    for line in open(f'{work}/prep.jsonl', encoding='utf-8'):
        d = json.loads(line)
        if d.get('timestamp'):
            ts.append(d['timestamp'])
        for b in ((d.get('message') or {}).get('content') or []) if isinstance(d.get('message'), dict) else []:
            if isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('name') in ('Agent', 'Task'):
                n_agent += 1
            if isinstance(b, dict) and b.get('type') in ('thinking', 'redacted_thinking'):
                n_think += 1
                n_think_text += bool(b.get('thinking'))
    hm = lambda t: t[:16].replace('T', ' ') + ' UTC'   # from the records
    omitted = list(problem_notes(pp, n_agent, hm(min(ts)), hm(max(ts)))) + list(more_notes(pp)) + [
        CUT_NOTE.format(**c),
        f'The absolute path of the container working directory of the run was replaced by <run> in all string values '
        f'({sp["replacements"]:,} replacements in {sp["records_changed"]:,} records of the session file), before the other steps.',
        f'Dropped before conversion: {dropped:,} internal records of the session file (copies of API requests with the system '
        'prompt and tool listings, call-started copies of tool calls, routing, cost and queue records, and attachments such as '
        'environment, listings and reminders); attachments of type queued_command (notifications of finished background '
        f'commands and subagents) are kept as system notes. {sys_other} status records of type system (stop-hook summaries, '
        'notices of the tool environment and similar) are not converted by pc_trace.py; the messages themselves are kept.',
        'Redacted before conversion: keys and tokens, private paths, user and host names, IP addresses, e-mail addresses and '
        'file-system names were replaced; encrypted thinking signatures and binary attachments (images, PDF pages) were omitted. '
        f'Of the {n_think} reasoning blocks of the session file, {n_think - n_think_text} are stored without text and do not '
        f'appear; the other {n_think_text} are included.']
    args = ['python3', '-I', PCT, 'convert', f'{work}/prep.jsonl', '-o', out,
            '--problem', 'PC-6469', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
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
    info['email_like'] = sorted(set(EMAIL.findall(text)))
    info['email_group'] = EMAIL_GROUP.findall(text)
    info['rot_macro'] = text.count('\\' + 'rot{')
    # Lean terms with explicit arguments (an at sign directly before a capitalised Lean name) are not addresses
    info['email_like_lean'] = [e for e in info['email_like'] if re.match(r'^[^@]+@[A-Z][A-Za-z]*\.', e)]
    # Python decorators after a line break written as text (for example 'n@functools.lru_cache') are not addresses
    info['email_like_lean'] += [e for e in info['email_like'] if re.match(r'^[^@]+@functools\.', e)]
    assert set(info['email_like']) - set(info['email_like_lean']) <= EMAIL_OK and not info['email_group'] and not info['rot_macro'], \
        (info['email_like'], info['email_group'], info['rot_macro'])
    shutil.copy(p, f'{work}/session.plain.jsonl')   # kept in the work folder for the seq pointers of gen_docs.py
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}

    def main_notes(pp, n_agent, t0, t1):
        yield (f'The whole session of the main agent of the run is included, from its first message ({t0}) to its last '
               f'event ({t1}), when the run ended by itself; the runner did not restart the agent. The runner prompt (the '
               f'first user message of the session file, {pp["runner_prompt_chars"]:,} characters) is not included as a '
               f'record. Each of the {pp["summaries"]} compaction summaries had a section that copies the user messages of '
               'the session (the runner prompt and the Stop-hook messages); its body was replaced by a marker '
               f'({pp["summary_sec6_chars"]:,} characters in all), and so was the body of the section "Primary Request '
               f'and Intent", which restates the prompt ({pp["summary_intent_chars"]:,} characters in all). Quotations of the '
               'runner\'s instructions (passages in double quotes that contain 6 consecutive words that also occur in them but '
               f'not in the public task.md) are replaced by a marker inside the quotation marks ({pp.get("quote6_removed", 0)} '
               f'places, {pp.get("quote6_words_removed", 0):,} words; and {pp.get("quote_short_removed", 0)} quotation(s) of a short '
               'phrase of them, recognised by its sha256), and so is every remaining run of words of the instructions '
               '(9 or more consecutive words that also occur in them but not in task.md), with the quotation it stands in '
               f'({pp.get("w9_runs_removed", 0)} places, {pp.get("w9_words_removed", 0):,} words); some of these passages are '
               'the run\'s own wording that repeats the prompt\'s statement of the question. In '
               f'{len(pp["cmdline_records"])} records (process listings) the command line of the runner process, which holds the '
               f'runner\'s message, was replaced by a marker ({pp.get("cmdline_chars_removed", 0):,} characters removed). The focus '
               'note that the stop hook appends to its "Time remaining" message (a part of the runner instructions) was replaced '
               f'by a marker in each of its {pp["focus_notes_removed"]} occurrences in the session file '
               f'({len(pp["focus_user_messages"])} Stop-hook messages and the hook\'s status records); the generic text of the '
               'hook messages is kept, without the value of the time remaining. '
               f'The {n_agent} subagents that the main agent launched (its referees) are converted separately, in subagents/ of this '
               'folder; their prompts and final reports are also part of this session as tool calls and results.')
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', main_notes, True)
    assert allinfo['main']['subagent_calls'] == N_SUB, allinfo['main']['subagent_calls']
    srcs = sorted(glob.glob(f'{TW}/subagents/agent-*.redacted.jsonl.gz'))
    assert len(srcs) == N_SUB, len(srcs)
    SUB = {}
    for src in srcs:
        aid = os.path.basename(src)[len('agent-'):-len('.redacted.jsonl.gz')]
        labs = reports_written(src)
        assert len(labs) == 1, (aid, labs)
        SUB[aid] = labs.pop()
    assert sorted(SUB.values()) == sorted(REPORTS + sorted(RENAMED.values())), SUB
    # in the order in which the main agent started them
    first = {aid: next(json.loads(l)['timestamp'] for l in gzip.open(f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz', 'rt',
                                                                         encoding='utf-8') if '"timestamp"' in l) for aid in SUB}
    for aid in sorted(SUB, key=lambda a: (first[a], SUB[a])):
        lab = SUB[aid]
        src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'

        def sub_notes(pp, n_agent, t0, t1, aid=aid, lab=lab):
            yield (f'This is the session of one subagent of the run, a referee (agent id {aid}), from its brief (written by the '
                   f'main agent; {t0}) to its last event ({t1}); it writes the report reviews/{lab}.md of the materials. The '
                   'main session is ../../session.jsonl.gz.')
            if pp.get('w9_runs_removed') or pp.get('quote6_removed'):
                yield (f'{pp.get("w9_runs_removed", 0) + pp.get("quote6_removed", 0)} passage(s) with words of the runner\'s '
                       'instructions (quotations with 6, or runs of 9 or more consecutive words that also occur in them but not in the '
                       'public task.md) were replaced by a marker '
                       f'({pp.get("w9_words_removed", 0) + pp.get("quote6_words_removed", 0)} words).')
            if pp.get('summaries'):
                yield (f'The session has {pp["summaries"]} compaction summary(ies); their sections that copy the user messages and '
                       f'restate the request ("All user messages", "Primary Request and Intent") were replaced by markers '
                       f'({pp["summary_sec6_chars"] + pp["summary_intent_chars"]:,} characters).')
            if pp.get('cmdline_lines_removed'):
                yield (f'In {len(pp["cmdline_records"]) + sum(v for k, v in pp.items() if k.startswith("cmd_records_other:"))} '
                       'record(s) (process listings) the command line of the runner process, which holds the runner prompt, '
                       f'was replaced by a marker ({pp["cmdline_chars_removed"]:,} characters).')
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}', sub_notes, False)
        allinfo[lab]['agent_id'] = aid
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
