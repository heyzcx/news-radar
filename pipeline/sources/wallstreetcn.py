import json
import re
from datetime import datetime, timezone
from . import item

NAME = "华尔街见闻"


def fetch(get):
    try:
        data = get("https://api-one-wscn.awtmt.com/apiv1/content/articles/hot?period=day").json()
        rows = [item(NAME,"财经",r["title"],f"https://wallstreetcn.com/articles/{r['id']}",
                     r.get("pageviews"),datetime.fromtimestamp(r["display_time"],timezone.utc).isoformat(),"")
                for r in data["data"]["day_items"]]
        if rows:
            return rows
    except (OSError,KeyError,ValueError,TypeError):
        pass
    page = get("https://wallstreetcn.com/").content.decode("utf-8")
    rows = {}
    for path,body in re.findall(r'<a href="(/articles/\d+)"[^>]*>(.*?)</a>',page,re.S):
        title = re.sub(r'<[^>]+>', ' ',body).strip()
        if len(title)>6 and path not in rows:
            rows[path] = item(NAME,"财经",title,"https://wallstreetcn.com"+path,None,"","")
    return list(rows.values())

