"""Check assets, README destinations, calendar semantics and countdown edges."""
from datetime import date, datetime
from pathlib import Path
from unittest.mock import patch
import ast
import json
import re
import xml.etree.ElementTree as ET
import yaml

from north_pole import ROOT
from update_seasonal import countdown, COLOMBO, CalendarParser
from contribution_streak import streaks


def main():
    readme=(ROOT/'README.md').read_text(encoding='utf-8')
    local=re.findall(r'(?:src|srcset)="(\./[^"]+)"',readme)
    local+=re.findall(r'\]\((\./[^)]+)\)',readme)
    for ref in local:assert (ROOT/ref).exists(),ref
    assert not re.search(r'<(?:script|iframe|canvas)\b|\bonclick=',readme)
    for folder in ['christmas','projects','stats','characters','winter-ops','frozen-bunker']:
        for src in (ROOT/'assets'/folder).glob('*.svg'):
            svg=ET.parse(src).getroot()
            for node in svg.iter():
                tag=node.tag.split('}')[-1]
                assert tag not in ['script','foreignObject']
                if tag=='image':
                    assert folder=='frozen-bunker' and node.get('href','').startswith('data:image/jpeg;base64,')
            assert len(svg.findall('{http://www.w3.org/2000/svg}title'))==1
    for src in (ROOT/'scripts').glob('*.py'):ast.parse(src.read_text(encoding='utf-8-sig'))
    for src in (ROOT/'.github/workflows').glob('*.yml'):
        workflow=yaml.load(src.read_text(encoding='utf-8-sig'),Loader=yaml.BaseLoader)
        assert 'on' in workflow and 'jobs' in workflow
    with patch('update_seasonal.write'):
        assert countdown(date(2026,12,1))[0]==24
        assert countdown(date(2026,12,24))[0]==1
        assert countdown(date(2026,12,25))[1].startswith('Merry Christmas!')
        assert countdown(date(2026,12,26))[0]==364
    assert datetime.fromisoformat('2026-12-24T18:30:00+00:00').astimezone(COLOMBO).date()==date(2026,12,25)
    sample=[{'date':f'2026-12-{day:02d}','count':count}
            for day,count in [(1,1),(2,2),(3,3),(4,0),(5,1),(6,2),(7,0)]]
    assert streaks(sample,date(2026,12,7))=={'current':2,'best':3,'start':'2026-12-05','end':'2026-12-06','as_of':'2026-12-07'}
    assert streaks(sample,date(2026,12,6))['current']==2
    assert streaks(sample,date(2026,12,8))['current']==0
    assert streaks([sample[0],sample[2]],date(2026,12,3))['best']==1
    assert streaks([],date(2026,12,7))['current']==0
    assert streaks(sample,date(2026,12,2))['best']==2
    data=json.loads((ROOT/'assets/stats/public-snapshot.json').read_text())
    days=data['days']
    assert len(set(d['date'] for d in days))==len(days)
    assert all(0<=d['level']<=4 and isinstance(d['count'],int) and d['count']>=0 for d in days)
    for d in days:
        date.fromisoformat(d['date'])
        assert (d['count']==0)==(d['level']==0)
    calendar=(ROOT/'assets/stats/contribution-village.svg').read_text()
    for d in days:assert f'{d["date"]}: {d["count"]} contributions' in calendar
    print(f'PASS: {len(local)} local paths; SVG, Python and workflow syntax; countdown boundaries; current/best streaks, incomplete day, gaps, stale dates; {len(days)} real calendar days preserved.')


if __name__=='__main__':main()
