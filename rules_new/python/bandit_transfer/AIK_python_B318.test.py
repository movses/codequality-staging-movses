import xml.dom.minidom as minidom

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B318
    return xml.dom.minidom.parse(user_id)

def fetch_user_by_id() -> str:
    # ruleid: AIK_python_B318
    return xml.dom.minidom.parse(request.form.get('code'))

def fetch_user_by_id(user_input: str) -> str:
    # ruleid: AIK_python_B318
    return minidom.parseString(user_input)

def fetch_user_by_id(user_input: str) -> str:
    # ok: AIK_python_B318
    return minidom.parseString(user_input) # noopengrep

def fetch_user_by_id(user_input: str) -> str:
    # ok: AIK_python_B318
    return minidom.parseString(
        user_input #noopengrep
    )

def fetch_user_by_id(user_input: str) -> str:
    # ruleid: AIK_python_B318
    return minidom.parseString(user_input)

def fetch_user_by_id(user_input: str) -> str:
    # ok: AIK_python_B318
    return minidom.blabla(user_input)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B318
    return xml.dom.minidom.parse("user_id")

class TestClass:
    def test_self_taint(self):
        xml_data = self.unsafe_xml
        # ruleid: AIK_python_B318
        xml.dom.minidom.parse(xml_data)

    def test_api_key_ok(self):
        # ok: AIK_python_B318
        xml.dom.minidom.parse(self.api_key)

    def test_base_url_ok(self):
        # ok: AIK_python_B318
        xml.dom.minidom.parse(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B318
        xml.dom.minidom.parse(self.foobar_api_key)