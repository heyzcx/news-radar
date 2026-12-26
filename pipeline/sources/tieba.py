from datetime import datetime, timezone
from . import item

NAME = "百度贴吧"


def fetch(get):
    data = get("https://tieba.baidu.com/hottopic/browse/topicList").json()
    return [item(NAME, "社区", r["topic_name"], r["topic_url"],
                 int(r["discuss_num"]) if r.get("discuss_num") else None,
                 datetime.fromtimestamp(int(r["create_time"]),timezone.utc).isoformat()
                 if r.get("create_time") else "", r.get("topic_desc"))
            for r in data["data"]["bang_topic"]["topic_list"] if r.get("topic_url")]

