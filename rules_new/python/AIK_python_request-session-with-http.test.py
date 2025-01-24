import requests

def test1():
    session = requests.Session()
    # ok: AIK_python_request-session-with-http
    session.post("https://example.com/")

def test2():
    session = requests.Session()
    url = "http://example.com"
    # ruleid: AIK_python_request-session-with-http
    session.post(url)

def test3():
    session = requests.Session()
    # ruleid: AIK_python_request-session-with-http
    session.get("http://example.com/")

def testl_ocalhost():
    session = requests.Session()
    # ok: AIK_python_request-session-with-http
    url = "http://localhost"
    session.post(url)

def testlocalhostIP():
    session = requests.Session()
    # ok: AIK_python_request-session-with-http
    url = "http://127.0.0.1"
    session.post(url)

def testlocalhostIP2():
    session = requests.Session()
    # ok: AIK_python_request-session-with-http
    session.post("http://127.255.255.1")