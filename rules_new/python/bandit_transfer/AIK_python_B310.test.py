import urllib

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return urllib.request.urlopen("be" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return urllib.urlopen("https" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return urllib2.urlopen("https://" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("http://" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("http://" + other_id + "/get/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return urllib.request.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return urllib.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return urllib2.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"http://{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"http://www.google.be/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"/go/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("".join("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("/".join("https://",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("%s/%s" % ("https://",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("%s/%s" % ("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{}/{}".format("https://",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{}/{}".format("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{str1}/{str2}".format(str1="https://",str2=user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{}/{}".format("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("/{}".format(user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return urllib2.Request(url=user_id, data=params, headers=headers)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return urllib2.Request(url=user_id, data=params, headers=headers)#nosec

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return urllib2.Request( # nosec
        url=user_id, data=params, headers=headers
    )