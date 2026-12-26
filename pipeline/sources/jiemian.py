import re
from datetime import datetime, timezone
from . import item

NAME = "界面新闻"


def desktop(get):
    page = get("https://www.jiemian.com/lists/1326kb.html").content.decode("utf-8")
    rows = []
    for node in page.split('class="columns-right-center__newsflash-item ')[1:]:
        chunk = node.partition("</li>")[0]
        link = re.search(r'<h4><a href="(https://www\.jiemian\.com/article/\d+\.html)"[^>]*>([^<]+)</a>',chunk)
        stamp = re.search(r'data-time="(\d{10})"',chunk)
        if not link or not stamp:
            continue
        date = datetime.fromtimestamp(int(stamp[1]),timezone.utc).isoformat()
        body = chunk.partition("newsflash-content__summary")[2].partition(">")[2].partition("</div>")[0]
        rows.append(item(NAME,"财经",link[2],link[1],None,date,body))
    return rows


# Mobile publishes a mixed news feed. Limit the backup to business headlines.
BUSINESS = re.compile(
    r"金融|经济|证券|基金|股票|股市|[AH港美]股|债券|央行|银行|外汇|利率|降息|加息|"
    r"交易所|期货|指数|收盘|涨停|跌停|市值|回购|涨幅|涨价|净利|营收|财报|销量|"
    r"投资|融资|引资|并购|收购|上市|公司|集团|保险|贸易|进出口|出口|关税|所得税|"
    r"同比|环比|亿元|亿美元|票房|房价|楼市|产业|产能|投产|工业|能源|原油|矿产|"
    r"新能源|汽车|充电|芯片|半导体|佣金|GDP|CPI|PPI|LNG|IPO"
)


def mobile(get):
    page = get("https://m.jiemian.com/lists/4_1.html").content.decode("utf-8")
    rows = {}
    days = re.split(r'<div class="col-date">(\d{4}-\d\d-\d\d)</div>', page)
    for day, section in zip(days[1::2], days[2::2]):
        for block in section.split('class="item-news')[1:]:
            link = re.search(r'href="(https://m\.jiemian\.com/article/\d+\.html)"[^>]*>([^<]+)</a>', block)
            clock = re.search(r'class="item-date">\s*(\d\d:\d\d)', block)
            if not link or not clock or not BUSINESS.search(link[2]):
                continue
            stamp = f"{day}T{clock[1]}:00+08:00"
            body = block[link.end():].partition("</p>")[0].lstrip("】 ")
            rows[link[1]] = item(NAME,"财经",link[2],link[1],None,stamp,body)
    if len(rows) < 5:
        raise ValueError("insufficient business news")
    return list(rows.values())


def fetch(get):
    try:
        rows = desktop(get)
        if len(rows) >= 5:
            return rows
    except (OSError, ValueError):
        pass
    return mobile(get)
