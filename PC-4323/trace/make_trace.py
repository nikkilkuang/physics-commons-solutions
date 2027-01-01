#!/usr/bin/env python3
"""Build review/draft_scratch/PC-004323/trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the
PC-4323 v2 run: the main agent (trace/session.jsonl.gz) and each of its 35 subagents (fresh-context referees of the same
model), in trace/subagents/<label>-<agent id>/session.jsonl.gz.

  python3 -I make_trace.py

Sources (read only): publish/PC-004323/_internal/trace_withheld/session.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz,
fetched after the end of the run and redacted by the coordinator. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") /
V2_PUBLISH_ADDENDUM_PC4323 decision 7, as in the PC-16219 package (adapted from its make_trace.py):
  0. pre_prep.py: the runner prompt, its copies and restatements, the runner's command line in process listings, the
     focus note of the stop hook, quotations of the runner's instructions and every remaining run of words of them, the
     section "Exact target" of plan.md, sentences that name the partial aim set by the runner, copies of summary sections, the
     deadline and due times (also of the status updates) are replaced by markers (see pre_prep.py); the word windows are
     given to it as sha256 only (prompt_w9.json, internal);
     sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-16219 package);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is then removed from the shipped folder (its sha256 is recorded).
The subagents are converted in parallel (7 processes). Writes only inside review/draft_scratch/PC-004323/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

T = os.path.dirname(os.path.abspath(__file__))                                  # publish/PC-004323/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))    # the project folder
S = f'{BASE}/review/draft_scratch/PC-004323'
TB = f'{S}/trace_build'
TW = f'{BASE}/publish/PC-004323/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
W9 = f'{S}/prompt_w9.json'   # internal, not shipped
# subagent id -> label: the name of the referee's report in reviews/ of the final state of the run (asserted below:
# the session writes that report; REPORT gives the exceptions)
SUB = {
    'a7f9628589b09586e': 'review_A_u1sq',
    'a2543933a62a03de8': 'review_B_nosym',
    'a9fe8a546b1dbe8a9': 'review_C_family',
    'a249419128c9a0ded': 'review_D1_reduction',
    'af2810863e32c935f': 'review_D2_proof',
    'a69a0986b8adef284': 'review_E_magnetic',
    'a64a9244d7dfd652f': 'review_F1_theorem5_analysis',
    'ab52a4da0b7d3f34e': 'review_F2_theorem5_programs',
    'abcfd264a25dd61f5': 'review_G_local_completeness',
    'af929e47c880ca3cd': 'review_H1_theorems12',
    'ad8ded01242e344fd': 'review_H2_theorems34',
    'a372cdff3c8dff03c': 'review_I_theorem7',
    'acfebe9dbe15caafb': 'review_J_theorem7b',
    'a9d973193ab81b61c': 'review_K_gluings',
    'a6c1de38a04de9f99': 'review_L_gluings2',
    'aa1315c986b1e10df': 'review_D3_n2',
    'a31263e128a07fe84': 'review_M_final_text',
    'a567962492ac3b387': 'review_N_final_programs',
    'a87b4b342b58ac9ab': 'review_O_changes',
    'ae360b26b19a0e14c': 'review_P_nokilling_text',
    'a23a0368d839cb7e5': 'review_Q_nokilling_programs',
    'ab2838be6cb2ccad4': 'review_R_theorem8_changes',
    'a2566706caeb78272': 'review_S_theorem9',
    'a80c4d9f6529c56a4': 'review_T_theorem10',
    'a5ddedd71b2caff98': 'review_U_final_changes',
    'a1af1430ca65afd05': 'review_V_stopped_at_start',
    'aec096f96d5059e0c': 'review_W_electric_programs',
    'a27b258aeb7b9d03d': 'review_X_section14',
    'a50fb558082e5be74': 'review_Y_theorem9ext',
    'a5a8ba5b3b8ea9a88': 'review_Z_theorem9_nozeros',
    'ac4dc2f9b85193039': 'review_AA_theorem9_zeros',
    'a527e3063d1293a29': 'review_BB_last_changes',
    'a6cd38e879c2ee2c9': 'review_CC_sign_k0',
    'aa6896f72163407c2': 'review_DD_zero_modes',
    'a25bec51dc28bf6ae': 'review_EE_last_changes',
}
# the report of review W has a longer name in the run's reviews/ folder; review V was stopped at its start and wrote none
# review W: its report has another name, given by its sha256; review V wrote no report
REPORT = {'review_W_electric_programs': 'sha256:ce35fc7a52de4c43e22f7caec88788fee9b945afb58292bb03f3ed78cf789aab', 'review_V_stopped_at_start': None}
MODEL = {}   # all sessions record claude-opus-5-6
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
    """True if the session writes reviews/<rep>.md (Write tool, or a Bash command that writes it); rep may be 'sha256:<hex>'
    of the name"""
    if rep.startswith('sha256:'):
        for line in gzip.open(src, 'rt', encoding='utf-8'):
            d = json.loads(line)
            if d.get('type') != 'assistant':
                continue
            for b in d['message'].get('content') or []:
                if isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('name') in ('Write', 'Bash'):
                    i = b.get('input') or {}
                    for m in re.finditer(r'reviews/(\w+)\.md', (i.get('file_path') or '') + ' ' + (i.get('command') or '')):
                        if hashlib.sha256(m.group(1).encode()).hexdigest() == rep[7:]:
                            return True
        return False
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
                if b.get('name') == 'Bash' and re.search(r'cd \S*reviews &&[^\n]*cat >>? ' + re.escape(rep) + r'\.md',
                                                          i.get('command') or ''):
                    return True   # 'cd .../reviews && ... cat > <report>.md'
                d_, f_ = os.path.split(rep)   # e.g. 'cd .../reviews/scratch_coeff' then 'cat > result.md'
                if d_ and b.get('name') == 'Bash' and re.search(r'cd \S*reviews/' + re.escape(d_) + r'\s*\n\s*cat > ' +
                                                                re.escape(f_) + r'\.md', i.get('command') or ''):
                    return True
    return False


def build(src, work, out, problem_notes, main, model='claude-opus-5-6'):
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
            '--problem', 'PC-4323', '--model', model, '--harness', 'Claude Code 2.1.358']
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
    flat = text.replace('\\n', ' ').replace('\\t', ' ')   # JSON escapes: an escaped newline before '@' is not a local part
    info['email_like'] = sorted(set(EMAIL.findall(flat)))
    info['email_group'] = EMAIL_GROUP.findall(flat)
    assert set(info['email_like']) <= EMAIL_OK and not info['email_group'], (info['email_like'], info['email_group'])
    assert info['placeholders']['/' + 'workspace'] == 0 and info['placeholders']['/' + 'fsx'] == 0
    shutil.copy(p, f'{work}/session.plain.jsonl')   # kept in the work folder for the seq pointers of gen_docs.py
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def sub_notes(pp, n_agent, aid, lab):
    rep = REPORT.get(lab, lab)
    if rep is None:
        yield (f'This is the session of one subagent of the run (agent id {aid}), a fresh-context referee of the same model as '
               'the main agent; its reply was stopped at its start by a safety classifier of the model service (a notice of the '
               'service is in the record), and it wrote no report. The main session is ../../session.jsonl.gz.')
    else:
        yield (f'This is the session of one subagent of the run (agent id {aid}), a fresh-context referee of the same model as '
               f'the main agent, from its brief (written by the main agent) to its last event; it wrote a report in reviews/ of '
               'the run (not part of these materials), and its final message is its summary. The main session is '
               '../../session.jsonl.gz.')
    if pp.get('summaries'):
        yield (f'Its {pp["summaries"]} compaction summary(ies) had a section that copies the brief of the main agent and one '
               'that restates it (the brief is the first message of this record); both bodies were replaced by markers '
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
    if pp.get('target_sections_removed'):
        yield (f'{pp["target_sections_removed"]} copy(ies) of the section "Exact target" of the run\'s plan.md (its '
               'restatement of the aim set by the runner) were replaced by a marker '
               f'({pp["target_chars_removed"]:,} characters).')
    if pp.get('partial_aim_sentences_removed') or pp.get('pieces_removed'):
        yield (f'{pp.get("partial_aim_sentences_removed", 0) + pp.get("pieces_removed", 0)} sentence(s) that name the '
               'partial aim set by the runner were replaced by a marker.')
    if pp.get('focus_quotes_removed') or pp.get('rule_phrases_removed'):
        yield (f'{pp.get("focus_quotes_removed", 0) + pp.get("rule_phrases_removed", 0)} quotation(s) of the focus note of '
               'the stop hook or phrase(s) of the runner\'s instructions were replaced by a marker.')
    if pp.get('milestone_sentences_removed'):
        yield (f'{pp["milestone_sentences_removed"]} sentence(s) of the compaction summaries that restate a stage of work set '
               'by the runner were replaced by a marker.')
    t = sum(v for k_, v in pp.items() if k_.startswith('time:')) + pp.get('status_due_removed', 0)
    if t:
        yield f'{t} deadline or due time(s) (of the runner\'s stages of work or of the status updates) were replaced by short markers.'
    if pp.get('cmdline_lines_removed'):
        yield (f'In {len(pp["cmdline_records"])} record(s) (process listings) the command line of the runner process was '
               'replaced by a marker.')
    if pp.get('focus_notes_removed'):
        yield f'{pp["focus_notes_removed"]} copy(ies) of the focus note of the runner\'s stop hook were replaced by a marker.'


def build_sub(aid, lab):
    src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
    rep = REPORT.get(lab, lab)
    if rep is not None:
        assert writes_report(src, rep), (aid, lab)
    info = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}',
                 lambda pp, n: sub_notes(pp, n, aid, lab), False, MODEL.get(lab, 'claude-opus-5-6'))
    info['agent_id'] = aid
    return lab, info


def first_last(src):
    """time stamps of the first and last record with a time stamp of a session file"""
    t0 = t1 = None
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        t = json.loads(line).get('timestamp')
        if t:
            t0 = t0 or t
            t1 = t
    return t0[:16] + 'Z', t1[:16] + 'Z'


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}
    files = {os.path.basename(p)[len('agent-'):-len('.redacted.jsonl.gz')] for p in os.listdir(f'{TW}/subagents')}
    assert files == set(SUB) and len(set(SUB.values())) == len(SUB) == 35, (len(files), len(SUB))
    t0, t1 = first_last(f'{TW}/session.redacted.jsonl.gz')

    def main_notes(pp, n_agent):
        tm = sum(v for k, v in pp.items() if k.startswith('time:')) + pp.get('status_due_removed', 0)
        yield (f'The session of the main agent of the run is included, from its first message ({t0}) to its last '
               f'event ({t1}); the run then ended by itself, and there was no restart. The runner '
               f'prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} characters) is not included as a '
               f'record. Each of the {pp["summaries"]} compaction summaries had a section that copies the user messages of the '
               f'session (the runner prompt and the Stop-hook messages); its body was replaced by a marker '
               f'({pp["summary_sec6_chars"]:,} characters in all), and so was the body of the section "Primary Request '
               f'and Intent", which restates the prompt ({pp["summary_intent_chars"]:,} characters in all); the same was done '
               f'in tool outputs in which the agent printed parts of a summary '
               f'({pp.get("summary_copy_sections_removed", 0)} sections, {pp.get("summary_copy_chars_removed", 0):,} characters). '
               f'In the rest of the summaries the deadline, due times and the prescribed cadence of status.json are replaced '
               f'by short markers ({sum(v for k, v in pp.items() if k.startswith("para:"))} places), and so are the sentences '
               f'that restate a stage of work set by the runner ({pp.get("milestone_sentences_removed", 0)} places); in all other records '
               f'the deadline, the due times of the runner\'s stages of work, the cadence and the times at which status '
               f'updates were due ({tm} places). The body of the section "Exact target" of the run\'s plan.md, which '
               f'restates the aim set by the runner, is replaced by a marker wherever the plan is written or shown '
               f'({pp.get("target_sections_removed", 0)} places, {pp.get("target_chars_removed", 0):,} characters), and so are '
               f'the plan\'s line and the other sentences that name the partial aim set by the runner in case the full aim '
               f'is not reached ({pp.get("pieces_removed", 0) + pp.get("partial_aim_sentences_removed", 0)} places). In the '
               f'briefs and summaries the paragraphs that restate the runner\'s rules for the session are replaced by a marker '
               f'(in a list, only the items that do; {pp.get("net_paragraphs_removed", 0)} places, '
               f'{pp.get("net_chars_removed", 0):,} characters). Quotations '
               'of the runner\'s instructions (passages in double quotes that contain 6 consecutive words that also occur in '
               'them but not in the public task.md) are replaced by a marker inside the quotation marks '
               f'({pp.get("quote6_removed", 0)} places, {pp.get("quote6_words_removed", 0):,} words), and so is every remaining '
               'run of words of the instructions (9 or more consecutive words that also occur in them but not in task.md), '
               f'with the quotation it stands in ({pp.get("w9_runs_removed", 0)} places, {pp.get("w9_words_removed", 0):,} '
               'words); some of these passages are the run\'s own wording that repeats the prompt\'s statement of the '
               f'question. In {len(pp["cmdline_records"])} records (process listings) the command line of the runner '
               f'process, which holds the runner\'s message, was replaced by a marker ({pp["cmdline_chars_removed"]:,} '
               'characters removed). The focus note that the stop hook appends to its "Time remaining" message (a part of '
               f'the runner instructions) was replaced by a marker in each of its {pp["focus_notes_removed"]} occurrences in '
               f'the session file ({len(pp["focus_user_messages"])} user records with Stop-hook messages, and the hook\'s '
               'status records); the generic text of the hook messages is kept. Quotations of the focus note and phrases of the '
               f'runner\'s instructions elsewhere in the records are replaced by a marker '
               f'({pp.get("focus_quotes_removed", 0) + pp.get("rule_phrases_removed", 0)} places). Messages of the tool environment are kept '
               f'as they are. The {n_agent} subagents that the main agent launched (fresh-context referees of the same model) '
               'are converted separately, in subagents/ of this folder; their briefs and final reports are also part of this '
               'session as tool calls and results.')
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', main_notes, True)
    assert allinfo['main']['subagent_calls'] == len(SUB), allinfo['main']['subagent_calls']
    with ProcessPoolExecutor(7) as ex:
        for lab, info in ex.map(build_sub, list(SUB), list(SUB.values())):
            allinfo[lab] = info
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:80], v['placeholders'])


if __name__ == '__main__':
    main()
