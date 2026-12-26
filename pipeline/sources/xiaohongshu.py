import re
from datetime import datetime, timedelta, timezone
from social import social
from . import item

NAME = "小红书"
ARCHIVE = "https://xtikapi.com/zh/trends/xiaohongshu"
# Known frozen ranking, repeated with identical scores over multiple weeks.
FROZEN = [("用万能旅行拍照姿势美美出片",9475000),("耗时三年拍下古诗词里的中国",9348000)]


def current(rows, stamp, now):
    signature = [(r["title"],r["hot_score"]) for r in rows[:2]]
    age = now - datetime.fromisoformat(stamp)
    return len(rows)>=5 and signature != FROZEN and timedelta(minutes=-5)<=age<timedelta(hours=2)


def archive(get, now):
    page = get(ARCHIVE).content.decode("utf-8")
    date = re.search(r'北京时间 (\d{4}-\d\d-\d\d \d\d:\d\d) 抓到',page)
    stamp = datetime.strptime(date[1],"%Y-%m-%d %H:%M").replace(tzinfo=now.tzinfo)
    if not timedelta(minutes=-5)<=now-stamp<timedelta(hours=30):
        raise ValueError("stale RedNote archive")
    rows = []
    for block in page.split("</li>"):
        link = re.search(r'<a href="(https://www\.xiaohongshu\.com/search_result\?keyword=[^"]+)"[^>]*>([^<]+)</a>',block)
        if not link:
            continue
        score = re.search(r'>([\d.]+)万</span>',block)
        rows.append(item(NAME,"日榜",link[2],link[1],round(float(score[1])*10000) if score else None,"",""))
    if len(rows)<5:
        raise ValueError("incomplete RedNote archive")
    return rows, stamp.isoformat()


def fetch(get):
    now = datetime.now(timezone(timedelta(hours=8)))
    try:
        rows, stamp = social(get, "xiaohongshu", NAME, "www.xiaohongshu.com")
        if current(rows,stamp,now):
            return rows, stamp
    except ValueError:
        pass
    return archive(get,now)

