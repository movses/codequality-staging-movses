import pickle
import dill
import jsonpickle
import shelve
import pandas

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return pickle.loads(input)

def do_call() -> str:
    # ruleid: AIK_python_B301
    return pickle.loads(request.form.get('code'))

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return pickle.loads("dangerous " + input)

def do_call(input: str) -> str:
    # ok: AIK_python_B301
    return pickle.loads("input")

def do_call(input: str) -> str:
    # ok: AIK_python_B301
    return pickle.loads(input) #noopengrep

def do_call(input: str) -> str:
    # ok: AIK_python_B301
    return pickle.loads(
        input #noopengrep
    )

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return pickle.load(input, fix_imports=True, encoding='ASCII')

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return pickle.Unpickler(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return dill.loads(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return dill.load(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return dill.Unpickler(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return shelve.open(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return shelve.DbfilenameShelf(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return jsonpickle.decode(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return jsonpickle.unpickler.decode(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return jsonpickle.unpickler.Unpickler(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B301
    return pandas.read_pickle(input)

class TestClass:
    def test_self_taint(self):
        data = self.unsafe_pickle_data
        # ruleid: AIK_python_B301
        pickle.loads(data)

    def test_api_key_ok(self):
        # ok: AIK_python_B301
        pickle.loads(self.api_key)

    def test_base_url_ok(self):
        # ok: AIK_python_B301
        pickle.loads(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B301
        pickle.loads(self.foobar_api_key)

