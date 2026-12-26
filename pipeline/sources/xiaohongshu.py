import re
from datetime import datetime, timedelta, timezone
from social import social
from . import item

NAME = "小红书"
ARCHIVE = "https://xtikapi.com/zh/trends/xiaohongshu"
# Known frozen ranking, repeated with identical scores over multiple weeks.
FROZEN = {
    ("用万能旅行拍照姿势美美出片",9475000), ("耗时三年拍下古诗词里的中国",9348000),
    ("我拍到了海鸥雨",9032000), ("超日常美食教程速来get",8860000),
    ("定格这一刻的日照金山",8711000), ("你可以永远相信赛里木湖的美景",7831000),
}


def usable(rows):
    rows = rows[:15]
    pairs = {(r["title"], r["hot_score"]) for r in rows}
    return (len(rows)>=5 and len({r['url'] for r in rows}) == len(rows)
            and len({r['title'] for r in rows}) == len(rows) and len(FROZEN & pairs)<2)


def current(rows, stamp, now):
    age = now - datetime.fromisoformat(stamp)
    return usable(rows) and timedelta(minutes=-5)<=age<timedelta(hours=2)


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


def onefeed(get,now):
    url = "https://onefeedapi.com/zh/tools/hot-search/xiaohongshu/"
    page = get(url).content.decode("utf-8")
    date = re.search(r"采集于 (\d{4}年\d{1,2}月\d{1,2}日 \d\d:\d\d)",page)
    if not date:
        raise ValueError("missing collection date")
    stamp = datetime.strptime(date[1],"%Y年%m月%d日 %H:%M").replace(tzinfo=now.tzinfo)
    if not timedelta(minutes=-5)<=now-stamp<timedelta(hours=30):
        raise ValueError("stale daily ranking")
    links = re.findall(r'<a href="(https://www\.xiaohongshu\.com/search_result\?keyword=[^"]+)"[^>]*>([^<]+)</a></td><td>([\d,]+)</td>',page)
    if len(links)<5:
        raise ValueError("missing daily ranking")
    return [item(NAME,"日榜",title,url,int(score.replace(",","")),"","") for url,title,score in links],stamp.isoformat(),"onefeed"


def fetch(get):
    now = datetime.now(timezone(timedelta(hours=8)))
    try:
        rows, stamp = social(get, "xiaohongshu", NAME, "www.xiaohongshu.com")
        if current(rows,stamp,now):
            return rows, stamp
    except (ValueError, TypeError, KeyError):
        pass
    candidates = []
    for source in (onefeed,archive):
        try:
            result = source(get,now)
            if usable(result[0]):
                candidates.append(result)
        except (ValueError,OSError,TypeError,KeyError):
            continue
    if not candidates:
        raise ValueError("no usable RedNote ranking")
    return max(candidates,key=lambda r:r[1])

