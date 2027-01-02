#!/usr/bin/env python3
"""Build trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the PC-2878 v2 run, the whole run
(2026-12-31 01:51 UTC to 2027-01-02 01:44 UTC): the main agent (trace/session.jsonl.gz) and its 29 subagents
(trace/subagents/<label>-<agent id>/session.jsonl.gz): the 24 reviewing agents whose reports are in reviews/ and 5
helpers that only waited (the main agent used them to sleep until a given time or until a file was written).

  python3 -I make_trace.py

Sources (read only): publish/PC-002878/_internal/trace_withheld_final/session.redacted.jsonl.gz and
subagents/*.redacted.jsonl.gz, redacted by the coordinator after the end of the run. Procedure of R2_PUBLISH_ADDENDUM
("Trajectory") / V2_PUBLISH_ADDENDUM_PC2878 decision 7 and R6, as in the PC-7995 and PC-4690 packages:
  0. pre_prep.py: in the main session, drop the runner prompt (the first user message; not published) and its copies in the
     23 compaction summaries, the passages of these summaries that restate the prompt beyond the public task, the "Why" and
     "How to apply" lines of the run's memory note, the runner's process command line in process listings (main agent and
     ten referees), one tool output that printed the run's own session file, and the text of the runner's Stop hook (22
     messages, their copies, and 17 quotations of its first words); sub_paths.py: the container working directory -> <run>
     in all string values; pointers.py: the sentences that point to content of the runner prompt reworded in all string
     values (coordinator decision 2 of 2027-01-02; the same rewordings as edits 37 to 42 of materials/EDITS.md);
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the PC-13306 filter for Claude Code session files);
  3. the site's pc_trace.py convert (with --model from the model field of the file's records) and check (on the plain
     session.jsonl);
  4. gzip -n -9; the plain file is kept in the work folder (for the pointers, the leak check and the audit), the shipped
     folder has only the gzipped file (its plain sha256 is recorded).
Writes only inside review/draft_scratch/PC-002878/final_build/trace_build/.
"""
import gzip, hashlib, json, os, shutil, subprocess
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))                                 # publish/PC-002878/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))   # the project folder
TB = f'{BASE}/review/draft_scratch/PC-002878/final_build/trace_build'
TW = f'{BASE}/publish/PC-002878/_internal/trace_withheld_final'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
OPUS, HAIKU_ID = 'claude-opus-5-6', 'anthropic.claude-haiku-4-5-20251001-v1:0'
# subagent id -> (label, what it did). Labels of reviewers = the name of the report they wrote in reviews/ (from the brief,
# the first user message of each subagent, and the file it wrote; two reports were renamed by the run afterwards, see
# 'renamed'); the helpers are labelled by what they did.
SUB = {
    'a5d9b37eba3c764a2': ('math_review', 'the referee of the mathematics that wrote reviews/2026-12-31_math_review.md'),
    'a73520b795f68ff14': ('code_audit', 'the auditor of the programs that wrote reviews/2026-12-31_code_audit.md'),
    'ac9b5d7ea45033de9': ('independent_verification', 'the agent that wrote the second proof, solution/independent/, and '
                          'reviews/2026-12-31_independent_verification.md'),
    'a15fb33a0902e51dd': ('final_review', 'the final referee that wrote reviews/2026-12-31_final_review.md'),
    'ab7e82510befcd681': ('corrections_check', 'the referee that wrote reviews/2026-12-31_corrections_check.md'),
    'ad06d7d4ed02b3fd2': ('additions_check', 'the referee that wrote reviews/2026-12-31_additions_check.md'),
    'ad6a761f128fbe45d': ('additions2_check', 'the referee that wrote reviews/2026-12-31_additions2_check.md'),
    'a55226a467f16fef5': ('wait_1930', 'a helper that only waited until 2026-12-31 19:30 UTC (the main agent used it to sleep)'),
    'a8ba64eabb2702ece': ('wait_2022', 'a helper that only waited until 2026-12-31 20:22 UTC (the main agent used it to sleep)'),
    'a891acc87958d38b4': ('wait_0230', 'a helper that only waited until 2027-01-01 02:30 UTC (the main agent used it to sleep '
                          'until after the arXiv announcement of 2027-01-01)'),
    'a3bebd6e4cf99bb0c': ('wait_0520', 'a helper that only waited until 2027-01-01 05:20 UTC (the main agent used it to sleep)'),
    'a3ee28057be372d87': ('wait_arxiv', 'a helper that only waited until a log file of the main agent\'s arXiv queries said '
                          '"finished" (at most until 2027-01-01 07:30 UTC)'),
    'a60678f5ccb4d4e54': ('arb_audit', 'the auditor of the third proof (code/arb/) that wrote reviews/2027-01-01_arb_audit.md'),
    'a1070befe8158611f': ('arb_changes_check', 'the reviewer that wrote reviews/2027-01-01_arb_changes_check.md'),
    'a51fde94b960bc968': ('last_check', 'the reviewer that wrote reviews/2027-01-01_last_check.md'),
    'a2c7ab001e53d4914': ('complete_review', 'the referee that wrote reviews/2027-01-01_complete_review.md'),
    'ac7ca1ea6a459bbe1': ('corrections2_check', 'the referee that wrote reviews/2027-01-01_corrections2_check.md'),
    'afbcdf4228df3cce4': ('credits_check', 'the referee of the credits that wrote reviews/2027-01-01_credits_check.md'),
    'aed76f924f3363896': ('credits2_check', 'the reviewer that wrote reviews/2027-01-01_credits2_check.md'),
    'a971f6ced89ecdaef': ('credits3_check', 'the reviewer that wrote reviews/2027-01-01_credits3_check.md'),
    'afcdc0af1a076bbb2': ('credits4_check', 'the reviewer that wrote reviews/2027-01-01_credits4_check.md'),
    'a35beb96c6928716f': ('actionmap_check', 'the reviewer that wrote reviews/2027-01-01_actionmap_check.md'),
    'ad316546cd3b72a8d': ('second_proof_audit', 'the auditor of the second proof that wrote reviews/2027-01-01_second_proof_audit.md'),
    'a67b4709250821ee8': ('referee_final_text', 'the referee that wrote reviews/2027-01-01_referee_final_text.md'),
    'aec9a1628c0862625': ('second_audit_changes_check', 'the reviewer that wrote reviews/2027-01-01_second_audit_changes_check.md'),
    'ad6b4bcb71fa40e9e': ('numpy_program_audit', 'the auditor of the fourth proof (code/numpy_only/) that wrote '
                          'reviews/2027-01-01_numpy_program_audit.md'),
    'a32969c92f8eda0e9': ('numpy_changes_check', 'the reviewer that wrote reviews/2027-01-01_numpy_changes_check.md'),
    'a10bb02a3cf443e7f': ('text_review', 'the referee that wrote reviews/2027-01-02_text_review.md (written as '
                          '2027-01-02_sonnet_text.md and renamed by the run)'),
    'a1da51a6238ab283c': ('arb_program_audit', 'the auditor that wrote reviews/2027-01-02_arb_program_audit.md (written as '
                          '2027-01-02_sonnet_program.md and renamed by the run)'),
}
HELPERS = {'a55226a467f16fef5', 'a8ba64eabb2702ece', 'a891acc87958d38b4', 'a3bebd6e4cf99bb0c', 'a3ee28057be372d87'}
# the main agent asked for the model "sonnet" for these two; the records show claude-opus-5-6 (asserted), as for all others
SONNET_ASKED = {'a10bb02a3cf443e7f', 'a1da51a6238ab283c'}
# number of user/assistant/system records with the runner's process command line, per session file (asserted in pre_prep.py)
CMD_RECORDS = {'main': 28, 'a1070befe8158611f': 1, 'a15fb33a0902e51dd': 6, 'a32969c92f8eda0e9': 1, 'a35beb96c6928716f': 1,
               'ab7e82510befcd681': 4, 'ac9b5d7ea45033de9': 1, 'ad06d7d4ed02b3fd2': 2, 'ad316546cd3b72a8d': 1,
               'ad6a761f128fbe45d': 4, 'aec9a1628c0862625': 1}
