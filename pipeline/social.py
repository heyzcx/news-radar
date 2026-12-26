from datetime import datetime, timezone, timedelta
from threading import Lock
from urllib.parse import urlsplit
from sources import item

_lock = Lock()
_snapshots = {}


def snapshot(get, url):
    with _lock:
        if url not in _snapshots:
            _snapshots[url] = get(url).json()['boards']
        return _snapshots[url]


def social(get, key, name, host):
    for url in ('https://solarhell.github.io/hot-search-crawler/latest.json',
                'https://raw.githubusercontent.com/solarhell/hot-search-crawler/master/data/latest-hourly.json'):
        try:
            board = next(b for b in snapshot(get, url) if b['platform']==key and b['ok'])
            stamp = datetime.fromisoformat(board['fetched_at'])
            age = datetime.now(timezone.utc) - stamp
            if not timedelta(minutes=-5) <= age <= timedelta(hours=6):
                continue
            rows = [item(name, "热搜", r['title'], r['url'], r.get('hot'), '', '')
                    for r in board['items'] if urlsplit(r['url']).hostname == host
                    and r['url'].startswith('https://') and r.get('title')]
            if rows:
                return rows, stamp.isoformat(timespec='seconds')
        except (StopIteration, KeyError, ValueError, OSError, TypeError):
            continue
    raise ValueError('no recent public ranking')

