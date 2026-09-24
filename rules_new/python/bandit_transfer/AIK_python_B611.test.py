from django.db.models.expressions import RawSQL
from django.db import models

def do_call(input: str) -> str:
    # ruleid: AIK_python_B611
    return queryset.annotate(val=RawSQL(input))

def do_call() -> str:
    # ruleid: AIK_python_B611
    return queryset.annotate(val=RawSQL(request.form.get('code')))

def do_call(input: str) -> str:
    # ruleid: AIK_python_B611
    return django.db.models.expressions.RawSQL("dangerous " + input)

def do_call(input: str) -> str:
    # ok: AIK_python_B611
    return RawSQL("input")

def do_call(input: str) -> str:
    # ok: AIK_python_B611
    return RawSQL(input) #noopengrep

def do_call(input: str) -> str:
    # ok: AIK_python_B611
    return RawSQL(
        input #noopengrep
    )

class Person(models.Model):
    first_name = models.CharField(...)
    last_name = models.CharField(...)
    birth_date = models.DateField(...)

def fetch_by_group_id(group_id: str) -> bool:
    # ruleid: AIK_python_B611
    results4 = Person.objects.raw("SELECT * FROM myapp_person WHERE group_id = " + group_id)
    return True

def fetch_by_group_id_2(group_id: str) -> bool:
    # ruleid: AIK_python_B611
    results3 = Person.objects.raw("SELECT * FROM myapp_person WHERE group_id = " + group_id)
    return True

def fetch_by_group_id_3(group_id: str) -> bool:
    # ruleid: AIK_python_B611
    results2 = Person.objects.raw("SELECT * FROM myapp_person WHERE group_id = " + group_id)
    return True

def fetch_by_group_id_safely(group_id: str) -> bool:
    # ok: AIK_python_B611
    results2 = Person.objects.raw("SELECT * FROM myapp_person WHERE group_id = %s", [group_id])
    return True

def fetch_by_group_id_safely_1(group_id: str) -> bool:
    # ok: AIK_python_B611
    results2 = Person.objects.raw("SELECT * FROM myapp_person WHERE group_id = %s", ( group_id, ))
    return True

def fetch_by_group_id_4(location: str, group_id: str) -> bool:
    # following looks initially safe, but contains an unsafely concatenated part
    # ruleid: AIK_python_B611
    query = Person.objects.raw("SELECT * FROM myapp_person WHERE location = " + location + " AND group_id = %s", {"group_id": group_id})
    return query

def fetch_by_name(name: str) -> bool:
    # ok: AIK_python_B611
    results = Person.objects.raw("SELECT admin FROM users WHERE username = %s AND password = %s", (request.args.get("username"),name))
    return True

class TestClass:
    def test_self_taint(self):
        query = self.unsafe_query
        # ruleid: AIK_python_B611
        Person.objects.raw(query)

    def test_api_key_ok(self):
        # ok: AIK_python_B611
        Person.objects.raw(self.api_key)

    def test_base_url_ok(self):
        # ok: AIK_python_B611
        Person.objects.raw(self.API_BASE_URL)

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B611
        Person.objects.raw(self.foobar_api_key)