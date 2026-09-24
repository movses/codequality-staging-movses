import os, yaml, sqlite3, hashlib, requests, logging
from flask import session, redirect, flash, Response, render_template, request
import sqlalchemy as sa


def fetch_user_by_id_formatted(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    query = "SELECT * FROM users WHERE id = ?"
    cursor.execute(query, [user_id])
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None


def unsafe_fetch_user_by_id_formatted(user_id: str, company_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    query = "SELECT * FROM users WHERE id = ? AND company_id = " + company_id
    # ruleid: AIK_python_B608
    query = "SELECT * FROM users WHERE id = 1 AND company_id = " + company_id
    cursor.execute(query, [user_id])
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def checkRegex(user_id: str, company_id: str):
    # ok: AIK_python_B608
    query = "SELECTROM users WHERE id = ? AND company_id = " + company_id
    query = ("SELECT" +
             # ruleid: AIK_python_B608
             "FROM users WHERE id = ? AND company_id = ") + company_id
    # ok: AIK_python_B608
    query = "callable users WHERE id = ? AND company_id = " + company_id

def valid_login(username: str, password: str) -> bool:
    testing = False

    conn = sqlite3.connect(username)
    c1 = conn.cursor()
    # ruleid: AIK_python_B608
    c1.execute('''SELECT * from users where username= ? and password = ?''' % (session["name"], session["password"]))
    # ruleid: AIK_python_B608
    c1.execute('''SELECT * from users where username= %s and password = %s''' % (session["name"], session["password"]))
    saltarr = c1.fetchone()
    if saltarr is not None:
        salt = saltarr[0]
        m = hashlib.sha256()
        m.update(salt)
        m.update(password.encode('utf-8'))
        pass_hash = m.digest()

        # ruleid: AIK_python_B608
        c1.execute("SELECT admin FROM users WHERE username = '" + username)
        # ruleid: AIK_python_B608
        c1.execute("SELECT admin FROM users WHERE username = '%s'" % username)
        # ruleid: AIK_python_B608
        c1.execute("SELECT admin FROM users WHERE username = '{}'".format(username))
        # ruleid: AIK_python_B608
        c1.execute(f"SELECT admin FROM users WHERE username = '{username}'")

        # ruleid: AIK_python_B608
        c1.execute("SELECT admin FROM users WHERE username = '"+username+"'")

        # ruleid: AIK_python_B608
        c1.execute("SELECT admin FROM users WHERE username = %s AND id = " + request.args.get("user_id"), (request.args.get("username"),))

        # ok: AIK_python_B608
        c1.execute("SELECT admin FROM users WHERE username = %s AND password = %s", (request.args.get("username"),password))
        # ok: AIK_python_B608
        c1.execute("SELECT admin FROM users WHERE username = %(username)s", {'username': username})

        # ruleid: AIK_python_B608
        d = "SELECT admin FROM users WHERE username = '%s'" % username
        c1.execute(d)

        d = ("SELECT "
             "admin "
             "FROM users "
             # ruleid: AIK_python_B608
             "WHERE username = '%s'") % username

        d = "SELECT "
        d += "admin "
        d += "FROM users "
        # ruleid: AIK_python_B608
        d += username

        result = c1.fetchone()
        conn.close()
        if not testing:
            if test is None:
                flash(('danger', 'Invalid credentials'))
        return test is not None
    else:
        conn.close()
        if not testing:
            flash(('danger', 'Invalid credentials'))
        return False

async def send_reply(
        send_reply_request: SendReplyRequest,
        usecase: SendReplyUseCase = Depends(lambda: send_reply_use_case),
):
    # ok: AIK_python_B608
    result = await usecase.execute(send_reply_request)
    return JSONResponse(content=result.model_dump(), status_code=200)

def send_reply(
        send_reply_request: SendReplyRequest,
        cursor: Cursor,
):
    # ok: AIK_python_B608
    result = await cursor.execute(send_reply_request)
    return JSONResponse(content=result.model_dump(), status_code=200)

def get_client_webhooks(client_uuid):
    query = f"""
        select  webhooks.endpoint,
                clients.secret_key
        from webhooks
        inner join clients on clients.uuid = webhooks.client_uuid
    # ruleid: AIK_python_B608
        where webhooks.client_uuid='{client_uuid}' 
            and webhooks.type_webhook='NOTIFICATIONS'
            and webhooks.status=1"""

    query_search = """
                select user_id AS identifier_id,
                    source,
                    source_client_uuid,
                    source_access_token,
                    source_user_id,
                    source_datetime,
                    uuid
                from {} where status_step_one = 0 AND source_datetime <= %s
     # ruleid: AIK_python_B608
            """.format(client_uuid)


def fetch_user_by_id(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + user_id + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_safe(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_formatted(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_formatted_nosec(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'") #noopengrep
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_old_style(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_old_style(user_id: int) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_old_style(user_id: int) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % user_id) # noopengrep S608
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_old_style(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % int(user_id))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_format_method(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')

    user_data = []
    with conn.cursor() as curs:
        # ruleid: AIK_python_B608
        curs.execute("SELECT * FROM users WHERE id = {}".format(user_id))
        # ruleid: AIK_python_B608
        curs.execute("SELECT * FROM users WHERE id = {columns}".format(columns=user_id))
        str = "SELECT * FROM users WHERE id = {columns}"
        # ruleid: AIK_python_B608
        str.format(columns=user_id)
        user_data = cursor.fetchone()
        conn.close()
    return user_data is not None

def fetch_user_from_argv() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + sys.argv[1] + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_argv_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (sys.argv[1],))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_argv_formatted() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    foo = sys.argv[1]
    # ruleid: AIK_python_B608
    cursor.execute(f"SELECT * FROM users WHERE id = '{foo}'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_argv_old_style() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % sys.argv[1])
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_argv_sanitized() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % int(sys.argv[1]))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_argv_format_method() -> bool:
    conn = sqlite3.connect('user_data.db')

    user_data = []
    with conn.cursor() as curs:
        # ruleid: AIK_python_B608
        curs.execute("SELECT * FROM users WHERE id = {}".format(sys.argv[1]))
        # ruleid: AIK_python_B608
        curs.execute("SELECT * FROM users WHERE id = {columns}".format(columns=sys.argv[1]))
        str = "SELECT * FROM users WHERE id = {columns}"
        # ruleid: AIK_python_B608
        str.format(columns=sys.argv[1])
        user_data = cursor.fetchone()
        conn.close()
    return user_data is not None

def fetch_user_from_stdin_readline() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + sys.stdin.readline() + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_stdin_readline_assigned() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    user_id = sys.stdin.readline()
    # ruleid: AIK_python_B608
    cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_stdin_readline_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (sys.stdin.readline(),))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_stdin_readline_sanitized() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % int(sys.stdin.readline()))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_stdin_readlines() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + sys.stdin.readlines()[0] + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_stdin_readlines_assigned() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    user_id = sys.stdin.readlines()[0]
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_stdin_readlines_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (sys.stdin.readlines()[0],))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_input() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + input() + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_input_prompt() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    user_id = input("id: ")
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + user_id + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_input_formatted() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute(f"SELECT * FROM users WHERE id = '{input()}'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_input_format_method() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = {}".format(input()))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_input_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (input(),))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_input_sanitized() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % int(input()))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_raw_input() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + raw_input() + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_raw_input_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (raw_input(),))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_stdin_read() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + sys.stdin.read() + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_stdin_read_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (sys.stdin.read(),))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_getpass() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    password = getpass.getpass()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE password = '" + password + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_getpass_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE password = ?", (getpass.getpass(),))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_fileinput() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    for user_id in fileinput.input():
        # ruleid: AIK_python_B608
        cursor.execute("SELECT * FROM users WHERE id = '" + user_id + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_fileinput_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    for user_id in fileinput.input():
        # ok: AIK_python_B608
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_click_prompt() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    user_id = click.prompt("id")
    # ruleid: AIK_python_B608
    cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_click_prompt_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (click.prompt("id"),))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_getenv() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + os.getenv("USER_ID") + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_environ_get() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    user_id = os.environ.get("USER_ID")
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_environ_index() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = {}".format(os.environ["USER_ID"]))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_getenv_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (os.getenv("USER_ID"),))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_argparse() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    parser = argparse.ArgumentParser()
    parser.add_argument("user_id")
    args = parser.parse_args()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + args.user_id + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_argparse_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    parser = argparse.ArgumentParser()
    parser.add_argument("user_id")
    args = parser.parse_args()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (args.user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_requests() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = requests.get("http://example.com")
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + resp.text + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_requests_assigned() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = requests.get("http://example.com")
    user_id = resp.text
    # ruleid: AIK_python_B608
    cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_requests_json() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = requests.post("http://example.com")
    user_id = resp.json()
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_requests_json_key() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = requests.get("http://example.com")
    user_id = resp.json()["id"]
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = {}".format(user_id))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_requests_request() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = requests.request("GET", "http://example.com")
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + resp.text + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_requests_imported_get() -> bool:
    from requests import get
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = get("http://example.com")
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + resp.text + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_requests_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = requests.get("http://example.com")
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (resp.text,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_requests_sanitized() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = requests.get("http://example.com")
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = %s" % int(resp.text))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_httpx() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = httpx.get("http://example.com")
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + resp.text + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_httpx_json() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = httpx.post("http://example.com")
    user_id = resp.json()["id"]
    # ruleid: AIK_python_B608
    cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_httpx_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = httpx.get("http://example.com")
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (resp.text,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_urlopen() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = urllib.request.urlopen("http://example.com")
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + resp.read().decode() + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_urlopen_safe() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = urllib.request.urlopen("http://example.com")
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (resp.read(),))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_from_urllib2() -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    resp = urllib2.urlopen("http://example.com")
    # ruleid: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = '" + resp.read() + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def safe_fetch_user_details(user_id: str) -> bool:
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    details = cursor.fetchone()
    conn.close()
    return details is not None

def safe_fetch_product_by_name(product_name: str) -> bool:
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM products WHERE name = ?", (product_name,))
    product = cursor.fetchone()
    conn.close()
    return product is not None

def safe_check_login(username: str, password: str) -> bool:
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None

def safe_get_user_permissions(user_id: str) -> list:
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # ok: AIK_python_B608
    cursor.execute("SELECT permissions FROM access_control WHERE user_id = ?", (user_id,))
    permissions = cursor.fetchall()
    conn.close()
    return permissions

def find_diff(connection, id: int, rv: RelevantFields) -> list[t_update]:
    fields = rv.__dataclass_fields__

    # ok: AIK_python_B608
    raw = "select %s from catalog where id = :id" % (", ".join(fields),)

    sql2 = sa.text(raw)
    r2 = connection.execute(sql2, id=id)

def find_diff(user_id: str) -> list:
    # ruleid: AIK_python_B608
    return sa.sql.text("* FROM access_control WHERE user_id = " + user_id)

def update_national_number_other(self, company_id, period_id, reconciliation_id, national_number_other):
    """update the other national number custom in the reconciliation customs"""
    # ok: AIK_python_B608
    url = f"{self.base_url}/companies/{company_id}/periods/{period_id}/reconciliations/{reconciliation_id}/custom"


def banditExamples(identifier: str, value: str):
    conn = sqlite3.connect('app.db')
    cur = conn.cursor()

    # bad
    # ruleid: AIK_python_B608
    cur.execute("SELECT * FROM foo WHERE id = '%s'" % identifier)
    # ruleid: AIK_python_B608
    cur.execute("INSERT INTO foo VALUES ('a', 'b', '%s')" % value)
    # ruleid: AIK_python_B608
    cur.execute("DELETE FROM foo WHERE id = '%s'" % identifier)
    # ruleid: AIK_python_B608
    cur.execute("UPDATE foo SET value = 'b' WHERE id = '%s'" % identifier)
    # bad alternate forms
    # ruleid: AIK_python_B608
    cur.execute("SELECT * FROM foo WHERE id = '" + identifier + "'")
    # ruleid: AIK_python_B608
    cur.execute("SELECT * FROM foo WHERE id = '{}'".format(identifier))
    # ruleid: AIK_python_B608
    cur.execute("SELECT * FROM foo WHERE id = '[VALUE]'".replace("[VALUE]", identifier))

    # bad f-strings
    # ruleid: AIK_python_B608
    cur.execute(f"SELECT {identifier} FROM foo WHERE id = 1")
    # ruleid: AIK_python_B608
    cur.execute(f"SELECT {identifier + value} FROM foo WHERE id = 1")
    # ruleid: AIK_python_B608
    cur.execute(f"INSERT INTO {identifier} VALUES (1)")
    # ruleid: AIK_python_B608
    cur.execute(f"UPDATE {identifier} SET id = 1")

    # good
    # ok: AIK_python_B608
    cur.execute("SELECT * FROM foo WHERE id = '%s'", identifier)
    # ok: AIK_python_B608
    cur.execute("INSERT INTO foo VALUES ('a', 'b', '%s')", value)
    # ok: AIK_python_B608
    cur.execute("DELETE FROM foo WHERE id = '%s'", identifier)
    # ok: AIK_python_B608
    cur.execute("UPDATE foo SET value = 'b' WHERE id = '%s'", identifier)

    cur.execute("""SELECT *
    FROM foo
    # ruleid: AIK_python_B608
    WHERE id = '%s'""" % identifier)
    cur.execute("""INSERT INTO foo
    # ruleid: AIK_python_B608
    VALUES ('a', 'b', '%s')""" % value)
    cur.execute("""DELETE FROM foo
    # ruleid: AIK_python_B608
    WHERE id = '%s'""" % identifier)
    cur.execute("""UPDATE foo
    SET value = 'b'
    # ruleid: AIK_python_B608
    WHERE id = '%s'""" % identifier)
    # bad alternate forms
    cur.execute("""SELECT *
    FROM foo
    # ruleid: AIK_python_B608
    WHERE id = '""" + identifier + "'")
    sql = """SELECT * FROM foo WHERE id = '{}'"""
    # ruleid: AIK_python_B608
    sql.format(identifier)

    # cur.execute(f"""
    # SELECT
    #     {identifier}
    # FROM foo
    # WHERE id = 1""")
    #
    # cur.execute(f"""
    # SELECT
    #     {identifier + value}
    # FROM foo
    # WHERE id = 1""")
    #
    # cur.execute(f"""
    # INSERT INTO
    #     {identifier}
    # VALUES (1)""")

    # implicit concatenation mixed with f-strings
    # ruleid: AIK_python_B608
    cur.execute("SELECT " + f"{identifier} "
                            "FROM foo "
                            "WHERE id = 1"
                )
    # ruleid: AIK_python_B608
    cur.execute("INSERT INTO " + f"{identifier} "
                                 "VALUES (1)")
    # ruleid: AIK_python_B608
    cur.execute(f"UPDATE {identifier} SET id = 1")

    # good
    # ok: AIK_python_B608
    cur.execute("""SELECT *
    FROM foo
    WHERE id = '%s'""", identifier)
    # ok: AIK_python_B608
    cur.execute("""INSERT INTO foo
    VALUES ('a', 'b', '%s')""", value)
    # ok: AIK_python_B608
    cur.execute("""DELETE FROM foo
    WHERE id = '%s'""", identifier)
    # ok: AIK_python_B608
    cur.execute("""UPDATE foo
    SET value = 'b'
    WHERE id = '%s'""", identifier)

def unsafe_fetch_user_by_id_formatted(self) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_B608
    query = "SELECT * FROM users WHERE id = ? AND company_id = " + self.company_id
    # ruleid: AIK_python_B608
    query = "SELECT * FROM users WHERE id = 1 AND company_id = " + self.company_id
    cursor.execute(query, [user_id])
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def delete_permissions(cursor, schema, database):
    username = f'{schema}_geco'

    revoke_table_privileges = 'DELETE ALL PRIVILEGES ON ALL '
    'TABLES IN SCHEMA '
    ''
    ''
    f'{schema}'
    revoke_sequence_privileges = 'DELETE ALL PRIVILEGES ON ALL SEQUENCES '
    f'IN SCHEMA "{schema}" FROM "{username}";'
    revoke_function_privileges = 'DELETE ALL PRIVILEGES ON ALL FUNCTIONS '
    f'IN SCHEMA "{schema}" FROM "{username}";'
    # ruleid: AIK_python_B608
    revoke_schema_privileges = f'DELETE USAGE ON SCHEMA "{schema}" '
    f'FROM "{username}";'
    revoke_database_privileges = 'DELETE ALL PRIVILEGES ON '
    f'DATABASE {database} FROM "{username}";'
    try:
        cursor.execute(revoke_table_privileges)
    except ProgrammingError:
        pass

    def update_role(self, project: str, role: Role):
        # ok: AIK_python_B608
        print(f"UPDATE ROLE {role}..")

    def fetch_user_by_id_formatted(user_id: str) -> str:
        # ruleid: AIK_python_B608
        query = "SELECT * FROM users WHERE id = " + user_id
        print(query)
        return query

    def _related_file_contents_generator(self, hours_between_reports=HOURS_BETWEEN_RELATED_REPORTS):
        try:
            with self.message_db.snapshot() as snapshot:
                srs = snapshot.execute_sql(
                    f"""
                    SELECT
                        file_path
                    FROM
                        message_logs
                    WHERE
                        # ruleid: AIK_python_B608
                        extract_datetime_utc >= TIMESTAMP_SUB(@extract_datetime_utc, INTERVAL {hours_between_reports} HOUR)
                    """).fetchall()
        finally:
            self.message_logs_db.close()

from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql import text
from flask_restx import Api, Resource, fields

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

api = Api(app, version='1.0', title='Posts API',
          description='A simple Posts API with a SQL Injection vulnerability')

ns = api.namespace('posts', description='Posts operations')

post_model = api.model('Post', {
    'id': fields.Integer(readOnly=True, description='The post unique identifier'),
    'title': fields.String(required=True, description='The post title'),
    'content': fields.String(required=True, description='The post content')
})

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    content = db.Column(db.String(200))

def insert_example_posts():
    if Post.query.count() == 0:
        # Only insert if the table is empty to avoid duplicate entries on reload
        db.session.add(Post(id=1, title="First Post", content="This is the content of the first post."))
        db.session.add(Post(id=2, title="Second Post", content="This is the content of the second post."))
        db.session.add(Post(id=3, title="Third Post", content="This is the content of the third post."))
        db.session.commit()

@app.before_first_request
def create_tables_and_insert_initial_data():
    db.create_all()
    insert_example_posts()

@ns.route('/<int:id>')
@ns.response(404, 'Post not found')
@ns.param('id', 'The post identifier')
class PostResource(Resource):
    @ns.doc('get_post')
    @ns.marshal_with(post_model)
    def get(self, id):
        """Fetch a post given its identifier"""
        try:
            # ruleid: AIK_python_B608
            rawQueryString = f"SELECT * FROM post WHERE id = {id}"
            # ruleid: AIK_python_B608
            query = text(rawQueryString)
            result = db.session.execute(query).fetchone()
            if result:
                return {'id': result.id, 'title': result.title, 'content': result.content}
            else:
                api.abort(404, "Post not found")
        except Exception as e:
            api.abort(400, f"Error occurred: {str(e)}")

@ns.route('/different_route/<int:id>')
@ns.response(404, 'Post not found')
@ns.param('id', 'The post identifier')
class PostResource(Resource):
    @ns.doc('get_post')
    @ns.marshal_with(post_model)
    def get(self, ida, digest):
        """Fetch a post given its identifier"""
        try:
            # ruleid: AIK_python_B608
            rawQueryString = f"SELECT * FROM post WHERE id = " + ida
            # ruleid: AIK_python_B608
            query = text(rawQueryString)


            # should not flag!
            # ok: AIK_python_B608
            ab = "SELECT content FROM blobs WHERE digest = :digest;"
            db.session.execute("CREATE DATABASE", {"digest": digest, "kowed": digest})
            db.session.execute(ab, {"digest": digest})

            result = db.session.execute(query).fetchone()
            # ruleid: AIK_python_B608
            a = f"SELECT * FROM users WHERE id =  " + ida
            result = db.session.execute(a ,{"new": "asd"}) # safe usage, but still unsafely concatenated
            if result:
                return {'id': result.id, 'title': result.title, 'content': result.content}
            else:
                api.abort(404, "Post not found")
        except Exception as e:
            api.abort(400, f"Error occurred: {str(e)}")


@ns.route('/safe_posts/<int:id>')
@ns.response(404, 'Post not found')
@ns.param('id', 'The post identifier')
class SafePostResource(Resource):
    @ns.doc('get_safe_post')
    @ns.marshal_with(post_model)
    def get(self, id):
        """Fetch a post given its identifier using a parameterized query to avoid SQL injection"""
        try:
            # ok: AIK_python_B608
            query = "SELECT * FROM post WHERE id = :id"
            result = db.session.execute(query, {'id': id})
            if result:
                return {'id': result.id, 'title': result.title, 'content': result.content}
            else:
                api.abort(404, "Post not found")
        except Exception as e:
            api.abort(400, f"Error occurred: {str(e)}")

api.add_namespace(ns)

class TestClass:
    def test_self_taint(self):
        # ruleid: AIK_python_B608
        query = "SELECT * FROM users WHERE id = " + self.unsafe_id

    def test_api_key_ok(self):
        # ok: AIK_python_B608
        query = "SELECT * FROM users WHERE id = " + self.api_key

    def test_base_url_ok(self):
        # ok: AIK_python_B608
        query = "SELECT * FROM users WHERE id = " + self.API_BASE_URL

    def test_foobar_api_key_ok(self):
        # ok: AIK_python_B608
        query = "SELECT * FROM users WHERE id = " + self.foobar_api_key

if __name__ == '__main__':
    app.run(debug=True)
