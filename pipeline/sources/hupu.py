import re
from . import item

NAME = "虎扑"


def fetch(get):
    page = get("https://bbs.hupu.com/all-gambia").content.decode("utf-8")
    rows = []
    for block in page.split('class="t-info">')[1:]:
        head = block.split('</div>',1)[0]
        link = re.search(r'href="(/\d+\.html)"',head)
        title = re.search(r'class="t-title">(.*?)</span>',head,re.S)
        replies = re.search(r'class="t-replies">(\d+)回复',head)
        if link and title:
            rows.append(item(NAME,"社区",title[1],"https://bbs.hupu.com"+link[1],
                             int(replies[1]) if replies else None,"",""))
    return rows

