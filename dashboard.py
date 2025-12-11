from flask import Flask, render_template
import time

app = Flask(__name__)

@app.route("/")
def home():
    log_data = open("system.log", "r").read()
    return render_template("dashboard.html", logs=log_data)

if __name__ == "__main__":
    app.run(debug=True)
