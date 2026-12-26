from hub import hub
NAME = "掘金"


def fetch(get):
    return hub(get,"juejin",NAME,"https://juejin.cn/post/","开发")

