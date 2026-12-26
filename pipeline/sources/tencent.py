from . import item
NAME = "腾讯新闻"


def fetch(get):
    data = get("https://r.inews.qq.com/gw/event/pc_hot_ranking_list?ids_hash=&page_size=20").json()
    rows = []
    for r in data["idlist"][0]["newslist"]:
        event = r.get("hotEvent") or {}
        if not event.get("ranking") or not r.get("url"):
            continue
        rows.append(item(NAME, "新闻", event.get("title") or r["title"], r["url"],
                         int(event["hotScore"]) if event.get("hotScore") else None,
                         r.get("time",""), r.get("abstract")))
    return rows

