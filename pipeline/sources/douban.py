import re
from . import item

NAME = "豆瓣"


def fetch(get):
    page = get("https://www.douban.com/group/explore").content.decode("utf-8")
    rows = []
    for block in page.split('class="channel-item"')[1:]:
        topic = re.search(r'<h3>\s*<a href="(https://www\.douban\.com/group/topic/\d+/)[^"]*"[^>]*>(.*?)</a>',block,re.S)
        likes = re.search(r'class="likes">\s*(\d+)',block)
        if topic:
            rows.append(item(NAME,"社区",topic[2],topic[1],int(likes[1]) if likes else None,"",""))
    return rows

