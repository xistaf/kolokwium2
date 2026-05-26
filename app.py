from flask import flask
app = Flask(__name__)
@app.route("/")
def home():
    return "hello docker"
    app.run(host="0.0.0.0", port=5000)
    