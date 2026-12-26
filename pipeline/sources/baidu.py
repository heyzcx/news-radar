from . import item
NAME = "百度热搜"


def fetch(get):
    data = get("https://top.baidu.com/api/board?platform=pc&tab=realtime").json()
    rows = data["data"]["cards"][0]["content"]
    return [item(NAME, "热搜", r["word"], r.get("rawUrl") or r["url"],
                 int(r["hotScore"]) if r.get("hotScore") else None, "", r.get("desc"))
            for r in rows if r.get("word") and not r.get("isTop")]

