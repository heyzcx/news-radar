from . import item
NAME = "今日头条"


def fetch(get):
    rows = get("https://www.toutiao.com/hot-event/hot-board/?origin=toutiao_pc").json()["data"]
    return [item(NAME, "新闻", r["Title"], r["Url"],
                 int(r["HotValue"]) if r.get("HotValue") else None, "", "")
            for r in rows if r.get("Title") and r.get("Url")]

