import re
from datetime import datetime,timedelta,timezone
from urllib.parse import quote
from . import item

NAME = "雪球"


def fetch(get):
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

