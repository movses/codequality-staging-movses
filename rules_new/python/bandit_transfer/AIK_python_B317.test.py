import xml.sax as sax

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B317
    return xml.sax.parse(user_id)

def fetch_user_by_id() -> str:
    # ruleid: AIK_python_B317
    return xml.sax.parse(request.form.get('code'))

def fetch_user_by_id(user_input: str) -> str:
    # ruleid: AIK_python_B317
    return xml.sax.parseString(user_input)

def fetch_user_by_id(user_input: str) -> str:
    # ruleid: AIK_python_B317
    return xml.sax.make_parser(user_input)

def fetch_user_by_id(user_input: str) -> str:
    # ruleid: AIK_python_B317
    return sax.make_parser(user_input)

def fetch_user_by_id(user_input: str) -> str:
    # ok: AIK_python_B317
    return xml.sax.make_parser(user_input)#noopengrep

def fetch_user_by_id(user_input: str) -> str:
    # ok: AIK_python_B317
    return xml.sax.make_parser(
        user_input #noopengrep
    )

def fetch_user_by_id(user_input: str) -> str:
    # ok: AIK_python_B317
    return xml.sax.blabla(user_input)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B317
    return xml.sax.parse("user_id")

class TestClass:
    def test_self_taint(self):
        xml_data = self.unsafe_xml
        # ruleid: AIK_python_B317
        xml.sax.parse(xml_data)

    def test_api_key_ok(self):
        # ok: AIK_python_B317
        xml.sax.parse(self.api_key)

    def test_base_url_ok(self):
        # ok: AIK_python_B317
        xml.sax.parse(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B317
        xml.sax.parse(self.foobar_api_key)