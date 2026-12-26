from urllib.parse import quote
from . import item

NAME = "B站"


def fetch(get):
    feed = get("https://s.search.bilibili.com/main/hotword?limit=30").json()
    if feed.get('code') != 0:
        raise ValueError('Bilibili hot search unavailable')
    return [item(NAME, "视频", r['keyword'],
                 "https://search.bilibili.com/all?keyword="+quote(r['keyword'], safe=''),
                 r.get("heat_score"), "", "") for r in feed["list"]
            if r.get("keyword") and str((r.get('stat_datas') or {}).get('is_commercial',0)) != '1']


