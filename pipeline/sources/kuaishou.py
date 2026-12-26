import json
import re
from hub import ranked
from . import item

NAME = "快手"


def direct(get):
    html = get("https://www.kuaishou.com/?isHome=1").content.decode("utf-8")
    state = re.search(r'window\.__APOLLO_STATE__\s*=\s*',html)
    if not state:
        raise ValueError("homepage ranking unavailable")
    data = json.JSONDecoder().raw_decode(html,state.end())[0]["defaultClient"]
    rows = []
    for ref in data['$ROOT_QUERY.visionHotRank({"page":"home"})']["items"]:
        r = data.get(ref.get("id"),ref)
        video = re.search(r'clientCacheKey=([A-Za-z0-9]+)',r.get("poster") or "")
        if video and r.get("name"):
            rows.append(item(NAME,"视频",r["name"],"https://www.kuaishou.com/short-video/"+video[1],None,"",""))
    return rows


def fetch(get):
    return ranked(get,direct,"kuaishou",NAME,"https://www.kuaishou.com/short-video/","视频")

