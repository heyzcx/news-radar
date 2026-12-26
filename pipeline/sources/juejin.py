from hub import ranked
from . import item

NAME = "掘金"


def direct(get):
    url = "https://api.juejin.cn/content_api/v1/content/article_rank?category_id=1&type=hot"
    articles = get(url).json()["data"]
    return [item(NAME,"开发",r["title"],"https://juejin.cn/post/"+str(r["content_id"]),
                 None,"",r.get("brief_content"))
            for entry in articles if (r:=entry.get("content")) and r.get("title")
            and str(r.get("content_id")).isdigit()]


def fetch(get):
    return ranked(get,direct,"juejin",NAME,"https://juejin.cn/post/","开发")

