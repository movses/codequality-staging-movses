from requests import post

# ruleid: AIK_python_B501
requests.get("test", verify=False)
# ruleid: AIK_python_B501
post("test", verify=False)
# ok: AIK_python_B501
requests.get("test", verify=True)
# ok: AIK_python_B501
requests.get("test", verify=False)#nosec
