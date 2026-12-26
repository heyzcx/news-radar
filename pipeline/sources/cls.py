from datetime import datetime, timezone
import json
import re
from . import item

NAME = "财联社"


def fetch(get):
    page = get("https://www.cls.cn/").content.decode("utf-8")
    data = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',page,re.S)
    if not data:
        raise ValueError("missing homepage data")
    rows = json.loads(data[1])["props"]["pageProps"]["hotArticleData"]
    return [item(NAME,"财经",r["title"],f"https://www.cls.cn/detail/{r['id']}",
                 int(r['readNum']) if str(r.get('readNum')).isdigit() else None,
                 datetime.fromtimestamp(r['ctime'], timezone.utc).isoformat(),r.get("brief"))
            for r in rows if r.get("id") and r.get("title")]

