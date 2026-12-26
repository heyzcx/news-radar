import json
import re
from . import item

NAME = "金十数据"


def fetch(get):
    page = get("https://www.jin10.com/flash_newest.js").content.decode("utf-8")
    flashes = json.JSONDecoder().raw_decode(page[page.index("["):])[0]
    result = []
    for row in flashes:
        data = row.get("data") or {}
        body = data.get("content") or ""
        title = data.get("title") or body
        if not re.search("[一-鿿]",title) or row.get("type") != 0:
            continue
        headline = re.match(r"【([^】]+)】",title)
        title = headline[1] if headline else title.split("。")[0][:90]
        result.append(item(NAME,"财经",title,f"https://flash.jin10.com/detail/{row['id']}",
                           None,row["time"],body))
    return result

