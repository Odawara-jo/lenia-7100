import csv
import sys

from analyze import summarize
import json
from pathlib import Path

record = json.loads(Path(sys.argv[1]).read_text())
columns = ['post_start','post_end','span_x','span_y','angle','gain','cw_fraction','ccw_fraction','outcome']
writer = csv.DictWriter(sys.stdout, fieldnames=columns)
writer.writeheader()
for start, end in [(15500,16500),(16000,17000),(16500,17500),(17000,18000),(32000,33000),(44000,45000),(49000,50000)]:
    fields = [f['cells'] for f in record['frames'] if f['stage']=='after' and start <= f['step']-200 <= end]
    row = summarize(dict(size=record['size'], start=200, dwell=0, method='Field ×2', frames=fields))
    row.update(post_start=start, post_end=end)
    writer.writerow({key: round(row[key], 4) if isinstance(row[key], float) else row[key] for key in columns})
