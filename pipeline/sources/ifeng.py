import json
from urllib.parse import urlsplit
from . import item

NAME = "凤凰新闻"


def fetch(get):
    page = get("https://www.ifeng.com/").content.decode("utf-8")
    rows = []
    for group in ("hotNews1","hotNews2","hotNews3"):
        _, sep, rest = page.partition(f'"{group}":')
        if not sep:
            continue
        for r in json.JSONDecoder().raw_decode(rest.lstrip())[0]:
            url = r.get("url") or ""
            if (urlsplit(url).hostname or "").endswith(".ifeng.com") and r.get("title"):
                rows.append(item(NAME,"新闻",r["title"],url,None,r.get("newsTime",""),""))
    return rows

