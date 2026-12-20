import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/export")
def run_export():
    report = request.args.get("report")
    subprocess.call("generate-report " + report, shell=True)
    return "ok"
