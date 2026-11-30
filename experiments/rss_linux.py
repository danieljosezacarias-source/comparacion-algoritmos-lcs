"""Medición complementaria del pico RSS de procesos nuevos (Linux)."""
import csv
import json
import subprocess
import sys
from pathlib import Path
from lcs import ALGORITHMS, is_subsequence

ROOT = Path(__file__).resolve().parents[1]

def worker():
    import resource
    algorithm, x, y = json.load(sys.stdin)
    before = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = ALGORITHMS[algorithm](x, y)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert is_subsequence(result, x) and is_subsequence(result, y)
    print(json.dumps({'baseline_peak_kib': before, 'peak_rss_kib': peak,
                      'lcs': len(result)}))

def run():
    if not sys.platform.startswith('linux'):
        raise SystemExit('Esta medición complementaria requiere Linux.')
    data = json.loads((ROOT / 'datasets/inputs.json').read_text())
    d = next(z for z in data if z['id'] == 'R1000')
    rows = []
    for algorithm in 'BC':
        for repetition in range(1, 4):
            record = {'dataset': d['id'], 'algorithm': algorithm, 'rep': repetition,
                      'status': 'OK', 'baseline_peak_kib': '', 'peak_rss_kib': '', 'lcs': ''}
            try:
                result = subprocess.run([sys.executable, '-m', 'experiments.rss_linux', 'worker'],
                    input=json.dumps([algorithm, d['x'], d['y']]), text=True,
                    capture_output=True, timeout=5, cwd=ROOT, check=True)
                record.update(json.loads(result.stdout))
            except subprocess.TimeoutExpired:
                record['status'] = 'TIMEOUT'
            rows.append(record)
    with (ROOT / 'results/rss_linux.csv').open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0]); writer.writeheader(); writer.writerows(rows)

if __name__ == '__main__':
    worker() if sys.argv[-1] == 'worker' else run()
