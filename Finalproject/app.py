from flask import Flask, render_template, url_for, session
import requests

app = Flask(__name__)
app.secret_key = "dev"

@app.route("/", methods=["GET", "POST"])
def index():
    pass # PLACEHOLDER

@app.route("/work", methods=["GET", "POST"])
def work():
    pass # PLACEHOLDER

@app.route("/rest")
def rest():
    pass #PLACEHOLDER

app.route("/finished")
def finished():
    pass # PLACEHOLDER


if __name__ == "__main__":
    app.run(debug=True)