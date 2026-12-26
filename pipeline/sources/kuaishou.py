import json
import re
from hub import hub
from datetime import datetime, timezone, timedelta
import logging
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
        if not r.get("name") or str(r.get("rank")) == "0":
            continue
        ids = (r.get("photoIds") or {}).get("json", [])
        match = re.search(r'clientCacheKey=([A-Za-z0-9]+)',r.get("poster") or "")
        video = ids[0] if ids else match[1] if match else ""
        heat = re.fullmatch(r"([\d.]+)(万|亿)?",str(r.get("hotValue","")))
        score = round(float(heat[1])*{None:1,"万":10000,"亿":100000000}[heat[2]]) if heat else None
        if re.fullmatch("[A-Za-z0-9]+",video):
            rows.append(item(NAME,"视频",r["name"],"https://www.kuaishou.com/short-video/"+video,score,"",""))
    return rows


def mirror(get):
    html = get("https://hot.migei.com/").content.decode("utf-8")
    day = re.search(r"<title>[^<]*(\d{4}-\d\d-\d\d)</title>",html)
    body = html.partition(">快手热榜</h2>")[2].partition("</section>")[0]
    clock = re.search(r"更新:\s*(\d\d:\d\d)",body)
    if not day or not clock:
        raise ValueError("missing ranking date")
    stamp = datetime.fromisoformat(day[1]+"T"+clock[1]+":00+08:00")
    if not timedelta(minutes=-5) <= datetime.now(timezone.utc)-stamp < timedelta(minutes=30):
        raise ValueError("stale ranking")
    links = re.findall(r'href="(https://www\.kuaishou\.com/search/video\?keyword=[^"]+)"[^>]*>\s*<span[^>]*>\d+</span>\s*<span class="hot-title">([^<]+)</span>',body)
    if len(links)<5:
        raise ValueError("incomplete ranking")
    return [item(NAME,"视频",title,url,None,"","") for url,title in links],stamp.isoformat(),"migei"


def fetch(get):
    for source in (direct,mirror):
        try:
            result = source(get)
            if source is direct and len(result)<5:
                raise ValueError("incomplete ranking")
            return result
        except (ValueError,OSError,KeyError,TypeError) as exc:
            logging.warning("kuaishou %s unavailable: %s",source.__name__,exc)
    return hub(get,"kuaishou",NAME,"https://www.kuaishou.com/short-video/","视频")
