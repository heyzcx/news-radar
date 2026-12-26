import base64
import re
from datetime import datetime, timezone, timedelta
from functools import lru_cache
from threading import Lock
from sources import item

_lock = Lock()


@lru_cache(maxsize=1)
def feed(get):
    url = "https://raw.githubusercontent.com/cxyfreedom/website-hot-hub/main/README.md"
    try:
        return get(url).content.decode("utf-8")
    except OSError:
        try:
            doc = get("https://api.github.com/repos/cxyfreedom/website-hot-hub/readme").json()
            return base64.b64decode(doc["content"]).decode("utf-8")
        except (OSError, ValueError, KeyError):
            return get("https://cdn.jsdelivr.net/gh/cxyfreedom/website-hot-hub@main/README.md").content.decode("utf-8")


def hub(get, key, name, prefix, category):
    with _lock:
        block = feed(get).split(f"<!-- BEGIN {key.upper()} -->",1)[1].split("<!-- END",1)[0]
    date = re.search(r'最后更新时间 ([\d-]+ [\d:]+ [+-]\d+)',block)
    stamp = datetime.strptime(date[1],"%Y-%m-%d %H:%M:%S %z")
    if not timedelta(minutes=-5) <= datetime.now(timezone.utc)-stamp < timedelta(hours=24):
        raise ValueError("outdated public ranking")
    rows = [item(name,category,title,url,None,"","")
            for title,url in re.findall(r'^\d+\. \[(.+?)\]\((https://[^ )]+)\)',block,re.M)
            if url.startswith(prefix)]
    return rows, stamp.isoformat()


def ranked(get, direct, key, name, prefix, category):
    import logging
    try:
        rows = direct(get)
        if len(rows) < 5:
            raise ValueError("incomplete ranking")
        logging.info("%s direct %d",key,len(rows))
        return rows
    except (ValueError, OSError, KeyError, TypeError) as exc:
        logging.warning("%s direct unavailable: %s",key,exc)
        return hub(get,key,name,prefix,category)
