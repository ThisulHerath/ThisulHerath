"""Public authored commits, grouped by calendar day in Asia/Colombo.

GitHub commit search covers default branches. Search results are fully paged,
deduplicated by SHA, and rejected if incomplete; contribution counts are never
used as a substitute for commit counts.
"""
from collections import Counter
from datetime import datetime, timedelta
from urllib.parse import urlencode

from contribution_streak import COLOMBO
from update_telemetry import get


def daily_commits(items, start, end):
    counts, seen = Counter(), set()
    for item in items:
        if item['sha'] in seen:
            continue
        seen.add(item['sha'])
        timestamp = datetime.fromisoformat(item['commit']['author']['date'].replace('Z', '+00:00'))
        if timestamp.tzinfo is None:
            raise ValueError('Commit author date has no timezone')
        day = timestamp.astimezone(COLOMBO).date()
        if start <= day <= end:
            counts[day] += 1
    return [{'date': (start + timedelta(days=n)).isoformat(),
             'count': counts[start + timedelta(days=n)]}
            for n in range((end-start).days+1)]


def fetch_commit_activity(as_of, getter=get):
    start = as_of - timedelta(days=364)

    def collect(lo, hi):
        query = f'author:ThisulHerath is:public author-date:{lo}..{hi}'
        def page(number):
            return getter('search/commits?' + urlencode({
                'q': query, 'per_page': 100, 'page': number,
                'sort': 'author-date', 'order': 'asc'}))
        first = page(1)
        total = first['total_count']
        if first.get('incomplete_results') or total > 1000:
            if lo == hi:
                raise ValueError('Incomplete commit search on ' + str(lo))
            mid = lo + (hi-lo)//2
            return collect(lo, mid) + collect(mid+timedelta(days=1), hi)
        items = list(first['items'])
        for number in range(2, (total+99)//100+1):
            result = page(number)
            if result.get('incomplete_results') or result['total_count'] != total:
                raise ValueError('Commit search changed or was incomplete during pagination')
            items.extend(result['items'])
        if len(items) != total:
            raise ValueError('Incomplete commit search page sequence')
        return items

    # Expand UTC search boundaries, then filter exact Colombo dates locally.
    items = collect(start-timedelta(days=1), as_of+timedelta(days=1))
    days = daily_commits(items, start, as_of)
    source = 'https://github.com/search?' + urlencode({
        'q': f'author:ThisulHerath is:public author-date:{start-timedelta(days=1)}..{as_of+timedelta(days=1)}',
        'type': 'commits'})
    return {'source': source, 'scope': 'Public authored commits on default branches',
            'timezone': 'Asia/Colombo', 'days': days,
            'total_commits': sum(d['count'] for d in days)}
