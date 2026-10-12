import urllib
import requests

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B310
    return urllib.request.urlopen("be" + user_id)

def fetch_user_by_id() -> str:
    # ruleid: AIK_python_B310
    return urllib.request.urlopen("be" + request.form.get('code'))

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
    return urllib2.Request(url=user_id, data=params, headers=headers)#noopengrep

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B310
    return urllib2.Request(
        url=user_id, data=params, headers=headers # noopengrep
    )

def put(self, **kwargs):
    # ruleid: AIK_python_B310
    return requests.put(f'{self.API_BASE_URL}eewola')

def index(self, my_input):
    current_context = "https://test.be"

    # ok: AIK_python_B310
    req = requests.delete(f"{current_context}/schedule/{my_input}")

def index(self, my_input):
    # ok: AIK_python_B310
    timeline_response = requests.get('https://dev.azure.com/ansible/ansible/_apis/build/builds/%s/timeline?api-version=6.0' % my_input)

def index(self, my_input):
    # ok: AIK_python_B310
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

class TestClass:
    def test_self_taint(self):
        url = self.unsafe_url
        # ruleid: AIK_python_B310
        urllib.request.urlopen(url)

    def test_base_url(self):
        # ruleid: AIK_python_B310
        urllib.request.urlopen(self.base_url)

    def test_api_base_url(self):
        # ruleid: AIK_python_B310
        urllib.request.urlopen(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B310
        urllib.request.urlopen(self.foobar_api_key)