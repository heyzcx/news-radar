import re
from datetime import datetime, timezone
from . import item

NAME = "界面新闻"


def fetch(get):
    page = get("https://www.jiemian.com/lists/1326kb.html").content.decode("utf-8")
    rows = []
    for node in page.split('class="columns-right-center__newsflash-item ')[1:]:
        chunk = node.partition("</li>")[0]
        link = re.search(r'<h4><a href="(https://www\.jiemian\.com/article/\d+\.html)"[^>]*>([^<]+)</a>',chunk)
        stamp = re.search(r'data-time="(\d{10})"',chunk)
        if not link or not stamp:
            continue
        date = datetime.fromtimestamp(int(stamp[1]),timezone.utc).isoformat()
        body = chunk.partition("newsflash-content__summary")[2].partition(">")[2].partition("</div>")[0]
        rows.append(item(NAME,"财经",link[2],link[1],None,date,body))
    return rows

