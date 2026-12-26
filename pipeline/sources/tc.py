from . import rss
NAME = "TechCrunch"


def fetch(get):
    return rss(get, NAME, "商业", "https://techcrunch.com/feed/")
