from . import rss
NAME = "IT之家"


def fetch(get):
    return rss(get, NAME, "科技", "https://www.ithome.com/rss/")