HOOK_RECORDS = 22   # Stop-hook messages in the main session (asserted in pre_prep.py)
START, END = '2026-12-31T01:51:22Z', '2027-01-02T01:44:22Z'
LABEL = 'The record covers the whole run, 2026-12-31 01:51 UTC to 2027-01-02 01:44 UTC.'
CUT_NOTE = ("To keep the file small, long tool outputs and inputs are cut to their first and last halves, each cut marked "
            "'[... N characters cut]': outputs to 1000 characters ({outputs_cut} outputs, {output_chars_cut:,} characters), "
            "outputs that are mostly numbers (tables) to 400 characters ({tables_cut} outputs, {table_chars_cut:,} characters), "
            "and string fields of tool inputs (commands, code) to 2000 characters ({inputs_cut} inputs, {input_chars_cut:,} characters). "
            "Messages and reasoning are not cut.")


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def sh(*c):
    return subprocess.run(c, check=True, capture_output=True, text=True).stdout


def models_of(src):
    m = Counter()
    for line in gzip.open(src, 'rt', encoding='utf-8'):
        d = json.loads(line)
        if d.get('type') == 'assistant' and isinstance(d.get('message'), dict):
            m[d['message'].get('model')] += 1
    return m


def build(src, work, out, problem_notes, key):
    os.makedirs(work, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    main = key == 'main'
    t_src = max(json.loads(l).get('timestamp') or '' for l in gzip.open(src, 'rt', encoding='utf-8'))
    assert START[:16] <= t_src[:16] and t_src[:19] <= END[:19], (key, t_src)
    mods = models_of(src)
    assert len(mods) == 1, (key, mods)
    model_rec = next(iter(mods))
    assert model_rec == (HAIKU_ID if key in HELPERS else OPUS), (key, mods)
    model = 'claude-haiku-4-5' if model_rec == HAIKU_ID else 'claude-opus-5-6'
    pp = json.loads(sh('python3', '-I', f'{T}/pre_prep.py', src, f'{work}/src_fixed.jsonl.gz', f'{work}/pre_prep_counts.json',
                       '--cmd-records', str(CMD_RECORDS.get(key, 0)), *(['--main', '--hook-records', str(HOOK_RECORDS)] if main else [])))
    src = f'{work}/src_fixed.jsonl.gz'
    sp = json.loads(sh('python3', '-I', f'{T}/sub_paths.py', src, f'{work}/src_paths.jsonl.gz', f'{work}/sub_paths_counts.json'))
    src = f'{work}/src_paths.jsonl.gz'
    pt = json.loads(sh('python3', '-I', f'{T}/pointers.py', src, f'{work}/src_pointers.jsonl.gz', f'{work}/pointers_counts.json'))
    assert not pt['residue'], (key, pt['residue'])
    src = f'{work}/src_pointers.jsonl.gz'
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
        *([f'Sentences that point to content of the runner prompt were reworded in all string values, as in the shipped files '
           f'(materials/EDITS.md, edits 37 to 42: "reworded a pointer to the run\'s instructions"; {pt["replacements"]:,} '
           f'replacements in {pt["records_changed"]:,} records of the session file).'] if pt['replacements'] else []),
        f'Dropped before conversion: {dropped:,} internal records of the session file (copies of API requests with the system '
        'prompt and tool listings, call-started copies of tool calls, routing, cost and queue records, and attachments such as '
        'environment, listings and reminders); attachments of type queued_command (notifications of finished background '
        f'commands and subagents) are kept as system notes. {sys_other} status records of type system (stop-hook summaries and '
        'similar) are not converted by pc_trace.py.',
        'Redacted before conversion: keys and tokens, private paths, user and host names, IP addresses, e-mail addresses and '
        'file-system names were replaced; encrypted thinking signatures and binary attachments (images, PDF pages) were omitted. '
        f'Of the {n_think} reasoning blocks of the session file, {n_think - n_think_text} are stored without text and do not '
        f'appear; the other {n_think_text} are included.']
    args = ['python3', '-I', PCT, 'convert', f'{work}/prep.jsonl', '-o', out, '--problem', 'PC-2878', '--model', model,
            '--harness', 'Claude Code 2.1.358']
    for o in omitted:
        args += ['--omitted', o]
    conv = sh(*args)
    chk = sh('python3', '-I', PCT, 'check', out)
    assert chk.strip().splitlines()[-1].startswith('OK'), chk
    p = f'{out}/session.jsonl'
    shutil.copy(p, f'{work}/session.plain.jsonl')            # kept in the work folder for the pointers, the leak check and the audit
    with open(p + '.gz', 'wb') as g:
        subprocess.run(['gzip', '-n', '-9', '-c', p], check=True, stdout=g)
    ev = [json.loads(l) for l in open(p, encoding='utf-8')]
    text = open(p, encoding='utf-8').read()
    info = {'bytes': os.path.getsize(p), 'sha256': sha(p), 'bytes_gz': os.path.getsize(p + '.gz'), 'sha256_gz': sha(p + '.gz'),
            'events': len(ev), 't_first': ev[0]['t'], 't_last': ev[-1]['t'], 't_last_source_record': t_src,
            'model_records': model_rec, 'model': model, 'assistant_records': mods[model_rec],
            'types': dict(Counter(e['type'] for e in ev)),
            'tools': dict(Counter(e.get('tool') for e in ev if e['type'] == 'tool_call')),
            'roles_types': {f'{a}/{b}': n for (a, b), n in sorted(Counter((e['role'], e['type']) for e in ev).items())},
            'placeholders': {k: text.count(k) for k in ('<email>', '<ip>', '<fs>', '<path>', '<user>', '<host>', '<REDACTED>',
                                                        '<omitted>', '[removed: email]', '[removed: token]', '/home/[removed]', '/' + 'workspace', '/' + 'fsx')},
            'subagent_calls': n_agent, 'thinking_blocks': n_think, 'thinking_blocks_with_text': n_think_text,
            'convert': conv.strip(), 'check': chk.strip(), 'pre_prep': pp, 'sub_paths': sp, 'pointers': pt, 'prep': pc, 'filter': fc}
    os.remove(p)   # shipped gzipped only; check ran on the plain file
    return info


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}

    def main_notes(pp, n_agent):
        nh = {k.split(':')[1]: v for k, v in pp.items() if k.startswith('hook_messages_replaced:')}
        yield (f'{LABEL} The session of the main agent of the run is included from its first record '
               '(2026-12-31T01:51:25Z) to its last (2027-01-02T01:44:21Z); the run ended at 2027-01-02T01:44:22Z with exit '
               f'status 0. The runner prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} '
               'characters) is not included as a record. The agent reads the public task.md in its first tool calls.')
        yield (f'In the {pp["summaries"]} compaction summaries, the section that copies the user messages (the runner prompt and '
               f'the Stop-hook messages) and the section of the next step, which quotes them, were replaced by markers '
               f'({pp["summary_chars_removed"] + pp["summary_sec9_chars_removed"]:,} characters); so were the passages that restate '
               f'the runner prompt: the target paragraph ({pp["para_target"]}), the definitions of the milestones ({pp["para_milestones"]}), '
               f'a rule on the claim ({pp["para_claim_rule"]}) and the due times of the milestones ({pp["para_due"]}); '
               f'{pp["para_chars_removed"]:,} characters. The rest of the summaries (the agent\'s notes on its work) is kept.')
        yield (f'The "Why" and "How to apply" lines of the run\'s memory note pc2878-run.md, which restate rules of the runner '
               f'prompt, were replaced by a marker wherever the note is written or printed ({pp["memo_lines_replaced"]} copies in '
               f'{pp["memo_records"]} records of the session file, {pp["memo_chars_removed"]:,} characters). '
               f'In {len(pp["cmdline_records"])} tool outputs (process listings) the command line of the runner process, which '
               f'holds the runner prompt, was replaced by a marker ({pp["cmdline_chars_removed"]:,} characters). One tool output '
               f'that prints the beginnings of records of the run\'s own session file ({pp["self_chars_removed"]:,} characters) '
               'was replaced by a marker.')
        yield (f'The text of the {sum(nh.values())} messages of the runner\'s Stop hook (the time remaining and a fixed text: a '
               f'reminder of the task, {nh.get("focus", 0)} times, or a request to finish, {nh.get("idle", 0)} time) was replaced '
               f'by a marker ({pp["hook_message_chars_removed"]:,} characters), and so were the copies of these texts in other '
               f'records ({sum(v for k, v in pp.items() if k.startswith("hook_copies_removed:"))} copies, '
               f'{pp["hook_copy_chars_removed"]:,} characters) and {pp["hook_quotes_removed"]} quotations of the first words of '
               'the reminder in the agent\'s own text.')
        yield (f'The {n_agent} subagents that the main agent launched (24 reviewing agents with Claude Opus 5.6, reports in '
               'reviews/, and 5 helpers with Claude Haiku 4.5 that only waited) are converted separately, in subagents/ of this '
               'folder; their prompts and final reports are also part of this session as tool calls and results.')
    allinfo['main'] = build(f'{TW}/session.redacted.jsonl.gz', f'{TB}/work_main', f'{TB}/trace', main_notes, 'main')
    assert allinfo['main']['subagent_calls'] == len(SUB) == 29
    for aid, (lab, what) in SUB.items():
        def sub_notes(pp, n_agent, aid=aid, lab=lab, what=what):
            yield (f'{LABEL} This is the session of one subagent of the run, {what} (agent id {aid}), from its prompt '
                   '(written by the main agent) to its last event; the main session is ../../session.jsonl.gz.'
                   + (' This helper ran Claude Haiku 4.5 (the main agent asked for the model "haiku").' if aid in HELPERS else '')
                   + (' The main agent asked for the model "sonnet" for this agent; the model recorded for it is '
                      'claude-opus-5-6, the model of the main agent.' if aid in SONNET_ASKED else ''))
            if pp.get('cmdline_records'):
                yield (f'In {len(pp["cmdline_records"])} tool output(s) of this subagent (process listings) the command line of the '
                       'runner process, which holds the runner prompt and the runner options, was replaced by a marker '
                       f'({pp["cmdline_chars_removed"]:,} characters removed).')
            if pp.get('memo_lines_replaced'):
                yield (f'The "Why" and "How to apply" lines of the run\'s memory note pc2878-run.md, which restate rules of the '
                       f'runner prompt, were replaced by a marker ({pp["memo_lines_replaced"]} copies, {pp["memo_chars_removed"]:,} '
                       'characters).')
        src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
        allinfo[lab] = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}', sub_notes, aid)
        allinfo[lab]['agent_id'] = aid
        allinfo[lab]['what'] = what
    assert len(allinfo) == 30
    json.dump(allinfo, open(f'{TB}/trace_info.json', 'w'), indent=1, ensure_ascii=False)
    for k, v in allinfo.items():
        print(k, v['model'], v['events'], v['bytes'], v['bytes_gz'], v['t_first'], v['t_last'], v['check'].splitlines()[-1][:60],
              {a: b for a, b in v['placeholders'].items() if b})


if __name__ == '__main__':
    main()
