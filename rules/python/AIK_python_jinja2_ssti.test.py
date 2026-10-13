import os
import sys

import jinja2
import flask
from flask import Flask, request, session, render_template, render_template_string
from jinja2 import Environment, Template
from jinja2.nativetypes import NativeEnvironment, NativeTemplate
from jinja2.sandbox import SandboxedEnvironment, ImmutableSandboxedEnvironment
from django.template import Template as DjangoTemplate
from django.template import engines
from string import Template as StringTemplate

app = Flask(__name__)


@app.route("/tmpl")
def from_query():
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Template(request.args.get("t")).render()
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Template(source=request.args.get("t")).render()
    # ruleid: AIK_python_jinja2_ssti
    Template(request.form.get("t")).render()
    # ruleid: AIK_python_jinja2_ssti
    NativeTemplate(request.values.get("t")).render()
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Environment().from_string(request.get_json()["t"]).render()
    env = jinja2.Environment(autoescape=True)
    # ruleid: AIK_python_jinja2_ssti
    env.from_string(request.cookies.get("t")).render()
    # ruleid: AIK_python_jinja2_ssti
    env.compile(request.data)
    local_env = Environment()
    # ruleid: AIK_python_jinja2_ssti
    local_env.from_string(request.json["t"])
    native = NativeEnvironment()
    # ruleid: AIK_python_jinja2_ssti
    native.from_string(request.headers.get("X-Template"))
    # ruleid: AIK_python_jinja2_ssti
    flask.render_template_string(request.args["page"])
    # ruleid: AIK_python_jinja2_ssti
    render_template_string(request.args.get("page"))
    # ruleid: AIK_python_jinja2_ssti
    flask.stream_template_string(request.args.get("page"))
    # ruleid: AIK_python_jinja2_ssti
    stream_template_string(request.args.get("page"))
    # ruleid: AIK_python_jinja2_ssti
    app.jinja_env.from_string(request.args.get("page"))
    # ruleid: AIK_python_jinja2_ssti
    engines["jinja2"].from_string(request.args.get("layout"))
    template_source = request.args.get("t")
    # ruleid: AIK_python_jinja2_ssti
    render_template_string(template_source)


@app.route("/build")
def built_template():
    name = request.args.get("name")
    # ruleid: AIK_python_jinja2_ssti
    render_template_string("Hello " + name)
    # ruleid: AIK_python_jinja2_ssti
    render_template_string(f"Hello {name}")
    # ruleid: AIK_python_jinja2_ssti
    Template("<h1>%s</h1>" % name)
    # ruleid: AIK_python_jinja2_ssti
    Template("<h1>{}</h1>".format(name))


@app.route("/safe-context")
def safe_context():
    name = request.args.get("name")
    env = Environment(autoescape=True)
    # ok: AIK_python_jinja2_ssti
    render_template_string("Hello {{ name }}", name=name)
    # ok: AIK_python_jinja2_ssti
    stream_template_string("Hello {{ name }}", name=name)
    # ok: AIK_python_jinja2_ssti
    jinja2.Template("Hello {{ name }}").render(name=name)
    # ok: AIK_python_jinja2_ssti
    env.from_string("Hello {{ name }}").render(name=name)
    # ok: AIK_python_jinja2_ssti
    render_template("hello.html", name=name)
    # ok: AIK_python_jinja2_ssti
    env.get_template(name)
    # ok: AIK_python_jinja2_ssti
    app.jinja_env.get_template(name)


@app.route("/hello/<page>")
def path_param(page):
    # ruleid: AIK_python_jinja2_ssti
    return render_template_string(page)


@app.get("/layout")
def typed_param(layout: str):
    # ruleid: AIK_python_jinja2_ssti
    return Template(layout)


def helper(body):
    env = Environment(autoescape=True)
    # ruleid: AIK_python_jinja2_ssti
    return env.from_string(body).render()


