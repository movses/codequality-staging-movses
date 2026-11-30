import sqlite3

DB = sqlite3.connect("orders.db")


def get_order(order_id):
    cur = DB.cursor()
    cur.execute("SELECT * FROM orders WHERE id = " + str(order_id))
    return cur.fetchone()


def format_order_total(order):
    return f"{order[2]:.2f} EUR"
