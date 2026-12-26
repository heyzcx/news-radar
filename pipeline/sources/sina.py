import re
from . import item

NAME = "新浪新闻"


def fetch(get):
    page = get("https://news.sina.com.cn/").content.decode("utf-8")
    block = page.split("<!-- 要闻 begin -->")[-1].split("<!-- 要闻 end -->")[0]
    rows = {}
    for url,title in re.findall(r'<a[^>]*href="(https://[\w.-]+\.sina\.com\.cn/[^"]*doc-[^"]+\.shtml)"[^>]*>(.*?)</a>',block,re.S):
        if len(title.strip()) >= 5 and len(title)<240:
            rows[url] = item(NAME,"新闻",title,url,None,"","")
    return list(rows.values())

