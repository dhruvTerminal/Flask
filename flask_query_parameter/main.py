from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def index():
    # name = 12
    # token = 67000
    name = request.args['name']
    token = request.args['tokens']
    return render_template("index.htm", name=name, token=token)
app.run(debug=True, port=5000)