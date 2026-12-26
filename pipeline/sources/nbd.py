import re
from . import item

NAME = "每日经济新闻"


def fetch(get):
    page = get("https://www.nbd.com.cn/columns/332/").content.decode("utf-8")
    links = re.findall(r'href="(https://www\.nbd\.com\.cn/articles/(\d{4}-\d\d-\d\d)/\d+\.html)"'
                       r'[^>]*>\s*([^<]+)</a>\s*<span>\s*(\d\d:\d\d:\d\d)', page)
    return [item(NAME, "财经", title, url, None, day+"T"+clock+"+08:00", "")
            for url, day, title, clock in links]

