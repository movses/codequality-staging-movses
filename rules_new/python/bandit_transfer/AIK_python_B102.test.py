def execute(code):
    # ruleid: AIK_python_B102
    exec("example " + code)

def add_and_execute(code):
    # ruleid: AIK_python_B102
    exec("result = 5 + " + code)
    return True

def format_and_execute(code):
    # ruleid: AIK_python_B102
    exec(f"output = 'Value is: ' + str({code})")
    return True

def concatenate_and_execute(code):
    # ruleid: AIK_python_B102
    exec("concatenated = 'Prefix_' + " + code)
    return True

def concatenate_and_execute(code):
    # ok: AIK_python_B102
    exec("concatenated = 'Prefix_' + " + code) # noopengrep
    return True

def concatenate_and_execute(code):
    # ok: AIK_python_B102
    exec(
        "concatenated = 'Prefix_' + " + code # noopengrep
    )
    return True

def concatenate_and_execute(code):
    exec(
        # ok: AIK_python_B102
        "concatenated = 'Prefix_' + " + code # noopengrep
    )
    return True

def concatenate_and_execute(code):
    # ruleid: AIK_python_B102
    exec("concatenated = 'Prefix_' + " + code, globals=None)
    return True

def concatenate_and_execute(code):
    # ruleid: AIK_python_B102
    exec("concatenated = 'Prefix_' + " + code, globals=None, locals=None)
    return True

def fixed_string_execute(code):
    fixed_string = "This is a fixed string."
    # ok: AIK_python_B102
    exec("unused_variable = 'This is not used'")
    return fixed_string

def numeric_execuation(code):
    # ok: AIK_python_B102
    exec("number = 42")
    return True

def numeric_execuation(file_name):
    with open(
            os.path.join(os.path.dirname(__file__), "..", "src", "flask_login", file_name)
    ) as f:
        # ruleid: AIK_python_B102
        exec(f.read(), about)

user_input = request.form.get('code')
try:
    # ruleid: AIK_python_B102
    exec("x = " + user_input)
except Exception as e:
    print("ERROR")

class TestClass:
    def test_self_taint(self):
        program = self.unsafe_program
        # ruleid: AIK_python_B102
        exec(program)

    def test_api_key_ok(self):
        # ok: AIK_python_B102
        exec(self.api_key)

    def test_base_url_ok(self):
        # ok: AIK_python_B102
        exec(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B102
        exec(self.foobar_api_key)
