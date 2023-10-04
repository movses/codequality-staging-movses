import requests

s = requests.Session()
r = s.get("https://example.com", verify=False)
