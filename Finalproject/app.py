from flask import Flask,redirect, render_template, url_for, session
import requests

app = Flask(__name__)
app.secret_key = "dev"

@app.route("/", methods=["GET", "POST"])
def index():
    
    return render_template("index.html")

@app.route("/work", methods=["GET", "POST"])
def work():
    return render_template("work.html")

@app.route("/rest")
def rest():
    return render_template("rest.html")

app.route("/finished")
def finished():
    return render_template("finished.html")


if __name__ == "__main__":
    app.run(debug=True)