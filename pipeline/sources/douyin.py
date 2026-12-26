from social import social
NAME = "抖音"


def fetch(get):
    return social(get, "douyin", NAME, "www.douyin.com")
