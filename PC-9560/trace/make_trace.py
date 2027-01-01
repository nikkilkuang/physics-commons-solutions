#!/usr/bin/env python3
"""Build review/draft_scratch/PC-009560/trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the
PC-9560 v2 run, which ended by itself at 2027-01-01T07:44:58Z: the main agent (trace/session.jsonl.gz) and each of its 29
subagents: 28 fresh-context referees and attempts of the run, and one fork of the main agent
(trace/subagents/<label>-<agent id>/session.jsonl.gz).

  python3 -I make_trace.py

Sources (read only): publish/PC-009560/_internal/trace_withheld/session.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz,
redacted by the coordinator. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") / V2_PUBLISH_ADDENDUM_PC9560 decision 9, as in
the PC-4933 package (adapted from its make_trace.py):
  0. pre_prep.py: the runner prompt, its copies and restatements, the runner's command line in process listings, the
     focus note of the stop hook, quotations of the runner's instructions and every remaining run of words of them are
     replaced by markers (see pre_prep.py); the windows are given to it as sha256 only (prompt_w9.json, internal);
     sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-4933, PC-3687, PC-4321 and PC-2878 packages);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is then removed from the shipped folder (its sha256 is recorded).
Writes only inside review/draft_scratch/PC-009560/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))                                  # publish/PC-009560/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))    # the project folder
S = f'{BASE}/review/draft_scratch/PC-009560'
TB = f'{S}/trace_build'
TW = f'{BASE}/publish/PC-009560/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
W9 = f'{T}/prompt_w9.json'
# subagent id -> label (the name of the report that the subagent writes in the run's reviews/, in the order of their start;
# asserted: the subagent writes reviews/<label>.md or reviews/<label>/report.md, or (BY_SCRIPT) names that file in its last
# message, having written it with a script; the fork writes solution/parts/03_lower_a.md)
SUB = {'ab816a6c9ff6f2b58': 'review_upper_bound_1', 'af937f15ae383c615': 'fork_section3', 'af78186bbab241de7': 'review_lower_a_1',
       'af0229f0b62f008ec': 'review_lower_b_i', 'a61758f7a0f6bd8f5': 'review_lower_b_ii', 'a1bf060589b7bff62': 'review_fixes_section4',
       'ac5811800de66289e': 'review_localised_lemma', 'adf77c28e314c151b': 'review_localised_contact',
       'a8732b5e73b44dde7': 'review_nosphere_part1', 'a2208735fcff71306': 'review_nosphere_part2',
       'a4718bc069a55baa2': 'review_appendix_modules', 'a889f3a55cf80dbf2': 'review_final_part1', 'ab8e74b5cf94025e0': 'review_final_part2',
       'a66c4744bc0497400': 'review_strengthened_41i', 'a8dba247b4759f01c': 'review_oneclass_section4', 'a58bde68de709a6d8': 'review_thin_collar',
       'af9efc8193cd6c8c3': 'review_thin_collar_followup', 'ad386710f3dbef037': 'review_final_complete', 'a83f12809543da946': 'review_A4_repair',
       'a25d502a60c9b6574': 'review_remark6', 'a8df982a397c5a157': 'review_final_consistency', 'aac5c31049bbb8632': 'review_last_changes',
       'ae43b58240640ef6e': 'review_adversarial_1', 'ab9367fb318563bbe': 'review_adversarial_2', 'a9f464e392d32ac5f': 'review_adversarial_3',
       'a0754c08f152c035a': 'open_case_proof_attempt', 'af5209156d3b5ff3c': 'open_case_counterexample_attempt',
       'a120708b6e675a117': 'review_reduction_G1_G2', 'ab8be7b94e14a3b49': 'review_remark4_sentence'}
FORK = {'af937f15ae383c615'}                                 # a fork of the main agent (it wrote Section 3, not a report)
BY_SCRIPT = {'a8df982a397c5a157', 'aac5c31049bbb8632'}      # wrote the report with a script of its own
ATTEMPT = {'a0754c08f152c035a', 'af5209156d3b5ff3c'}         # the two last attempts at the open case (report.md in a folder)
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


def writes_report(src, rep):
    """True if the session writes reviews/<rep>.md (Write tool, or a Bash command that writes it)."""
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        d = json.loads(line)
        if d.get('type') != 'assistant':
            continue
        for b in d['message'].get('content') or []:
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                i = b.get('input') or {}
                if b.get('name') == 'Write' and (i.get('file_path') or '').endswith((f'reviews/{rep}.md', f'reviews/{rep}/report.md')):
                    return True
                if b.get('name') == 'Bash' and re.search(r'(>\s*\S*|tee\s+\S*)reviews/' + re.escape(rep) + r'(\.md|/report\.md)',
                                                          i.get('command') or ''):
                    return True
    return False


def last_text(src):
    t = ''
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        d = json.loads(line)
        if d.get('type') == 'assistant':
            for b in d['message'].get('content') or []:
                if isinstance(b, dict) and b.get('type') == 'text':
                    t = b.get('text') or ''
    return t


def writes_file(src, suffix):
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        d = json.loads(line)
        if d.get('type') == 'assistant':
            for b in d['message'].get('content') or []:
                if isinstance(b, dict) and b.get('type') == 'tool_use':
                    i = b.get('input') or {}
                    if b.get('name') == 'Write' and (i.get('file_path') or '').endswith(suffix):
                        return True
                    if b.get('name') == 'Bash' and re.search(r'>\s*\S*' + re.escape(suffix), i.get('command') or ''):
                        return True
    return False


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
        f'commands and subagents) are kept as system notes. {sys_other} status records of type system (stop-hook summaries, '
        'notices of the tool environment and similar) are not converted by pc_trace.py; the messages themselves are kept.',
        'Redacted before conversion: keys and tokens, private paths, user and host names, IP addresses, e-mail addresses and '
        'file-system names were replaced; encrypted thinking signatures and binary attachments (images, PDF pages) were omitted. '
        f'Of the {n_think} reasoning blocks of the session file, {n_think - n_think_text} are stored without text and do not '
        f'appear; the other {n_think_text} are included.']
    args = ['python3', '-I', PCT, 'convert', f'{work}/prep.jsonl', '-o', out,
            '--problem', 'PC-9560', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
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
    assert set(info['email_like']) - set(info['email_like_lean']) <= EMAIL_OK and not info['email_group'] and not info['rot_macro'], \
        (info['email_like'], info['email_group'], info['rot_macro'])
    shutil.copy(p, f'{work}/session.plain.jsonl')   # kept in the work folder for the seq pointers of gen_docs.py
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}

    def main_notes(pp, n_agent):
        yield ('The whole session of the main agent of the run is included, from its start (2026-12-30T08:02:59Z) to its last '
               'event (2027-01-01T07:44:58Z), except as listed here; the run ended by itself and was not restarted. The runner '
               f'prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} characters) is not included as a '
               f'record. Each of the {pp["summaries"]} compaction summaries had a section that copies the user messages of the '
               f'session (the runner prompt and the Stop-hook messages); its body was replaced by a marker '
               f'({pp["summary_sec6_chars"]:,} characters in all), and so was the body of the section "Primary Request '
               f'and Intent", which restates the prompt ({pp["summary_intent_chars"]:,} characters in all). In the rest of the '
               f'summaries the deadline, due times and the prescribed cadence of status.json are replaced by short markers '
               f'({sum(pp.get("para:" + k, 0) for k in ("deadline", "due", "hourly"))} places), and so are clauses that restate the '
               f'time budget of the prompt ({pp.get("para:budget", 0)} places) and the name of one rule of the prompt where the '
               f'summaries quote it ({pp.get("para:rule_names", 0)} places). Quotations of the runner\'s instructions (passages '
               'in double quotes that contain 6 consecutive words that also occur in them but not in the public task.md) are replaced '
               f'by a marker inside the quotation marks ({pp.get("quote6_removed", 0) + pp.get("quote6b_removed", 0)} places, '
               f'{pp.get("quote6_words_removed", 0) + pp.get("quote6b_words_removed", 0):,} words), and so is every remaining run of words of the instructions (9 or more consecutive words that also occur in '
               f'them but not in task.md), with the quotation it stands in ({pp.get("w9_runs_removed", 0)} places, '
               f'{pp.get("w9_words_removed", 0):,} words); some of these passages are the run\'s own wording that repeats the '
               f'prompt\'s statement of the question. In {len(pp["cmdline_records"])} records (process listings) the command line of '
               'the runner process, which holds the runner\'s message, was replaced by a marker '
               f'({pp.get("cmdline_chars_removed", 0):,} characters removed). The focus note that the stop hook appends to its "Time '
               'remaining" message (a part of the runner instructions) was replaced by a marker in each of its '
               f'{pp.get("focus_notes_removed", 0)} occurrences in the session file ({len(pp["focus_user_messages"])} Stop-hook messages '
               'and the hook\'s status records); the generic text of the hook messages is kept. The run wrote no memory notes. '
               f'A mistaken placeholder arXiv identifier, which names no paper, was replaced by "[placeholder id]" '
               f'({pp.get("placeholder_id", 0)} places). '
               'Messages of the tool environment (output-token limits, one notice that a response was stopped by a safety '
               'classifier, and similar notices) are kept as they are. '
               f'The {n_agent} subagents that the main agent launched (its referees, two last attempts at the open case, and one '
               'fork of the main agent) are converted separately, in subagents/ of this folder; their prompts and final reports are '
               'also part of this session as tool calls and results.')
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', main_notes, True)
    assert allinfo['main']['subagent_calls'] == len(SUB), allinfo['main']['subagent_calls']
    for aid, lab in SUB.items():
        src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
        if aid in FORK:
            assert not any(writes_report(src, r) for r in SUB.values()) and writes_file(src, 'solution/parts/03_lower_a.md'), (aid, lab)
        elif aid in BY_SCRIPT:
            assert not writes_report(src, lab) and f'reviews/{lab}.md' in last_text(src), (aid, lab)
        else:
            assert writes_report(src, lab), (aid, lab)

        def sub_notes(pp, n_agent, aid=aid, lab=lab):
            if aid in FORK:
                yield (f'This is the session of a fork of the main agent (agent id {aid}), from its directive (written by the main '
                       'agent) to its last event: it wrote the first version of Section 3 (solution/parts/03_lower_a.md) and a check '
                       'script; its final message is its account of that work. A fork carries over the messages of the main session up '
                       'to its start; they are not repeated in this record (see ../../session.jsonl.gz).')
            elif aid in ATTEMPT:
                yield (f'This is the session of one subagent of the run (agent id {aid}), one of the two last attempts at the open '
                       'case of rule (b), from its brief (written by the main agent) to its last event; its final message is its account '
                       f'(the run\'s copy, reviews/{lab}/report.md, is not part of these materials; nothing from it is used in the '
                       'solution). The main session is ../../session.jsonl.gz.')
            else:
                yield (f'This is the session of one subagent of the run, the fresh-context referee {lab} (agent id {aid}), '
                       'from its brief (written by the main agent) to its last event; its final message summarises its report, '
                       f'reviews/{lab}.md. The main session is ../../session.jsonl.gz.')
            if pp.get('summary_sec6_removed'):
                yield (f'This subagent session was compacted {pp["summaries"]} time(s). In {pp["summary_sec6_removed"]} compaction '
                       'summary(ies) the bodies of the sections "Primary Request and Intent" and "All user messages", which restate '
                       'or copy the brief' + (' and, in this fork, the runner prompt' if aid in FORK else '') + ', were replaced by '
                       f'markers ({pp.get("summary_intent_chars", 0) + pp.get("summary_sec6_chars", 0):,} characters).')
            if any(k.startswith('para:') for k in pp):
                yield (f'In its compaction summaries, due times, the deadline, the status cadence, clauses on the time budget and the '
                       f'name of a rule of the runner prompt were replaced by short markers '
                       f'({sum(v for k, v in pp.items() if k.startswith("para:"))} places).')
            if pp.get('summaries_other_format'):
                yield (f'This subagent session was compacted {pp["summaries"]} time(s); its compaction summaries restate the brief '
                       '(the first message of this record) and are kept, apart from the replacements named here.')
            nq = pp.get('w9_runs_removed', 0) + pp.get('quote6_removed', 0) + pp.get('quote6b_removed', 0)
            if nq:
                yield (f'{nq} passage(s) with words of the runner\'s '
                       'instructions (quotations with 6, or runs of 9 or more consecutive words that also occur in them but not in the '
                       'public task.md) were replaced by a marker '
                       f'({pp.get("w9_words_removed", 0) + pp.get("quote6_words_removed", 0) + pp.get("quote6b_words_removed", 0)} words).')
            if pp.get('cmdline_lines_removed'):
                yield (f'In {len(pp["cmdline_records"])} record(s) (process listings) the command line of the runner process was '
                       'replaced by a marker.')
            if pp.get('placeholder_id'):
                yield (f'A mistaken placeholder arXiv identifier, which names no paper, was replaced by "[placeholder id]" '
                       f'({pp["placeholder_id"]} places).')
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}', sub_notes, False)
        allinfo[lab]['agent_id'] = aid
        if aid in FORK:   # the fork's summaries copy the runner prompt: every one of them must have been changed
            pp = allinfo[lab]['pre_prep']
            assert pp.get('summaries') and pp.get('summary_sec6_removed') == pp['summaries'], pp
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
