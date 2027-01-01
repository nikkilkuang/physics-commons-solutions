#!/usr/bin/env python3
"""Build review/draft_scratch/PC-016219/trace_build/trace/ (pc-trace/1) from the redacted Claude Code session files of the
PC-16219 v2 run: the main agent (trace/session.jsonl.gz) and each of its 123 subagents (73 fresh-context referees, 49
Lean helpers and one one-message test), in trace/subagents/<label>-<agent id>/session.jsonl.gz.

  python3 -I make_trace.py

Sources (read only): publish/PC-016219/_internal/trace_withheld/session.redacted.jsonl.gz and subagents/*.redacted.jsonl.gz,
fetched after the end of the run and redacted by the coordinator. Procedure of R2_PUBLISH_ADDENDUM ("Trajectory") /
V2_PUBLISH_ADDENDUM_PC16219 decision 7, as in the PC-13158, PC-4933 and PC-3687 packages (adapted from their make_trace.py):
  0. pre_prep.py: the runner prompt, its copies and restatements, the runner's command line in process listings, the
     focus note of the stop hook, the main agent's summaries of the runner's task and restatements of the runner's
     rules for the session in its briefs, quotations of the runner's instructions and every remaining run of words of them are
     replaced by markers, and so are copies of summary sections, the deadline and due times, and the first plan's
     restatement of a part of the runner instructions (see pre_prep.py); the windows are given to it as sha256 only (prompt_w9.json, internal);
     sub_paths.py: the container working directory path -> <run> in all string values;
  1. runner/pctrace_prep.py --main-only with the cut limits 1000 / 400 / 2000 (subagent files hold only their own records);
  2. trace_filter.py (unchanged copy of the filter of the PC-4933, PC-3687, PC-4321 and PC-2878 packages);
  3. the site's pc_trace.py convert and check (on the plain session.jsonl);
  4. gzip -n -9; the plain file is then removed from the shipped folder (its sha256 is recorded).
The subagents are converted in parallel (7 processes). Writes only inside review/draft_scratch/PC-016219/trace_build/.
"""
import gzip, hashlib, json, os, re, shutil, subprocess
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