class Renderer:
    def __init__(self):
        self.env = Environment(autoescape=True)
        self.template = "Hello {{ name }}"

    def render(self, name):
        # ok: AIK_python_jinja2_ssti
        return self.env.from_string(self.template).render(name=name)


def session_template():
    # ruleid: AIK_python_jinja2_ssti
    Template(session.get("template"))
    # ruleid: AIK_python_jinja2_ssti
    Template(input("template"))
    # ruleid: AIK_python_jinja2_ssti
    Template(sys.argv[1])


def sandbox(user_template):
    # ok: AIK_python_jinja2_ssti
    SandboxedEnvironment().from_string(user_template).render()
    # ok: AIK_python_jinja2_ssti
    ImmutableSandboxedEnvironment().from_string(user_template).render()
    assigned = SandboxedEnvironment()
    # ok: AIK_python_jinja2_ssti
    assigned.from_string(user_template)


@app.post("/async-layout")
async def async_view(layout):
    # ruleid: AIK_python_jinja2_ssti
    return Template(layout)


def other_sources():
    # ruleid: AIK_python_jinja2_ssti
    Template(raw_input("template"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.environment.Template(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.nativetypes.NativeTemplate(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    flask.templating.render_template_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    render_template_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Environment(autoescape=True).from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    engines['jinja2'].from_string(request.args.get("t"))


def not_ssti(user_template, name):
    # ok: AIK_python_jinja2_ssti
    StringTemplate(user_template).substitute(name=name)
    # ok: AIK_python_jinja2_ssti
    DjangoTemplate(user_template)
    # ok: AIK_python_jinja2_ssti
    Template(os.environ["EMAIL_TEMPLATE"])
    # ok: AIK_python_jinja2_ssti
    Environment().from_string(open("email.j2").read())
    # ok: AIK_python_jinja2_ssti
    render_template(user_template, name=name)


class Page:
    def show(cls, name):
        template = cls.prefix + " {{ name }}"
        # ok: AIK_python_jinja2_ssti
        return Template(template).render(name=name)


def qualified_alias(user_template):
    import jinja2 as j2
    import quart
    from jinja2 import Environment as JinjaEnvironment
    from jinja2 import Template as JinjaTemplate
    from jinja2.sandbox import SandboxedEnvironment
    from quart import render_template_string
    from string import Template

    # ruleid: AIK_python_jinja2_ssti
    j2.Template(user_template)
    env = j2.Environment()
    # ruleid: AIK_python_jinja2_ssti
    env.from_string(user_template)
    # ruleid: AIK_python_jinja2_ssti
    j2.Environment().from_string(user_template)
    # ruleid: AIK_python_jinja2_ssti
    quart.render_template_string(user_template)
    # ruleid: AIK_python_jinja2_ssti
    JinjaTemplate(user_template)
    # ruleid: AIK_python_jinja2_ssti
    JinjaEnvironment().from_string(user_template)
    # ruleid: AIK_python_jinja2_ssti
    render_template_string(user_template)
    # ok: AIK_python_jinja2_ssti
    Template(user_template).substitute()
    sandbox = SandboxedEnvironment()
    # ok: AIK_python_jinja2_ssti
    sandbox.from_string(user_template)

    # ruleid: AIK_python_jinja2_ssti
    j2.Template(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    env.from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    j2.Environment().from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    quart.render_template_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    JinjaTemplate(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    JinjaEnvironment().from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    j2.Template(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    j2.environment.Template(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    j2.Environment().from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    j2.Environment().compile(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    j2.nativetypes.NativeTemplate(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    j2.nativetypes.NativeEnvironment().from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    env.from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    env.compile(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    JinjaTemplate(source=request.args.get("t"))
    env_alias = JinjaEnvironment()
    # ruleid: AIK_python_jinja2_ssti
    env_alias.from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    env_alias.from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    env_alias.compile(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    JinjaEnvironment().from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    JinjaEnvironment().compile(request.args.get("t"))


def safe_alias(name):
    import jinja2 as j2
    from quart import render_template_string

    # ok: AIK_python_jinja2_ssti
    j2.Template("Hello {{ name }}").render(name=name)
    # ok: AIK_python_jinja2_ssti
    render_template_string("Hello {{ name }}", name=name)


def sink_keywords():
    import quart

    # ruleid: AIK_python_jinja2_ssti
    jinja2.environment.Template(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.nativetypes.NativeTemplate(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Environment().from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Environment().compile(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.nativetypes.NativeEnvironment().from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.nativetypes.NativeEnvironment().from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    flask.render_template_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    flask.stream_template_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    flask.templating.stream_template_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    quart.render_template_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    quart.render_template_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    quart.stream_template_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    stream_template_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    NativeTemplate(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    NativeEnvironment().from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    NativeEnvironment().from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    app.jinja_env.from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    app.jinja_env.compile(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    engines["jinja2"].from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    Template(source=request.args.get("t"))
    env = Environment()
    # ruleid: AIK_python_jinja2_ssti
    env.from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    Environment().from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    Environment().from_string(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    Environment().compile(request.args.get("t"))
    native = NativeEnvironment()
    # ruleid: AIK_python_jinja2_ssti
    native.from_string(source=request.args.get("t"))


def environment_template_alias():
    from jinja2.environment import Template as EnvTemplate

    # ruleid: AIK_python_jinja2_ssti
    EnvTemplate(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    EnvTemplate(source=session.get("template"))


def native_alias():
    from jinja2.nativetypes import NativeEnvironment as NativeEnv

    # ruleid: AIK_python_jinja2_ssti
    NativeEnv().from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    NativeEnv().from_string(source=request.args.get("t"))
    env = NativeEnv()
    # ruleid: AIK_python_jinja2_ssti
    env.from_string(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    env.from_string(source=input("template"))


@app.route("/legal/terms/<business_id>")
def terms_of_service(business_id):
    business = Business.query.get_or_404(business_id)
    html = f"<h1>Terms of Service</h1><p><strong>{business.name}</strong></p>"
    # ruleid: AIK_python_jinja2_ssti
    return render_template_string(html)


@bp.route("/between/<user_id>")
@login_required
def between(user_id):
    # ruleid: AIK_python_jinja2_ssti
    return render_template_string(user_id)


@login_required
@router.get("/above/<page>")
async def deco_above(page):
    # ruleid: AIK_python_jinja2_ssti
    return render_template_string(page)


@app.put("/items/<item>")
def put_item(item):
    # ruleid: AIK_python_jinja2_ssti
    render_template_string(item)


@app.delete("/items/<item_id>")
def delete_item(cls, item_id):
    # ok: AIK_python_jinja2_ssti
    render_template_string(cls)
    # ruleid: AIK_python_jinja2_ssti
    render_template_string(item_id)


@app.patch("/items/<item>")
def patch_item(self, item):
    # ok: AIK_python_jinja2_ssti
    render_template_string(self)
    # ruleid: AIK_python_jinja2_ssti
    render_template_string(item)


@app.route("/")
def index():
    return render_page(request.args.get("page"))


def render_page(page):
    # ruleid: AIK_python_jinja2_ssti
    return render_template_string(page)


def render_constant():
    # ok: AIK_python_jinja2_ssti
    return render_page("Hello {{ name }}")


@app.route("/from-file")
def from_uploaded_template():
    path = request.args.get("path")
    with open(path) as handle:
        # ruleid: AIK_python_jinja2_ssti
        return render_template_string(handle.read())


def library_wrappers():
    def render_template_string(source, **context):
        # ruleid: AIK_python_jinja2_ssti
        template = app.jinja_env.from_string(source)
        return _render(app, template, context)

    def stream_template_string(source, **context):
        # ruleid: AIK_python_jinja2_ssti
        template = app.jinja_env.from_string(source)
        return _stream(app, template, context)


def _render_jinja(u):
    # ruleid: AIK_python_jinja2_ssti
    return jinja2.Template(u).render(**self.templates)


def _process_gen(self, gens):
    for gen in gens:
        # ruleid: AIK_python_jinja2_ssti
        key = jinja2.Template(gen["key"]).render(**pr, **self.templates)
        # ruleid: AIK_python_jinja2_ssti
        url = jinja2.Template(gen["url"]).render(**pr, **self.templates)


def document_pdf_generation(hxd, dict_to_merge, template_str, **kwargs):
    # ruleid: AIK_python_jinja2_ssti
    template = jinja2.Template(template_str)


class Report:
    def __init__(self, template_text, template_format="jinja2"):
        self.env = jinja2.Environment()
        # ruleid: AIK_python_jinja2_ssti
        self.template = self.env.from_string(template_text)


def cache_page_fragment(template_name, context_hash, **context):
    # ruleid: AIK_python_jinja2_ssti
    return render_template_string(template_name, **context)


def render_template(template_string, data):
    # ruleid: AIK_python_jinja2_ssti
    template = jinja2.Template(template_string)
    return template.render(data)


def generate_markdown(categories, template_path, output_dir):
    with open(template_path, "r", encoding="utf-8") as file:
        template_content = file.read()
    # ruleid: AIK_python_jinja2_ssti
    template = jinja2.Template(template_content)


def write_template_file(fs, template_path, target_path, **kwargs):
    with open(template_path, "r") as f:
        # ruleid: AIK_python_jinja2_ssti
        template = jinja2.Template(f.read())


def template(tmpl, env, out):
    with open(tmpl, "r", encoding="utf-8") as tp:
        # ruleid: AIK_python_jinja2_ssti
        op.write(jinja2.Template(tp.read()).render(**env_data))


def render_template_to_html(cls, template, params):
    with open(template) as f:
        # ruleid: AIK_python_jinja2_ssti
        rtemplate = jinja2.Environment(loader=loader, autoescape=True).from_string(f.read())


def fixed():
    return "Hello {{ name }}"


def render_fixed():
    # ok: AIK_python_jinja2_ssti
    render_template_string(fixed(), name=request.args.get("name"))


def compile_expression_sinks(expr):
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Environment().compile_expression(request.args.get("t"), undefined_to_none=True)
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Environment().compile_expression(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.Environment().compile_expression(expr)
    env = jinja2.Environment()
    # ruleid: AIK_python_jinja2_ssti
    env.compile_expression(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    env.compile_expression(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    Environment().compile_expression(expr)
    # ruleid: AIK_python_jinja2_ssti
    Environment().compile_expression(source=request.args.get("t"))
    local_env = Environment()
    # ruleid: AIK_python_jinja2_ssti
    local_env.compile_expression(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    local_env.compile_expression(source=expr)
    # ruleid: AIK_python_jinja2_ssti
    jinja2.nativetypes.NativeEnvironment().compile_expression(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    jinja2.nativetypes.NativeEnvironment().compile_expression(source=request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    NativeEnvironment().compile_expression(request.headers.get("X-Template"))
    # ruleid: AIK_python_jinja2_ssti
    NativeEnvironment().compile_expression(source=request.args.get("t"))
    native = NativeEnvironment()
    # ruleid: AIK_python_jinja2_ssti
    native.compile_expression(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    native.compile_expression(source=expr)
    # ruleid: AIK_python_jinja2_ssti
    app.jinja_env.compile_expression(request.args.get("t"))
    # ruleid: AIK_python_jinja2_ssti
    app.jinja_env.compile_expression(source=request.args.get("t"))
    # ok: AIK_python_jinja2_ssti
    SandboxedEnvironment().compile_expression(expr)
    # ok: AIK_python_jinja2_ssti
    SandboxedEnvironment().compile_expression(source=expr)
    # ok: AIK_python_jinja2_ssti
    ImmutableSandboxedEnvironment().compile_expression(expr)
    assigned = SandboxedEnvironment()
    # ok: AIK_python_jinja2_ssti
    assigned.compile_expression(expr)
    # ok: AIK_python_jinja2_ssti
    assigned.compile_expression(source=expr)
