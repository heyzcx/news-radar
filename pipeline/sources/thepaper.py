from datetime import datetime, timezone
from . import item
NAME = "澎湃新闻"


def fetch(get):
    data = get("https://cache.thepaper.cn/contentapi/wwwIndex/rightSidebar").json()
    return [item(NAME, "新闻", r["name"], "https://www.thepaper.cn/newsDetail_forward_"+str(r["contId"]),
                 int(r["praiseTimes"]) if r.get("praiseTimes") is not None else None,
                 datetime.fromtimestamp(int(r["pubTimeLong"])/1000,timezone.utc).isoformat(), "")
            for r in data["data"]["hotNews"] if r.get("name") and r.get("contId")]

