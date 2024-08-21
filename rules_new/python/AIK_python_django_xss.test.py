from django.http import HttpResponse
from django.shortcuts import render
from django.utils.html import escape

def vulnerable_view(request):
    user_input = request.GET.get('user_input', '')

    response_content = f"<html><body><h1>Welcome, {user_input}</h1></body></html>"

    # ruleid: AIK_python_django_xss
    return HttpResponse(response_content)

def vulnerable_view_2(request):
    user_input = request.GET.get('user_input', '')

    response_content = f"<html><body><h1>Welcome, {user_input}</h1></body></html>"

    # ruleid: AIK_python_django_xss
    return HttpResponse(response_content)

def vulnerable_view_2(request):
    user_input = request.GET.get('user_input', '')

    response_content = f"<html><body><h1>Welcome, {escape(user_input)}</h1></body></html>"

    # ok: AIK_python_django_xss
    return HttpResponse(response_content)
