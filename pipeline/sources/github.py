from . import rss
NAME = "GitHub Blog"


def fetch(get):
    return rss(get, NAME, "开发", "https://github.blog/feed/")
