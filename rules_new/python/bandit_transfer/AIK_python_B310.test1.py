import urllib
from fastapi import FastAPI
import sys, pycurl
import urllib3
import httpx
from flask import Flask
from flask import request
import cherrypy
import requests
import aiohttp

app = FastAPI()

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
    return six.moves.urllib.request.FancyURLopener(f"http://{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"http://www.google.be/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener(f"/go/{user_id}")

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("".join("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("/".join("https://",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("%s/%s" % ("https://",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("%s/%s" % ("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{}/{}".format("https://",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{}/{}".format("/go",user_id))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return six.moves.urllib.request.FancyURLopener("{}/{}".format("/go",user_id))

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

@app.get("/direct/{input}")
async def direct_response(input: str):
    tainted_url = "https://" + input

    buffer = BytesIO()
    c = pycurl.Curl()
    # ruleid: AIK_python_B310
    c.setopt(c.URL, tainted_url)
    # ruleid: AIK_python_B310
    c.setopt(pycurl.URL, input)
    # ok: AIK_python_B310
    c.setopt(pycurl.URL, "www.example.com")
    # ok: AIK_python_B310
    c.setopt(c.WRITEDATA, buffer)
    c.perform()
    c.close()

    # ruleid: AIK_python_B310
    urllib.request.FancyURLopener(tainted_url)

    urllib3.request(
        method="GET",
        # ruleid: AIK_python_B310
        url=tainted_url,
        body=None,
        fields=None,
        headers=None,
        preload_content=True,
        decode_content=True,
        redirect=True,
        retries=None,
        timeout=3,
        json=None,
    )

    urllib3.request(
        method="GET",
        body=None,
        fields=None,
        headers=None,
        preload_content=True,
        decode_content=True,
        redirect=True,
        retries=None,
        timeout=3,
        # ruleid: AIK_python_B310
        url=tainted_url,
        json=None,
    )

    # ruleid: AIK_python_B310
    urllib3.request("GET", tainted_url)

    # ruleid: AIK_python_B310
    proxy = urllib3.ProxyManager(tainted_url)

@app.route("/direct")
def direct_response():

    tainted = request.args.get("url")

    tainted_url = "https://" + tainted

    # ruleid: AIK_python_B310
    httpx.request('GET', tainted_url)

    # ruleid: AIK_python_B310
    httpx.get(tainted)

    client = httpx.Client()
    # ruleid: AIK_python_B310
    client.get(tainted_url)

    # ruleid: AIK_python_B310
    client.build_request("GET", tainted_url)

    # ok: AIK_python_B310
    httpx.request('GET', "www.example.com")

    # ok: AIK_python_B310
    httpx.get("www.example.com")


@app.get("/direct/{input}")
async def direct_response(input: str):

    tainted = input

    tainted_url = "https://" + tainted

    session = aiohttp.ClientSession()

    # ruleid: AIK_python_B310
    session.get(tainted_url)

    # ruleid: AIK_python_B310
    session.request("GET", tainted_url)

    # ruleid: AIK_python_B310
    session.request(url=tainted_url, method="POST")


@cherrypy.expose
def index(self, my_input):

    tainted = cherrypy.request.body
    tainted_url = "https://" + tainted

    # ruleid: AIK_python_B310
    req = requests.request("GET", tainted_url)
    params = {"key1": "value1", "key2": ["value2", "value3"]}

    # ruleid: AIK_python_B310
    requests.request("get", tainted_url, ...)

def put(self, **kwargs):
    # ruleid: AIK_python_B310
    return requests.put(f'{self.API_BASE_URL}eewola')

def index(self, my_input):
    current_context = "https://test.be"

    # ruleid: AIK_python_B310
    req = requests.delete(f"{current_context}/schedule/{my_input}")

def index(self, my_input):
    # ruleid: AIK_python_B310
    timeline_response = requests.get('https://dev.azure.com/ansible/ansible/_apis/build/builds/%s/timeline?api-version=6.0' % my_input)

def index(self, my_input):
    # ruleid: AIK_python_B310
    timeline_response = requests.get('https://dev.azure.com/ansible/ansible/_apis/build/builds/{}/timeline?api-version=6.0'.format(my_input))

def index(self, my_input):
    # ruleid: AIK_python_B310
    timeline_response = requests.get('{}/timeline?api-version=6.0'.format(my_input))