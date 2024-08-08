from django.db.models.query import QuerySet

def do_call(input: str) -> str:
    # ruleid: AIK_python_B610
    return QuerySet.extra(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B610
    return django.db.models.query.QuerySet.extra("dangerous " + input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B610
    return QuerySet.extra("input")

def do_call(input: str) -> str:
    # ok: AIK_python_B610
    return QuerySet.extra(input) #nosec

def do_call(input: str) -> str:
    # ok: AIK_python_B610
    return QuerySet.extra(
        input #nosec
    )