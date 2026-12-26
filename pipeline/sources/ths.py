import re
from . import item

NAME = "同花顺"
URL = ("https://dq.10jqka.com.cn/fuyao/hot_list_data/out/hot_list/v1/stock"
       "?stock_type=a&type=hour&list_type=normal")


def fetch(get):
    data = get(URL).json()
    if data.get("status_code") != 0:
        raise ValueError("stock ranking unavailable")
    rows = []
    for r in sorted(data["data"]["stock_list"], key=lambda r: int(r["order"])):
        code = str(r["code"])
        if not re.fullmatch(r"[0-9]{6}", code) or not r.get("name"):
            continue
        heat = round(float(r["rate"])) if r.get("rate") is not None else None
        rows.append(item(NAME, "财经", f"{r['name']} · {code}",
                         f"https://stockpage.10jqka.com.cn/{code}/", heat, "", ""))
    return rows