T = os.path.dirname(os.path.abspath(__file__))                                  # publish/PC-013158/_internal/tools
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))    # the project folder
S = f'{BASE}/review/draft_scratch/PC-016219'
TB = f'{S}/trace_build'
TW = f'{BASE}/publish/PC-016219/_internal/trace_withheld'
PCT = f'{BASE}/review/scratch/pctrace_tool/pc_trace.py'
W9 = f'{T}/prompt_w9.json'
# subagent id -> label: for a referee the name of its report in reviews/ of the final state of the run (asserted below:
# the session writes that report, or for reviews 37-39 the name it had while the review ran, REPORT); for a Lean
# helper lean_<its ID in the brief, or the name of its piece or file>; test_one_word for the one-message test
SUB = {
    'a57e662f8e61dc8a8': 'review1_sections0-3',
    'adf9a175b80629885': 'review2_sections4-7',
    'a7dafd042765a6f47': 'review3_theoremA',
    'a22c3817f21f05fec': 'review4_critical_solutions',
    'ab9d9ead7e691d870': 'review5_v3_theoremA',
    'a37fcf6bb64f66d5e': 'review6_v3_theoremB',
    'a0fdebe14d028a749': 'review7_v4_changes',
    'a8c0a6fb74e0db51a': 'review8_supplement_sections0-4',
    'a8a7427317badd88f': 'review9_supplement_sections5-10',
    'a341e132afea68dc9': 'review10_final_check',
    'a57021fc54ac25aa2': 'review11_appendixB',
    'a2f9ce3a11f1a8b80': 'review12_final_text',
    'a7d7fe6d817a0c9b6': 'review13_last_changes',
    'a5b65abd0fe824369': 'review14_bv',
    'ad6fded8f81184fd7': 'review15_bv_v2',
    'a9d13f0bfa797a515': 'review16_last_changes_bv',
    'a24efeaada0f8d56f': 'review17_final_cold_reading',
    'ab95de2c398f64e6c': 'review18_supplements_cold_reading',
    'a58f2d747a331729b': 'review19_blind_proofs',
    'abd1549fa9de62c3e': 'review20_blind_proofs_part2',
    'adb84b96895d6657d': 'review21_blind_proofs_cauchy',
    'a0fcbfaa358aa3c90': 'review22_blind_proofs_variation',
    'ac8f6e42c23385244': 'review23_blind_proofs_setbacks',
    'af0d4e959dbf7e99d': 'review24_blind_proofs_local',
    'a0bacc52b3b7200b0': 'review25_blind_proofs_bv',
    'a294d5a2c830e0e2f': 'review26_blind_proofs_stability',
    'abde24a61b43e210f': 'review27_blind_proofs_examples',
    'abaa55e6c3dbd2b69': 'review28_blind_proofs_bv_iteration',
    'a812fd66207fb4c22': 'review29_blind_proofs_assembly',
    'af2b854d9018c347d': 'review30_last_changes',
    'a60842eea0e23cb04': 'review31_blind_proofs_uniform',
    'a00cf5284be698d91': 'review32_blind_proofs_bv_structure',
    'a6e3edaf492c9916d': 'review33_last_changes_math',
    'a9bc7ea354ca1e6a2': 'review34_readme_coverage',
    'a36ca4fdcae5f667c': 'review35_blind_proofs_assembly_EFG',
    'ade3f8027eb63b1db': 'review36_final_documents',
    'a876cb52c76c5848d': 'review37_sections1-5',
    'ad889c7810584857b': 'review38_sections6-7-9-A',
    'a0e3d6a51ad8e0e04': 'review39_section8-B',
    'a140ab037f595e21f': 'test_one_word',
    'a19ef20257d115c00': 'review40_changes_v20',
    'aa18270c3740d73f1': 'review41_second_proof_test19',
    'a5ecc15f20577f931': 'review42_second_proof_test20',
    'a381b6e4c5b356ba7': 'review43_second_proofs_tests21_29',
    'a70d167e60564e495': 'review44_second_proofs_tests24_26',
    'a18ab2ecce365cc20': 'review45_changes_v21',
    'a320640ef922b5fba': 'lean_cone',
    'a4aa11002dd91b080': 'lean_potential',
    'a2e516c0d414a89ff': 'lean_gapbounds',
    'aec83470fdc1a5f6c': 'lean_step1',
    'a746f7185c83661fd': 'lean_step2',
    'a0ce34f85f982c31c': 'lean_step3',
    'a3f4d2acf3e75177e': 'lean_lukoh',
    'a546c09182690e463': 'lean_extbar',
    'a428821e82e080af2': 'lean_decay',
    'a7556845aebcafc1d': 'lean_early',
    'a62d928f314facc13': 'lean_final',
    'a0fce0f836ba0da65': 'review46_lean_statement',
    'adc9cca1d80a0ec15': 'lean_fgap',
    'a6579ee876cd87ccf': 'lean_fstep1',
    'aa28350cc69492aff': 'lean_fstep2',
    'a739f91bb85768493': 'lean_fbounds',
    'a86d74b24b3758003': 'lean_fphi',
    'aceb1fda797c592ed': 'lean_fdecay',
    'aafa644b91a66d414': 'lean_cfull',
    'af0c055cf93d9b395': 'lean_cfareqs',
    'a3e7816ebaa4435c7': 'lean_csigma',
    'aa23d638b7e4af063': 'lean_cpart',
    'adb56524fed232caa': 'lean_cpartdata',
    'a88b012f90eaa2b9f': 'lean_cexamples',
    'ac828964565a573c2': 'review47_lean_cauchy_statement',
    'a17714dc940f51c0a': 'lean_dcones',
    'a779823e21329bb8a': 'lean_dext',
    'a7d8c56c330866a6e': 'lean_dsmall',
    'a7fa5bc4642b50f8c': 'lean_iteru',
    'abc5e5c3683c55f94': 'lean_dcurv',
    'a85e9582c2b4b50c0': 'lean_dofdev',
    'ae4cdcf6f794cc0f1': 'lean_piecea',
    'a151e979d74db4980': 'lean_pieceb',
    'ae6f9e11204bec4f2': 'lean_piecec',
    'a58db9b05168d8d0e': 'lean_piecedj',
    'a7e3a0112f54cad3a': 'lean_piecee',
    'a321110998448d38c': 'lean_piecef',
    'a60ef9954811001d2': 'lean_pieceh',
    'aece24606f9b9a172': 'lean_piecei',
    'ab014f80cf0b277c5': 'lean_piecek',
    'a6677f5eabb39b330': 'review48_lean_critical_statement',
    'a3a8f4453a1dfec5e': 'lean_locpar',
    'a76138c931cdc2bc1': 'lean_locbasic',
    'ac95c4c82bdd8157f': 'lean_locv',
    'a2a9468b3e811bbdb': 'lean_loclip',
    'a578c55832471bed2': 'lean_locexist',
    'ad5854f0172735ad3': 'lean_locstab',
    'acac4427704e24afd': 'lean_locdomain',
    'af8ff2d9086a1a4f9': 'lean_locu1',
    'a578259ff1918ad0c': 'lean_locu2',
    'a60903417406a4467': 'lean_locu3_locmass',
    'a23e06f9642d0c9a8': 'lean_locunique',
    'a3f1e396c61099063': 'review49_lean_data_statement',
    'a99ba7eb80c9ec97d': 'review50_lean_documents',
    'ae76546c3fd3103b5': 'review51_last_changes_lean',
    'af430ffca60a1f893': 'review52_null_infinity',
    'aab2117becca0e51a': 'review53_last_changes',
    'a561e8ef7c0c1ac15': 'review54_reading_as_judge',
    'ae814f702de87f608': 'review55_problem_file',
    'a85bd3ffdaa9ce04d': 'review56_fall_off',
    'afe0d8f02dc045364': 'review57_geodesic_completeness',
    'af44c64fed192e8cc': 'review58_documents_geodesics',
    'a7e3e533011b8c7c6': 'review59_reading_as_judge',
    'a0619b79fbcf7c091': 'review60_lean_einstein',
    'a77cf9dde486690a5': 'review61_lean_curvature_documents',
    'a4757fd7001d6032e': 'review62_reading_as_judge',
    'a5f0eac93f1ffe815': 'review63_blind_proofs_coordinates',
    'ae763175662f22dbd': 'review64_blind_proofs_maximal',
    'abb6c6bd744b73f67': 'review65_coordinates_falloff',
    'ad4febfd0290697ae': 'review66_local_facts_final',
    'a34b5e700196ecc2b': 'review67_chain',
    'aa63e9314e67222a9': 'review68_second_proofs',
    'aacab988978ae2953': 'review69_blind_proofs_completeness',
    'ac13e1b716175b4b9': 'review70_changes_v30',
    'a87f200c618505623': 'review71_completeness_compared',
    'ab7e2459bb93fcb8b': 'review72_blind_proofs_centre',
    'afe3c74b74f491f9d': 'review73_centre_referee',
}
REPORT = {'review37_sections1-5': 'review37_sonnet_sections1-5', 'review38_sections6-7-9-A': 'review38_sonnet_sections6-7-9-A',
          'review39_section8-B': 'review39_sonnet_section8-B'}   # renamed by the main agent after the review
