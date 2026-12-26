from . import item
NAME = "Hacker News"


def fetch(get):
    hits = get("https://hn.algolia.com/api/v1/search?tags=front_page").json()["hits"]
    return [item(NAME, "开发", h["title"], h.get("url") or
                 "https://news.ycombinator.com/item?id="+h["objectID"],
                 h["points"], h["created_at"], h.get("story_text")) for h in hits]


