from . import item

NAME = "网易新闻"


def fetch(get):
    rows = get("https://m.163.com/fe/api/hot/news/flow").json()["data"]["list"]
    return [item(NAME, "新闻", r["title"], r["url"], None,
                 r.get("publishTime",""), r.get("digest"))
            for r in rows if r.get("title") and (r.get("url") or "").startswith("https://m.163.com/")]

