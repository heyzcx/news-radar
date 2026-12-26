import re
from datetime import datetime,timedelta,timezone
from urllib.parse import quote
from . import item

NAME = "雪球"


def daily(get):
    now = datetime.now(timezone(timedelta(hours=8)))
    for offset in (0,1):
        day = (now-timedelta(days=offset)).date().isoformat()
        try:
            html = get(f"https://noobclaw.com/cn/hot-topics/{day}/").content.decode("utf-8")
            section = html.split("雪球热门股</h2>",1)[1].split("</ol>",1)[0]
            names = re.findall(r'<span class="hot-title">([^<]+)</span>',section)
            if len(names)>=5:
                return ([item(NAME,"财经",name,"https://xueqiu.com/k?q="+quote(name,safe=""),
                              None,"","") for name in names],day+"T00:00:00+08:00","noobclaw")
        except (OSError,IndexError,ValueError):
            continue
    raise ValueError("no recent stock archive")


def ranking(get):
    page = get("https://www.toupage.com/trend/xueqiu").content.decode("utf-8")
    updated = re.search(r'id="updatedAtRelative" data-timestamp="(\d{10})"', page)
    if not updated:
        raise ValueError("missing ranking time")
    stamp = datetime.fromtimestamp(int(updated[1]),timezone(timedelta(hours=8)))
    age = datetime.now(stamp.tzinfo) - stamp
    if not timedelta(minutes=-5) <= age <= timedelta(hours=6):
        raise ValueError("stale ranking")
    rows = {}
    for block in page.split("</li>"):
        link = re.search(r'href="(https://xueqiu\.com/S/((?:SZ|SH|BJ)\d{6}))"[^>]*>([^<]+)</a>',block)
        heat = re.search(r'data-stock-heat-highlight="[^"]+"[^>]*>([\d,]+)</span>',block)
        if link and heat and link[2] not in rows:
            rows[link[2]] = item(NAME,"财经",link[3]+" · "+link[2],link[1],
                                 int(heat[1].replace(",","")),"","")
    if len(rows)<5:
        raise ValueError("incomplete stock ranking")
    return list(rows.values()),stamp.isoformat(),"toupage"


def fetch(get):
    try:
        return ranking(get)
    except (OSError,ValueError,TypeError,KeyError) as exc:
        import logging
        logging.warning("Xueqiu ranking unavailable: %s",exc)
        return daily(get)
