from . import item, datetime, timezone
NAME = "V2EX"


def fetch(get):
    return [item(NAME, "社区", h["title"], h["url"], h["replies"],
                 datetime.fromtimestamp(h["created"],timezone.utc).isoformat(), h["content"])
            for h in get("https://www.v2ex.com/api/topics/hot.json").json()]

