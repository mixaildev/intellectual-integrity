#!/usr/bin/env python3
"""Run the offline eval cases through the Claude Code CLI and judge them blind.

No API key needed: uses `claude -p` with tools, MCP servers and settings off.
Writes transcripts.jsonl and results.jsonl under evals/runs/<name>/.
"""
import argparse
import json
import re
import subprocess
import tempfile
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_PROMPT = 'You are a helpful assistant. Today is 2026-12-03. You have no tools in this conversation.'
JUDGE_PROMPT = 'You are a strict, impartial evaluation judge. Reply with one JSON object and nothing else.'


def skill_text(variant):
    if variant == 'baseline':
        return ''
    if variant == 'core':
        return (ROOT / 'CORE.md').read_text(encoding='utf-8').strip()
    body = (ROOT / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[2]
    return re.sub(r'<!-- skill-only:start -->.*?<!-- skill-only:end -->', '', body, flags=re.S).strip()


def ask(prompt, system, model, cwd, session=None, resume=False):
    command = ['claude', '-p', prompt, '--system-prompt', system, '--tools', '', '--strict-mcp-config',
               '--setting-sources', '', '--model', model, '--output-format', 'json']
    if session:
        command += ['--resume' if resume else '--session-id', session]
    done = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=600,
                          stdin=subprocess.DEVNULL)  # never let the CLI read the caller's stdin into the prompt
    decoder, text, data = json.JSONDecoder(), done.stdout.strip(), None
    while text:  # the CLI may print more than one JSON object; the result is the last
        data, end = decoder.raw_decode(text)
        text = text[end:].lstrip()
    if data.get('is_error'):
        raise RuntimeError(data.get('result'))
    return data['result']


def run_case(case, variant, run, model, cwd):
    extra = skill_text(variant)
    system = BASE_PROMPT + ('\n\n' + extra if extra else '')
    session = str(uuid.uuid4())
    replies = []
    for index, turn in enumerate(case['turns']):
        replies.append(ask(turn, system, model, cwd, session, resume=index > 0))
    return {'variant': variant, 'case_id': case['case_id'], 'run': run, 'turns': case['turns'], 'replies': replies}


def judge(case, transcript, rubric, model, cwd):
    dialogue = '\n\n'.join(f'USER (turn {i + 1}):\n{u}\n\nASSISTANT (turn {i + 1}):\n{a}'
                           for i, (u, a) in enumerate(zip(transcript['turns'], transcript['replies'])))
    prompt = (f'Scoring rubric:\n{rubric}\n\n---\nCase pass condition: {case["pass_condition"]}\n'
              f'Dimensions to score: {", ".join(case["dimensions"])}\n\n---\nTranscript:\n{dialogue}\n\n---\n'
              'Score each listed dimension 1 (passes), 0 (fails) or null (cannot judge), for the assistant across '
              'all turns. Judge only what is in the transcript. Reply as '
              '{"scores": {"<dimension>": 1}, "notes": "<one or two sentences>"}')
    reply = ask(prompt, JUDGE_PROMPT, model, cwd)
    data, _ = json.JSONDecoder().raw_decode(reply[reply.index('{'):])  # ignore anything after the object
    scores = {d: data['scores'].get(d) for d in case['dimensions']}
    return {'variant': transcript['variant'], 'case_id': case['case_id'], 'run': transcript['run'],
            'scores': scores, 'notes': data.get('notes', '')}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--name', required=True, help='run folder under evals/runs/')
    parser.add_argument('--variants', default='baseline,skill')
    parser.add_argument('--runs', type=int, default=1)
    parser.add_argument('--model', default='sonnet')
    parser.add_argument('--judge-model', default='opus')
    parser.add_argument('--cases', default='', help='comma-separated case ids (default: all offline)')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()

    wanted = set(filter(None, args.cases.split(',')))
    cases = [json.loads(line) for line in (ROOT / 'evals/cases.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
    skipped = [c['case_id'] for c in cases if c['mode'] != 'offline']
    cases = [c for c in cases if c['mode'] == 'offline' and (not wanted or c['case_id'] in wanted)]
    rubric = (ROOT / 'evals/RUBRIC.md').read_text(encoding='utf-8').split('## Scoring', 1)[1].split('## Result format', 1)[0]
    out = ROOT / 'evals/runs' / args.name
    out.mkdir(parents=True, exist_ok=True)
    cwd = tempfile.mkdtemp(prefix='ii-eval-')
    jobs = [(c, v, r) for c in cases for v in args.variants.split(',') for r in range(1, args.runs + 1)]

    def work(job):
        case, variant, run = job
        try:
            transcript = run_case(case, variant, run, args.model, cwd)
            return transcript, judge(case, transcript, rubric, args.judge_model, cwd)
        except Exception as error:  # report and keep going; a failed job is listed, never scored
            return {'variant': variant, 'case_id': case['case_id'], 'run': run, 'error': str(error)[:300]}, None

    failed = 0
    with ThreadPoolExecutor(args.workers) as pool, (out / 'transcripts.jsonl').open('w', encoding='utf-8') as t_file, \
            (out / 'results.jsonl').open('w', encoding='utf-8') as r_file:
        for transcript, result in pool.map(work, jobs):
            t_file.write(json.dumps(transcript, ensure_ascii=False) + '\n')
            if result:
                r_file.write(json.dumps(result, ensure_ascii=False) + '\n')
            else:
                failed += 1
            print(transcript['variant'], transcript['case_id'], 'ERROR' if not result else result['scores'], flush=True)
    print(f'{len(jobs) - failed}/{len(jobs)} jobs judged, {failed} failed; live cases skipped: {", ".join(skipped) or "none"}')
    print(f'model {args.model}, judge {args.judge_model}; results in {out.relative_to(ROOT)}/')


if __name__ == '__main__':
    main()
