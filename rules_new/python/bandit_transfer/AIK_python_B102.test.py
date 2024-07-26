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

user_input = request.form.get('code')
try:
    # ruleid: AIK_python_B102
    exec("x = " + user_input)
except Exception as e:
    print("ERROR")
