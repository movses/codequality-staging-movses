# ok: AIK_python_B201
app.run(debug=True)

from flask import Flask, Environment

app = Flask(__name__)

# ruleid: AIK_python_B201
app.run(debug=True)
# ok: AIK_python_B201
app.run()
# ok: AIK_python_B201
app.run(debug=False)
# ok: AIK_python_B201
app.run(debug=True)# noopengrep