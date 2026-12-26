from . import rss
NAME = "36氪"


def fetch(get):
    return rss(get, NAME, "商业", "https://www.36kr.com/feed")

