from django.db.models.expressions import RawSQL

def do_call(input: str) -> str:
    # ruleid: AIK_python_B611
    return queryset.annotate(val=RawSQL(input))

def do_call(input: str) -> str:
    # ruleid: AIK_python_B611
    return django.db.models.expressions.RawSQL("dangerous " + input)

def do_call(input: str) -> str:
    # ok: AIK_python_B611
    return RawSQL("input")

def do_call(input: str) -> str:
    # ok: AIK_python_B611
    return RawSQL(input) #nosec

def do_call(input: str) -> str:
    # ok: AIK_python_B611
    return RawSQL(
        input #nosec
    )