MODEL = {'test_one_word': 'claude-haiku-4-5'}   # the model recorded in that session; all others claude-opus-5-6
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
            '--problem', 'PC-16219', '--model', model, '--harness', 'Claude Code 2.1.358']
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
    if lab.startswith('review'):
        rep = REPORT.get(lab, lab)
        yield (f'This is the session of one subagent of the run (agent id {aid}), a fresh-context referee of the same model as '
               f'the main agent, from its brief (written by the main agent) to its last event; it wrote the report '
               f'reviews/{lab}.md of the run' + (' (the main agent renamed the file after the review)' if rep != lab else '') +
               ', and its final message is its summary. The main session is ../../session.jsonl.gz.')
    elif lab.startswith('lean_'):
        yield (f'This is the session of one subagent of the run (agent id {aid}), a helper of the same model as the main agent '
               'that wrote and compiled Lean files for the formal part of the proof, following a brief written by the main '
               'agent; its final message is its summary. The main session is ../../session.jsonl.gz.')
    else:
        yield (f'This is the session of one subagent of the run (agent id {aid}), a one-message test: the main agent asked it '
               'to answer with a single word and no tool; the session records the model Claude Haiku 4.5. It did no work on '
               'the problem. The main session is ../../session.jsonl.gz.')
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
    t = sum(v for k_, v in pp.items() if k_.startswith('time:'))
    if t:
        yield f'{t} deadline or due time(s) (of the milestones of the runner) were replaced by short markers.'
    if pp.get('cmdline_lines_removed'):
        yield (f'In {len(pp["cmdline_records"])} record(s) (process listings) the command line of the runner process was '
               'replaced by a marker.')


