import re
from . import item

NAME = "证券时报"


def fetch(get):
    html = get("https://www.stcn.com/").content.decode("utf-8")
    section = html.partition("要闻推荐</div>")[2].partition("决策参考")[0]
    links = re.findall(r'href="(/article/detail/\d+\.html)"[^>]*>([^<]+)</a>', section)
    return list({path: item(NAME, "财经", title, "https://www.stcn.com"+path, None, "", "")
                 for path, title in links if title.strip()}.values())

