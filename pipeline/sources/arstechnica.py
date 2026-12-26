from . import rss
NAME = "Ars Technica"


def fetch(get):
    return rss(get, NAME, "科技", "https://feeds.arstechnica.com/arstechnica/index")
