import re
from datetime import datetime, timezone
from . import item

NAME = "知乎"


def heat(text):
    found = re.search(r'([\d.]+)\s*(万|亿)?', text.replace(',', ''))
    if found:
        return int(float(found[1]) * {'万':10000,'亿':100000000,None:1}[found[2]])


def fetch(get):
    rows = []
    for entry in get("https://api.zhihu.com/topstory/hot-list?limit=20").json()["data"]:
        q = entry.get("target", {})
        if q.get("type") != "question" or not q.get("id"):
            continue
        created = datetime.fromtimestamp(q['created'], timezone.utc).isoformat() if q.get('created') else ''
        rows.append(item(NAME, "问答", q["title"], f"https://www.zhihu.com/question/{q['id']}",
                         heat(entry.get('detail_text') or ''), created, q.get('excerpt')))
    return rows

