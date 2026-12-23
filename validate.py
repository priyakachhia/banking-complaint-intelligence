"""Recalculate the dashboard metrics from the frozen CFPB extract."""
from collections import Counter
import csv
import gzip
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / 'US_State_Hex_Grid.csv').open(encoding='utf-8-sig') as grid:
    states = {r['State Code'] for r in csv.DictReader(grid)}
assert len(states) == 51
ids = set()
issues, companies, months, responses = (Counter() for _ in range(4))
closed, noncash = Counter(), Counter()
timely = mapped = 0
with gzip.open(root / 'Financial_Pulse_Banking.csv.gz', 'rt', encoding='utf-8-sig') as data:
    for row in csv.DictReader(data):
        key = row['Complaint ID']
        assert key and key not in ids
        ids.add(key)
        day, product = row['Date received'], row['Product']
        assert '2025-01-01' <= day <= '2026-12-20'
        months[day[:7]] += 1
        issues[row['Issue']] += 1
        companies[row['Company']] += 1
        mapped += row['State'] in states
        timely += int(row['Timely'])
        status = row['Company response to consumer']
        responses[status] += 1
        assert int(row['Closed']) == status.startswith('Closed')
        assert int(row['Monetary Relief']) == (status == 'Closed with monetary relief')
        closed[product] += int(row['Closed'])
        noncash[product] += status == 'Closed with non-monetary relief'

n = len(ids)
assert (n, mapped, timely) == (361731, 357692, 359008)
assert responses == {'Closed with explanation': 266903, 'Closed with monetary relief': 46647,
                     'Closed with non-monetary relief': 36134, 'In progress': 11607,
                     'Untimely response': 440}
print(f"{n:,} complaints | {timely/n:.2%} timely | {46647/sum(closed.values()):.2%} monetary relief")
print(f"Pending: {responses['In progress']:,} | Outside grid: {n-mapped:,}")
a, b = [[months[f'{year}-{m:02}'] for m in range(1, 10)] for year in (2025, 2026)]
assert (sum(a), sum(b)) == (131963, 143202)
assert all(y > x for x, y in zip(a[1:], b[1:]))
print(f"Jan: {b[0]-a[0]:+,} | Feb–Sep: {sum(b[1:])-sum(a[1:]):+,} | Growth: {sum(b)/sum(a)-1:+.2%}")
assert sum(v for _, v in companies.most_common(10)) == 220224
assert closed == {'Checking or savings account': 168463, 'Credit card': 181221}
for product in closed:
    print(f"{product}: {noncash[product]/closed[product]:.1%} non-monetary relief")
counts = sorted(issues.values(), reverse=True)
assert len(counts) == 21 and sum(counts[:2]) == 150508
assert sum(counts[:8]) < .8*n <= sum(counts[:9]) == 291784
print(f"Top two: {sum(counts[:2])/n:.2%} | Top nine: {sum(counts[:9])/n:.2%}")
