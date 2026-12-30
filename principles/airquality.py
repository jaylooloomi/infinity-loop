"""Convert the pinned R airquality CSV to the example study on stdout."""
import csv
import json
import sys

url = 'https://github.com/vincentarelbundock/Rdatasets/blob/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/datasets/airquality.csv'
cases = []
with open(sys.argv[1], newline='') as f:
    for r in csv.DictReader(f):
        if not r['Ozone']:
            continue
        cases.append(dict(id=r['rownames'], source='ny', group=r['Month'],
                          split='train' if int(r['Month']) <= 7 else 'test',
                          x={'temp_F': int(r['Temp']), 'wind_mph': float(r['Wind'])},
                          y=int(int(r['Ozone']) > 50)))
print(json.dumps(dict(domain='NYC air quality', target='Ozone above 50 ppb',
    scope='New York, May–September 1973. Same-day association only.',
    limits='Missing ozone days excluded. Months differ, days are correlated. No causal or advance forecast claim.',
    method='R airquality. May–July for discovery, August–September held out. Compare wind and temperature. 50 ppb is an exploratory cutoff, not a health standard.',
    sources={'ny':url}, cases=cases)))
