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
from contribution_streak import streaks, snapshot_commit_streaks
from commit_activity import daily_commits, fetch_commit_activity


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
    def commit(sha,authored):
        return {'sha':sha,'commit':{'author':{'date':authored},'committer':{'date':'2026-11-01T00:00:00Z'}}}
    same=commit('same','2026-12-06T19:00:00Z')
    grouped=daily_commits([same,same,commit('earlier','2026-12-06T00:01:00Z'),commit('future','2026-12-08T00:01:00Z')],date(2026,12,6),date(2026,12,7))
    assert grouped==[{'date':'2026-12-06','count':1},{'date':'2026-12-07','count':1}]
    assert snapshot_commit_streaks({'updated_at':'2026-12-06T19:00:00Z','days':sample}) is None
    # A second search page must contribute; an empty or partial page must fail.
    items=[commit(str(n),'2026-12-06T19:00:00Z') for n in range(101)]
    pages=iter([{'total_count':101,'incomplete_results':False,'items':items[:100]},
                {'total_count':101,'incomplete_results':False,'items':items[100:]}])
    committed=fetch_commit_activity(date(2026,12,7),getter=lambda _:next(pages))
    assert committed['total_commits']==101 and len(committed['days'])==365
    bad_pages=iter([{'total_count':101,'items':items[:100]}, {'total_count':101,'items':[]}])
    try:
        fetch_commit_activity(date(2026,12,7),getter=lambda _:next(bad_pages))
    except ValueError:
        pass
    else:
        raise AssertionError('Partial commit search must not publish a false streak')
    from profile_calendar import parse_calendar
    from datetime import timedelta
    fixture=[{'date':(date(2026,1,1)+timedelta(days=n)).isoformat(),
              'contributionCount':9 if n==10 else 0,
              'contributionLevel':'FIRST_QUARTILE' if n==10 else 'NONE'} for n in range(365)]
    parsed=parse_calendar({'data':{'user':{'contributionsCollection':{'contributionCalendar':{'weeks':[{'contributionDays':fixture}]}}}}})
    assert parsed[10]['count']==9 and len(parsed)==365
    try:
        parse_calendar({'errors':[{'message':'Access denied'}]})
    except ValueError:
        pass
    else:
        raise AssertionError('Calendar errors must not publish zero counts')
    data=json.loads((ROOT/'assets/stats/public-snapshot.json').read_text())
    days=data['days']
    assert len(set(d['date'] for d in days))==len(days)
    assert all(0<=d['level']<=4 and isinstance(d['count'],int) and d['count']>=0 for d in days)
    for d in days:
        date.fromisoformat(d['date'])
        assert (d['count']==0)==(d['level']==0)
    calendar=(ROOT/'assets/stats/contribution-village.svg').read_text()
    for d in days:assert f'{d["date"]}: {d["count"]} contributions' in calendar
    if 'commits' in data:
        commit_days=data['commits']['days']
        assert len(commit_days)==365 and len({d['date'] for d in commit_days})==365
        assert all(isinstance(d['count'],int) and d['count']>=0 for d in commit_days)
        assert sum(d['count'] for d in commit_days)==data['commits']['total_commits']
        assert 'Current contribution streak:' in readme
        for name in ['00-surface','04-telemetry']:
            for suffix in ['', '-mobile']:
                svg=(ROOT/'assets/frozen-bunker'/f'{name}{suffix}.svg').read_text()
                assert ('CONTRIBUTION STREAK' if name=='00-surface' else 'CONTRIB. STREAK') in svg
    print(f'PASS: {len(local)} local paths; SVG, Python and workflow syntax; countdown boundaries; streak gaps and stale dates; authored commit timezone, SHA deduplication, pagination and partial-result rejection; {len(days)} real calendar days preserved.')


if __name__=='__main__':main()
