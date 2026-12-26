from social import social
NAME = "微博"


def fetch(get):
    return social(get, "weibo", NAME, "s.weibo.com")
