import lxml.etree as etree

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B320
    return lxml.etree.parse(user_id)

def fetch_user_by_id() -> str:
    # ruleid: AIK_python_B320
    return lxml.etree.parse(request.form.get('code'))

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B320
    return lxml.etree.fromstring(user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B320
    return lxml.etree.RestrictedElement(user_id, "test")

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B320
    return lxml.etree.RestrictedElement(user_id, "test") #noopengrep

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B320
    return lxml.etree.RestrictedElement(
        user_id, "test" #noopengrep
    )

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B320
    return lxml.etree.GlobalParserTLS(user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B320
    return lxml.etree.getDefaultParser(user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B320
    return lxml.etree.check_docinfo(user_id)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B320
    return lxml.etree.blabla(user_id)

def fetch_user_by_id(user_input: str) -> str:
    # ruleid: AIK_python_B320
    return etree.fromstring(user_input, parser)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B320
    return lxml.etree.parse("user_id")

def fetch_user_by_id(user_input: str) -> str:
    parser = etree.XMLParser(resolve_entities=False)
    # ok: AIK_python_B320
    return etree.fromstring(user_input, parser=parser)

def fetch_user_by_id(user_input: str) -> str:
    parser = etree.XMLParser(resolve_entities=False)
    # ruleid: AIK_python_B320
    return etree.fromstring(user_input)

def fetch_user_by_id(user_input: str) -> str:
    # ok: AIK_python_B320
    return etree.parse(user_input, etree.XMLParser(resolve_entities=False))

def fetch_user_by_id(user_input: str) -> str:
    # ok: AIK_python_B320
    return etree.parse(user_input, parser=etree.XMLParser(resolve_entities=False))

class TestClass:
    def test_self_taint(self):
        xml = self.unsafe_xml
        # ruleid: AIK_python_B320
        lxml.etree.parse(xml)

    def test_api_key_ok(self):
        # ok: AIK_python_B320
        lxml.etree.parse(self.api_key)

    def test_base_url_ok(self):
        # ok: AIK_python_B320
        lxml.etree.parse(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B320
        lxml.etree.parse(self.foobar_api_key)