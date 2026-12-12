# SPDX-License-Identifier: LicenseRef-XNN-Proprietary
"""Check the supplied extracts and aggregate arithmetic with Python 3."""
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name('evidence.json').read_text(encoding='utf8'))
def check(ok):
    if not ok: raise ValueError('inconsistent records')
sets=[]
for r in d['releases']:
    rows=r['errors']
    keys={(x['series'],x['date']) for x in rows}
    check(len(rows)==len(keys)==r['projection']==r['corrected']==71)
    check(len({x['date'] for x in rows})==70)
    check(all(-x['projection']==x['pair']==x['online']==x['reference'] in (-1,1) for x in rows))
    check(sum(g['rows'] for g in r['series'])==r['rows']==7416)
    for g in r['series']:
        check(sum(x['series']==g['series'] for x in rows)==g['errors'])
    sets.append(keys)
check(len(sets[0]&sets[1])==67)
grids=d['grids']
check([g['hour'] for g in grids]==[0,6,12,18])
for k,n in [('rows',44400120),('blocks',5029696),('singletons',2022632)]:
    check(sum(g[k] for g in grids)==d['totals'][k]==n)
for method,n in [('projection',472785),('j2000',11)]:
    check(sum(g[method]['base'] for g in grids)==n==d['totals'][method])
    check(all(g[method]['vote']==g[method]['ties']==0 for g in grids))
for b in d['local_blocks']:
    idx=b['jd']-b['start']
    votes=[x*y for x,y in zip(b['raw'],b['polarity'])]
    check(votes==b['vote'] and len(votes)==13 and votes.count(1)==12 and votes[idx]==-1)
    for omit in [False,True]:
        tally=sum(votes)-(votes[idx] if omit else 0)
        check(tally!=0)
        check([p*(1 if tally>0 else -1) for p in b['polarity']]==b['output'])
m=d['mass']
for key in ['cubic','fit','extended']:
    check(round(1e6*(m[key]/m['reference']-1),3)==m[key+'Ppm'])
print('Passed: 142 corrected records, four grid summaries, two 13-noon blocks, three mass offsets.')
