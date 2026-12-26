from datetime import datetime, timedelta, timezone
from social import snapshot, social
from . import item

NAME = "小红书"


def fetch(get):
    try:
        return social(get, "xiaohongshu", NAME, "www.xiaohongshu.com")
    except ValueError:
        pass
    now = datetime.now(timezone(timedelta(hours=8)))
    url = f"https://raw.githubusercontent.com/solarhell/hot-search-crawler/master/data/{now.date()}/summary.json"
    board = next(b for b in snapshot(get, url) if b["platform"] == "xiaohongshu")
    entries = [r for r in board["items"] if r.get("title") and
               r.get("url","").startswith("https://www.xiaohongshu.com/") and r.get("last_seen")]
    stamp = max(datetime.fromisoformat(r["last_seen"]) for r in entries)
    if stamp.date() != now.date() or stamp > now + timedelta(minutes=5):
        raise ValueError("unexpected archive date")
    return [item(NAME, "日榜", r["title"], r["url"], r.get("hot"), "", "")
            for r in entries], stamp.isoformat(timespec="seconds")

