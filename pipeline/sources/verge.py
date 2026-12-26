from . import rss
NAME = "The Verge"


def fetch(get):
    return rss(get, NAME, "科技", "https://www.theverge.com/rss/index.xml")
