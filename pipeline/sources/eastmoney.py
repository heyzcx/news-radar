import re
from . import item

NAME = "东方财富"


def fetch(get):
    html = get("https://finance.eastmoney.com/").content.decode("utf-8-sig")
    block = html.split("<span>要闻</span>",1)[1]
    rows = {}
    for url,title in re.findall(r'<a[^>]*href="(https://finance\.eastmoney\.com/a/\d+\.html)"[^>]*>(.*?)</a>',block,re.S):
        if title.strip() and len(title)<230:
            rows[url] = item(NAME,"财经",title,url,None,"","")
    return list(rows.values())

