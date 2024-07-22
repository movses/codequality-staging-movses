import urllib

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_B310
    return urllib.request.urlopen("be" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_B310
    return urllib.urlopen("https" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_B310
    return urllib2.urlopen("https://" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_B310
    return six.moves.urllib.request.FancyURLopener("http://" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_B310
    return urllib.request.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_B310
    return urllib.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_B310
    return urllib2.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_B310
    return six.moves.urllib.request.FancyURLopener("https://www.google.be/" + user_id)
