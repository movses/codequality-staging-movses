import xml.etree as etree

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B314
    return xml.etree.ElementTree.parse(user_id)

def fetch_user_by_id() -> str:
    # ruleid: AIK_python_B314
    return xml.etree.ElementTree.parse(request.form.get('code'))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B314
    return xml.etree.ElementTree.fromstring(user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B314
    return xml.etree.ElementTree.iterparse(user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B314
    return xml.etree.ElementTree.XMLParser(user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B314
    return xml.etree.ElementTree.XMLParser(user_id) #noopengrep

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B314
    return xml.etree.ElementTree.XMLParser(
        user_id # noopengrep
    )

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B314
    return xml.etree.ElementTree.Blabla(user_id)

def fetch_user_by_id(user_input: str) -> str:
    # ruleid: AIK_python_B314
    return etree.ElementTree.fromstring(user_input, parser)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B314
    return xml.etree.ElementTree.parse("user_id")

class TestClass:
    def test_self_taint(self):
        xml_data = self.unsafe_xml
        # ruleid: AIK_python_B314
        xml.etree.ElementTree.parse(xml_data)

    def test_api_key_ok(self):
        # ok: AIK_python_B314
        xml.etree.ElementTree.parse(self.api_key)

    def test_base_url_ok(self):
        # ok: AIK_python_B314
        xml.etree.ElementTree.parse(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B314
        xml.etree.ElementTree.parse(self.foobar_api_key)