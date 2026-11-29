import csv
import json
import sys
from pathlib import Path

from analyze import summarize

record = json.loads(Path(sys.argv[1]).read_text())
assert all(frame['NS'] == 12 for frame in record['frames'])
assert all(frame['TS'] == 20 for frame in record['frames'])
before = {frame['step']: frame['cells'] for frame in record['frames'] if frame['stage'] == 'before'}
control = {frame['step']: frame['cells'] for frame in record['frames'] if frame['stage'] == 'after'}
windows = [
    *[('before', start, end, stride, before) for stride in (10, 5)
      for start, end in ((0, 200), (0, 100), (100, 200))],
    *[('control', start+200, end+200, 10, control) for start, end in (
        (15500,16500),(16000,17000),(16500,17500),(17000,18000),
        (32000,33000),(44000,45000),(49000,50000)
    )],
]
columns = ['phase', 'start', 'end', 'stride', 'pairs', 'span_x', 'span_y', 'angle', 'gain',
           'cw_fraction', 'ccw_fraction', 'outcome']
writer = csv.DictWriter(sys.stdout, fieldnames=columns)
writer.writeheader()
for phase, start, end, stride, values in windows:
    frames = [values[step] for step in range(start, end+1, stride)]
    row = summarize(dict(size=record['size'], start=start, dwell=0, method='Unscaled', frames=frames))
    row.update(phase=phase, start=start, end=end, stride=stride, pairs=len(frames)-1)
    writer.writerow({key: round(row[key], 4) if isinstance(row.get(key), float) else row.get(key, '')
                     for key in columns})
    sys.stdout.flush()
