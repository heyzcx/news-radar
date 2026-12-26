from hub import hub
NAME = "快手"


def fetch(get):
    return hub(get,"kuaishou",NAME,"https://www.kuaishou.com/short-video/","视频")

