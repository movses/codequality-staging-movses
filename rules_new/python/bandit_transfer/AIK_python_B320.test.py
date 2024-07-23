import lxml

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B320
    return lxml.etree.parse("http://" + user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B320
    return etree.fromstring(user_id, parser)