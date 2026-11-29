"""Compare enlargement and control over the full 51,000-update protocol."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from analyze import summarize

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('expanded', type=Path)
parser.add_argument('control', type=Path)
parser.add_argument('output', type=Path)
args = parser.parse_args()
expanded, control = (json.loads(path.read_text()) for path in (args.expanded, args.control))
assert expanded['size'] == control['size'] == 128
before, expanded_before = ([f for f in run['frames'] if f['stage'] == 'before']
                           for run in (control, expanded))
assert before == expanded_before and [f['step'] for f in before] == list(range(1001))
assert all(f['NS'] == 12 and f['TS'] == 20 for f in before)
cols = ['condition', 'start', 'end', 'stride', 'pairs', 'span_x', 'span_y',
        'angle', 'gain', 'cw_fraction', 'ccw_fraction', 'final_mass', 'outcome']
jobs = []
for stride in (5, 10):
    for start, end in [(0, 1000), *((step, step+200) for step in range(0, 1000, 200))]:
        jobs.append(('before', start, end, stride, before[start:end+1:stride]))
for condition, radius, record in [('expanded', 24, expanded), ('control', 12, control)]:
    measured = [f for f in record['frames'] if f['stage'] in ('event', 'after')]
    assert [f['step'] for f in measured] == list(range(1000, 51001, 5))
    assert all(f['NS'] == radius and f['TS'] == 20 for f in measured)
    for start in range(1000, 51000, 1000):
        offset = (start-1000)//5
        jobs.append((condition, start, start+1000, 10, measured[offset:offset+201:2]))

with args.output.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=cols)
    writer.writeheader()
    counts = Counter()
    for condition, start, end, stride, frames in jobs:
        row = summarize(dict(size=128, start=start, dwell=0, method=condition,
                             frames=[f['cells'] for f in frames]))
        row.update(condition=condition, end=end, stride=stride, pairs=len(frames)-1)
        writer.writerow({k: round(row[k], 5) if isinstance(row.get(k), float) else row.get(k, '')
                         for k in cols})
        out.flush()
        counts[condition, row['outcome']] += 1
    print(dict(counts))
