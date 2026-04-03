import requests

def test1():
    session = requests.Session()
    # ok: AIK_python_requests-with-http
    session.post("https://example.com/")

def test2():
    session = requests.Session()
    url = "http://example.com"
    # ruleid: AIK_python_requests-with-http
    session.post(url)

def test3():
    session = requests.Session()
    # ruleid: AIK_python_requests-with-http
    session.get("http://example.com/")

def testl_ocalhost():
    session = requests.Session()
    url = "http://localhost"
    # ok: AIK_python_requests-with-http
    session.post(url)

def testlocalhostIP2():
    session = requests.Session()
    # ok: AIK_python_requests-with-http
    session.post("http://127.255.255.1")

def testPrivateIP1():
    session = requests.Session()
    url = "http://192.168.0.1"
    # ok: AIK_python_requests-with-http
    session.post(url)

def testPrivateIP2():
    session = requests.Session()
    url = "http://172.168.0.1"
    # ruleid: AIK_python_requests-with-http
    session.post(url)

def testPrivateIP3():
    session = requests.Session()
    url = "http://172.30.255.1"
    # ok: AIK_python_requests-with-http
    session.post(url)

def testSubnetIP():
    session = requests.Session()
    # ok: AIK_python_requests-with-http
    session.post("http://10.255.255.1")