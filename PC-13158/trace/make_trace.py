#!/usr/bin/env python3
"""Build review/draft_scratch/PC-013158/trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the
PC-13158 v2 run: the main agent (trace/session.jsonl.gz) and each of its 14 subagents, the referees of the run
(trace/subagents/<label>-<agent id>/session.jsonl.gz).

  python3 -I make_trace.py

Sources (read only): publish/PC-013158/_internal/trace_withheld/session.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz,
fetched after the end of the run and redacted by the coordinator. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") /
V2_PUBLISH_ADDENDUM_PC13158 decision 7, as in the PC-4933 and PC-3687 packages (adapted from their make_trace.py):
  0. pre_prep.py: the runner prompt, its copies and restatements, the runner's command line in process listings, the
     focus note of the stop hook, the main agent's summaries of the runner's task and restatements of the runner's
     rules for the session in its briefs, quotations of the runner's instructions and every remaining run of words of them are
     replaced by markers (see pre_prep.py); the windows are given to it as sha256 only (prompt_w9.json, internal);
     sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-4933, PC-3687, PC-4321 and PC-2878 packages);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is then removed from the shipped folder (its sha256 is recorded).
Writes only inside review/draft_scratch/PC-013158/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))                                  # publish/PC-013158/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))    # the project folder
S = f'{BASE}/review/draft_scratch/PC-013158'
TB = f'{S}/trace_build'
TW = f'{BASE}/publish/PC-013158/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
W9 = f'{T}/prompt_w9.json'
# subagent id -> label (the name of the report it wrote in solution/reviews/ of the run; asserted below)
SUB = {'ae4fc1a92962f0398': 'review_M2_1', 'a65ee38000952d72f': 'review_M2_2', 'af6c5f308c00741ad': 'review_M2_3',
       'aeed305803f63535b': 'review_M2_3b', 'a00e7ec2427ee8b37': 'coeff_check', 'ae8e7c6709287e4d4': 'review_M3',
       'ab58859d9098a122e': 'review_M3b1', 'a13ab4fcbaa9a8330': 'review_M3b', 'acbb227329d437827': 'review_M3c',
       'a603ee7a59ad5e224': 'review_M3d', 'aff81796612f17152': 'review_M3e', 'a1f95a402cbde203a': 'review_M3f',
       'a00effae9d7ebdf2a': 'review_M3g', 'a1a067459d3719a02': 'review_M3h'}
REPORT = {'coeff_check': 'scratch_coeff/result'}   # the coefficient calculation wrote its result there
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
                if b.get('name') == 'Write' and (i.get('file_path') or '').endswith(f'reviews/{rep}.md'):
                    return True
                if b.get('name') == 'Bash' and re.search(r'(>\s*\S*|tee\s+\S*)reviews/' + re.escape(rep) + r'\.md',
                                                          i.get('command') or ''):
                    return True
                d_, f_ = os.path.split(rep)   # e.g. 'cd .../reviews/scratch_coeff' then 'cat > result.md'
                if d_ and b.get('name') == 'Bash' and re.search(r'cd \S*reviews/' + re.escape(d_) + r'\s*\n\s*cat > ' +
                                                                re.escape(f_) + r'\.md', i.get('command') or ''):
                    return True
    return False


def build(src, work, out, problem_notes, main):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    sh('python3', '-I', f'{T}/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json',
       '--w9', W9, *(['--main'] if main else []))
    pp = json.load(open(f'{work}/pre_prep_counts.json'))
    pp.pop('net_paragraphs_first_300_chars', None)   # kept only in the work folder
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
            '--problem', 'PC-13158', '--model', 'claude-opus-5-6', '--harness', 'Claude Code 2.1.358']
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
    assert set(info['email_like']) <= EMAIL_OK and not info['email_group'], (info['email_like'], info['email_group'])
    assert info['placeholders']['/' + 'workspace'] == 0 and info['placeholders']['/' + 'fsx'] == 0
    shutil.copy(p, f'{work}/session.plain.jsonl')   # kept in the work folder for the seq pointers of gen_docs.py
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}

    def main_notes(pp, n_agent):
        yield ('The session of the main agent of the run is included, from its first message (2026-12-31T06:41Z) to its last '
               'event (2027-01-01T06:33Z), after which the run stopped by itself. The runner '
               f'prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} characters) is not included as a '
               f'record. Each of the {pp["summaries"]} compaction summaries had a section that copies the user messages of the '
               f'session (the runner prompt and the Stop-hook messages); its body was replaced by a marker '
               f'({pp["summary_sec6_chars"]:,} characters in all), and so was the body of the section "Primary Request '
               f'and Intent", which restates the prompt ({pp["summary_intent_chars"]:,} characters in all). In the rest of the '
               f'summaries the deadline, due times, the prescribed cadence of status.json and restatements of the prompt\'s target are replaced by short markers '
               f'({sum(v for k, v in pp.items() if k.startswith("para:"))} places). In the briefs that the main agent wrote for '
               f'its referees, its summary of the task given by the runner is replaced by a marker ({pp.get("asked_removed", 0)} '
               f'places, {pp.get("asked_chars_removed", 0):,} characters), and so are the paragraphs that restate the '
               f'runner\'s rules for the session ({pp.get("net_paragraphs_removed", 0)} places, '
               f'{pp.get("net_chars_removed", 0):,} characters). Quotations of the runner\'s instructions (passages '
               'in double quotes that contain 6 consecutive words that also occur in them but not in the public task.md) are replaced '
               f'by a marker inside the quotation marks ({pp.get("quote6_removed", 0)} places, {pp.get("quote6_words_removed", 0):,} '
               'words), and so is every remaining run of words of the instructions (9 or more consecutive words that also occur in '
               f'them but not in task.md), with the quotation it stands in ({pp.get("w9_runs_removed", 0)} places, '
               f'{pp.get("w9_words_removed", 0):,} words); some of these passages are the run\'s own wording that repeats the '
               f'prompt\'s statement of the question. In {len(pp["cmdline_records"])} records (process listings) the command line of '
               'the runner process, which holds the runner\'s message, was replaced by a marker '
               f'({pp["cmdline_chars_removed"]:,} characters removed). The focus note that the stop hook appends to its "Time '
               'remaining" message (a part of the runner instructions) was replaced by a marker in each of its '
               f'{pp["focus_notes_removed"]} occurrences in the session file ({len(pp["focus_user_messages"])} Stop-hook messages '
               'and the hook\'s status records); the generic text of the hook messages is kept. Messages of the tool environment '
               'are kept as they are. '
               f'The {n_agent} subagents that the main agent launched (its referees) are converted separately, in subagents/ of this '
               'folder; their prompts and final reports are also part of this session as tool calls and results.')
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', main_notes, True)
    assert allinfo['main']['subagent_calls'] == len(SUB), allinfo['main']['subagent_calls']
    for aid, lab in SUB.items():
        src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
        assert writes_report(src, REPORT.get(lab, lab)), (aid, lab)

        def sub_notes(pp, n_agent, aid=aid, lab=lab):
            yield (f'This is the session of one subagent of the run (agent id {aid}), a fresh-context referee of the same model, '
                   f'from its brief (written by the main agent) to its last event; it wrote solution/reviews/{REPORT.get(lab, lab)}.md '
                   'of the run, and its final message is its summary. The main session is ../../session.jsonl.gz.')
            if pp.get('summaries'):
                yield (f'Its {pp["summaries"]} compaction summary had a section that copies the brief of the main agent and one that '
                       'restates it (the brief is the first message of this record); both bodies were replaced by markers '
                       f'({pp["summary_sec6_chars"] + pp["summary_intent_chars"]:,} characters).')
            k = pp.get('asked_removed', 0) + pp.get('net_paragraphs_removed', 0)
            if k:
                yield (f'{k} passage(s) of the brief that summarise the task given by the runner or restate the runner\'s rules '
                       'for the session were replaced by markers '
                       f'({pp.get("asked_chars_removed", 0) + pp.get("net_chars_removed", 0):,} characters).')
            if pp.get('w9_runs_removed') or pp.get('quote6_removed'):
                yield (f'{pp.get("w9_runs_removed", 0) + pp.get("quote6_removed", 0)} passage(s) with words of the runner\'s '
                       'instructions (quotations with 6, or runs of 9 or more consecutive words that also occur in them but not in the '
                       'public task.md) were replaced by a marker '
                       f'({pp.get("w9_words_removed", 0) + pp.get("quote6_words_removed", 0)} words).')
            if pp.get('cmdline_lines_removed'):
                yield (f'In {len(pp["cmdline_records"])} record(s) (process listings) the command line of the runner process was '
                       'replaced by a marker.')
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}', sub_notes, False)
        allinfo[lab]['agent_id'] = aid
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
