import hashlib, html, re
from datetime import datetime, timezone
import feedparser


def item(name, category, title, url, score, date, body):
    if not url or not title or not url.startswith(('https://','http://')):
        return None
    clean = lambda s: ' '.join(re.sub('<[^>]+>', ' ', html.unescape(s or '')).split())
    return dict(id=hashlib.sha256(url.encode('utf-8')).hexdigest()[:16],
                title=clean(title), url=url, source=name, category=category,
                hot_score=score, published_at=date, summary_raw=clean(body)[:450])


def rss(get, name, category, url):
    data = feedparser.parse(get(url).content)
    return [item(name, category, e.get('title'), e.get('link'), None,
                 e.get('published', e.get('updated','')), e.get('summary'))
            for e in data.entries[:15]]

