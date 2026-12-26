from . import rss
NAME = "少数派"


def fetch(get):
    return rss(get, NAME, "生活", "https://sspai.com/feed")