def build_sub(aid, lab):
    src = f'{TW}/subagents/agent-{aid}.redacted.jsonl.gz'
    if lab.startswith('review'):
        assert writes_report(src, REPORT.get(lab, lab)), (aid, lab)
    info = build(src, f'{TB}/work_{lab}', f'{TB}/trace/subagents/{lab}-{aid}',
                 lambda pp, n: sub_notes(pp, n, aid, lab), False, MODEL.get(lab, 'claude-opus-5-6'))
    info['agent_id'] = aid
    return lab, info


def main():
    shutil.rmtree(f'{TB}/trace', ignore_errors=True)
    allinfo = {}
    files = {os.path.basename(p)[len('agent-'):-len('.redacted.jsonl.gz')] for p in os.listdir(f'{TW}/subagents')}
    assert files == set(SUB) and len(set(SUB.values())) == len(SUB) == 123, (len(files), len(SUB))

    def main_notes(pp, n_agent):
        tm = sum(v for k, v in pp.items() if k.startswith('time:'))
        yield ('The session of the main agent of the run is included, from its first message (2026-12-30T07:37Z) to its last '
               'event (2027-01-01T07:31Z); the run then stopped by itself (07:33 UTC), and there was no restart. The runner '
               f'prompt (the first user message of the session file, {pp["runner_prompt_chars"]:,} characters) is not included as a '
               f'record. Each of the {pp["summaries"]} compaction summaries had a section that copies the user messages of the '
               f'session (the runner prompt and the Stop-hook messages); its body was replaced by a marker '
               f'({pp["summary_sec6_chars"]:,} characters in all), and so was the body of the section "Primary Request '
               f'and Intent", which restates the prompt ({pp["summary_intent_chars"]:,} characters in all); the same was done '
               f'in one tool output in which the agent printed its own last summary from its session file '
               f'({pp.get("summary_copy_sections_removed", 0)} sections, {pp.get("summary_copy_chars_removed", 0):,} characters). '
               f'In the rest of the summaries the deadline, due times, the prescribed cadence of status.json and restatements '
               f'of the prompt\'s target are replaced by short markers ({sum(v for k, v in pp.items() if k.startswith("para:"))} '
               f'places), and in all other records the deadline, the due times of the runner\'s milestones and the cadence '
               f'({tm} places). The body of each memory note that the run wrote ({pp.get("memo_bodies_removed", 0)} copies, '
               f'{pp.get("memo_chars_removed", 0):,} characters) is replaced by a marker, since the state note restates the '
               f'runner instructions; the first plan.md\'s line that restates a part of the runner instructions is replaced by a marker '
               f'({pp.get("pieces_removed", 0)} place). In the briefs and summaries the paragraphs that restate the '
               f'runner\'s rules for the session are replaced by a marker ({pp.get("net_paragraphs_removed", 0)} places, '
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
               f'{pp["focus_notes_removed"]} occurrences in the session file ({len(pp["focus_user_messages"])} user records with '
               'Stop-hook messages, and the hook\'s status records); the generic text of the hook messages is kept. Messages of the tool environment '
               'are kept as they are. '
               f'The {n_agent} subagents that the main agent launched (73 referees, 49 Lean helpers and one one-message test) are '
               'converted separately, in subagents/ of this folder; their briefs and final reports are also part of this session '
               'as tool calls and results.')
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
