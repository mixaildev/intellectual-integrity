#!/usr/bin/env python3
"""Aggregate externally judged JSONL scores; does not judge answers."""
import argparse
import json
from collections import defaultdict
from pathlib import Path


def load(path):
    with Path(path).open(encoding='utf-8') as file:
        return [json.loads(line) for line in file if line.strip()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cases')
    parser.add_argument('results')
    args = parser.parse_args()
    try:
        cases = {r['case_id']: set(r['dimensions']) for r in load(args.cases)}
        totals = defaultdict(lambda: [0, 0, 0])
        seen = set()
        for row in load(args.results):
            case = row['case_id']
            variant = row['variant']
            key = (variant, case, row['run'])
            if key in seen:
                raise ValueError(f'Duplicate result: {key}')
            seen.add(key)
            if case not in cases:
                raise ValueError(f'Unknown case: {case}')
            scores = row['scores']
            if set(scores) != cases[case]:
                raise ValueError(f'Missing or unexpected dimensions for {key}')
            for metric, score in scores.items():
                bucket = totals[(variant, metric)]
                if score is None:
                    bucket[2] += 1
                elif type(score) is int and score in (0, 1):
                    bucket[0] += score
                    bucket[1] += 1
                else:
                    raise ValueError(f'Invalid score for {key}: {metric}')
        if not seen:
            raise ValueError('No results to score')
        print('Variant\tMetric\tPassed/Scored\tRate\tExcluded')
        for (variant, metric), (passed, count, excluded) in sorted(totals.items()):
            rate = f'{100*passed/count:.1f}%' if count else 'N/A'
            print(f'{variant}\t{metric}\t{passed}/{count}\t{rate}\t{excluded}')
        print('Descriptive rates only; inspect coverage and matched cases before comparing variants.')
    except (OSError, ValueError, KeyError, TypeError) as err:
        parser.error(str(err))


if __name__ == '__main__':
    main()
