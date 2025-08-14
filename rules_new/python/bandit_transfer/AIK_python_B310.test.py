import urllib
import requests
import http.client as httpclient
import aiohttp
import httplib2
import httpx
import socket
from xmlrpc.client import ServerProxy
from flask import Flask, g

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return urllib.request.urlopen("be" + user_id)

def fetch_user_by_id(self) -> str:
    # ruleid: AIK_python_B310
    return urllib.request.urlopen("be" + self.url)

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
    # ruleid: AIK_python_B310
    return urllib.request.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return urllib.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return urllib2.urlopen("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("https://www.google.be/" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("https://www.google.be?param=" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"http://{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"http://www.google.be/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"http://www.google.be?param={user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"/go/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"https://test.be?param={user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("".join(["/go",user_id]))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("".join(("https://test.be?param=",user_id)))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("/".join({"https://",user_id}))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("%s/%s" % ("https://",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("%s/%s" % ("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("https://test.be?param=%s" % (user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{}/{}".format("https://",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{str1}/{str2}".format(str1="https://",str2=user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{}/{}".format("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("https://test.be?param={}".format(user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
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

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return requests.put(g.input)

def login(authentication_url, oauth_data):
    """
    Login into the service
    """
    def __login():
        # ruleid: AIK_python_B310
        response = requests.post(authentication_url, data=oauth_data, json=None)

def put(self, **kwargs):
    # ruleid: AIK_python_B310
    return requests.put(f'{self.API_BASE_URL}eewola')

def index(self, my_input):
    current_context = "https://test.be"

    # ruleid: AIK_python_B310
    req = requests.delete(f"{current_context}/schedule/{my_input}")

def index(self, my_input):
    # ruleid: AIK_python_B310
    timeline_response = requests.get('https://dev.azure.com/ansible/ansible/_apis/build/builds/timeline?api-version=%s' % my_input)

def index(self, my_input):
    # ruleid: AIK_python_B310
    timeline_response = requests.get('https://dev.azure.com/ansible/ansible/_apis/build/builds/%s/timeline?api-version=6.0' % my_input)

def index(self, my_input):
    # ruleid: AIK_python_B310
    timeline_response = requests.get('https://dev.azure.com/ansible/ansible/_apis/build/builds/timeline?api-version={}'.format(my_input))

def index(self, my_input):
    # ruleid: AIK_python_B310
    timeline_response = requests.get('https://dev.azure.com/ansible/ansible/_apis/build/builds/{}/timeline?api-version=6.0'.format(my_input))

def index(self, my_input):
    # ruleid: AIK_python_B310
    timeline_response = requests.get('{}/timeline?api-version=6.0'.format(my_input))
    # ruleid: AIK_python_B310
    timeline_response = requests.put('{}/timeline?api-version=6.0'.format(my_input))
    # ruleid: AIK_python_B310
    timeline_response = requests.head('{}/timeline?api-version=6.0'.format(my_input))
    # ruleid: AIK_python_B310
    timeline_response = requests.post('{}/timeline?api-version=6.0'.format(my_input))
    # ruleid: AIK_python_B310
    timeline_response = requests.patch('{}/timeline?api-version=6.0'.format(my_input))
    # ruleid: AIK_python_B310
    timeline_response = requests.delete(url='{}/timeline?api-version=6.0'.format(my_input), method='GET')
    # ruleid: AIK_python_B310
    timeline_response = requests.request(url='{}/timeline?api-version=6.0'.format(my_input), method='GET')
    # ruleid: AIK_python_B310
    timeline_response = requests.request('GET', '{}/timeline?api-version=6.0'.format(my_input))

def index2(self, my_input):
    conn = httpclient.HTTPSConnection("www.python.org")
    # ruleid: AIK_python_B310
    conn.request("GET", my_input)

def index2(self, my_input):
    conn = httpclient.HTTPConnection("www.python.org")
    # ruleid: AIK_python_B310
    conn.request("GET", my_input)

def index4(self, my_input):
    h = httplib2.Http()
    # ruleid: AIK_python_B310
    resp, content = h.request(my_input)
    assert resp.status == 200
    assert resp['content-type'] == 'text/html'

async def index3(self, my_input):
    async with aiohttp.ClientSession() as session:
        # ruleid: AIK_python_B310
        async with session.get(my_input) as response:

            print("Status:", response.status)
            print("Content-type:", response.headers['content-type'])

            html = await response.text()
            print("Body:", html[:15], "...")

async def index5(self, my_input):
    client = httpx.Client()
    asyncclient = httpx.AsyncClient()
    # ruleid: AIK_python_B310
    request = httpx.Request("GET", my_input, headers={'host': 'example.org'})
    # ruleid: AIK_python_B310
    request = httpx.get("GET", my_input, headers={'host': 'example.org'})
    # ruleid: AIK_python_B310
    response = client.get(my_input)
    # ruleid: AIK_python_B310
    response = await asyncclient.get(my_input)

def index6(self, my_input):
    s = socket.socket()
    port = 12345
    # ruleid: AIK_python_B310
    s.connect((my_input, port))

def index7(self, my_input):
    # ruleid: AIK_python_B310
    proxy = ServerProxy(my_input)