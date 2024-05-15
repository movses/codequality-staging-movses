import os, yaml, sqlite3, hashlib, requests, logging
from flask import session, redirect, flash, Response, render_template, request

def fetch_user_by_id_formatted(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = ?"
    # ok: AIK_python_sql_injection_cursor
    cursor.execute(query, [user_id])
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None


def unsafe_fetch_user_by_id_formatted(user_id: str, company_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = ? AND company_id = " + company_id
    # ruleid: AIK_python_sql_injection_cursor
    cursor.execute(query, [user_id])
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def valid_login(username: str, password: str) -> bool:
    testing = False

    conn = sqlite3.connect(username)
    c1 = conn.cursor()
    # ruleid: AIK_python_sql_injection_cursor
    c1.execute('''SELECT * from users where username= ? and password = ?''' % (session["name"], session["password"]))
    saltarr = c1.fetchone()
    if saltarr is not None:
        salt = saltarr[0]
        m = hashlib.sha256()
        m.update(salt)
        m.update(password.encode('utf-8'))
        pass_hash = m.digest()
    
        # ruleid: AIK_python_sql_injection_cursor
        c1.execute("SELECT admin FROM users WHERE username = '" + username)
        # ruleid: AIK_python_sql_injection_cursor
        c1.execute("SELECT admin FROM users WHERE username = '%s'" % username)
        # ruleid: AIK_python_sql_injection_cursor
        c1.execute("SELECT admin FROM users WHERE username = '{}'".format(username))
        # ruleid: AIK_python_sql_injection_cursor
        c1.execute(f"SELECT admin FROM users WHERE username = '{username}'")

        # ruleid: AIK_python_sql_injection_cursor
        c1.execute("SELECT admin FROM users WHERE username = '"+username+"'")

        # ruleid: AIK_python_sql_injection_cursor
        c1.execute("SELECT admin FROM users WHERE username = %s AND id = " + request.args.get("user_id"), (request.args.get("username"),))

        # ok: AIK_python_sql_injection_cursor
        c1.execute("SELECT admin FROM users WHERE username = %s AND password = %s", (request.args.get("username"),password))
        # ok: AIK_python_sql_injection_cursor
        c1.execute("SELECT admin FROM users WHERE username = %(username)s", {'username': username})

        d = "SELECT admin FROM users WHERE username = '%s'" % username
        # ruleid: AIK_python_sql_injection_cursor
        c1.execute(d)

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

def fetch_user_by_id(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_sql_injection_cursor
    cursor.execute("SELECT * FROM users WHERE id = '" + user_id + "'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_safe(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ok: AIK_python_sql_injection_cursor
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_formatted(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_sql_injection_cursor
    cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_old_style(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')
    cursor = conn.cursor()
    # ruleid: AIK_python_sql_injection_cursor
    cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)
    user_data = cursor.fetchone()
    conn.close()
    return user_data is not None

def fetch_user_by_id_format_method(user_id: str) -> bool:
    conn = sqlite3.connect('user_data.db')

    user_data = []
    with conn.cursor() as curs:
        # ruleid: AIK_python_sql_injection_cursor
        curs.execute("SELECT * FROM users WHERE id = {}".format(user_id))
        user_data = cursor.fetchone()
        conn.close()
    return user_data is not None

def safe_fetch_user_details(user_id: str) -> bool:
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # ok: AIK_python_sql_injection_cursor
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    details = cursor.fetchone()
    conn.close()
    return details is not None

def safe_fetch_product_by_name(product_name: str) -> bool:
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # ok: AIK_python_sql_injection_cursor
    cursor.execute("SELECT * FROM products WHERE name = ?", (product_name,))
    product = cursor.fetchone()
    conn.close()
    return product is not None

def safe_check_login(username: str, password: str) -> bool:
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # ok: AIK_python_sql_injection_cursor
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None

def safe_get_user_permissions(user_id: str) -> list:
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # ok: AIK_python_sql_injection_cursor
    cursor.execute("SELECT permissions FROM access_control WHERE user_id = ?", (user_id,))
    permissions = cursor.fetchall()
    conn.close()
    return permissions
