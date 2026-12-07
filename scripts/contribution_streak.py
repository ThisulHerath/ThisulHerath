"""Daily streak helpers for separate public contribution and commit calendars."""
from datetime import date, datetime, timedelta, timezone

COLOMBO = timezone(timedelta(hours=5, minutes=30))


def streaks(days, as_of):
    counts = {date.fromisoformat(d['date']): d['count'] for d in days
              if date.fromisoformat(d['date']) <= as_of}
    # A day still in progress does not end yesterday's active streak.
    end = as_of if counts.get(as_of, 0) else as_of - timedelta(days=1)
    current, cursor = 0, end
    while counts.get(cursor, 0) > 0:
        current += 1
        cursor -= timedelta(days=1)
    best = run = 0
    previous = None
    for day, count in sorted(counts.items()):
        run = (run + 1 if previous == day - timedelta(days=1) else 1) if count else 0
        best = max(best, run)
        previous = day
    return {'current': current, 'best': best,
            'start': (end - timedelta(days=current-1)).isoformat() if current else None,
            'end': end.isoformat() if current else None,
            'as_of': as_of.isoformat()}


def snapshot_streaks(data):
    # The label and results always share the same snapshot, including offline builds.
    as_of = datetime.fromisoformat(data['updated_at']).astimezone(COLOMBO).date()
    return streaks(data['days'], as_of)


def snapshot_commit_streaks(data):
    """Unavailable on older caches; never relabel contributions as commits."""
    if 'commits' not in data:
        return None
    as_of = datetime.fromisoformat(data['updated_at']).astimezone(COLOMBO).date()
    return streaks(data['commits']['days'], as_of)
