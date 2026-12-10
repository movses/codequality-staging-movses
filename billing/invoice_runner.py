import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/invoice")
def run_invoice():
    invoice = request.args.get("invoice")
    subprocess.call("render-invoice " + invoice, shell=True)
    return "ok"
