
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Welcome to CloudOps!</h1>
    <p>End-to-End DevOps Automation Project</p>
    <p>Automating deployment. Simplifying operations.</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "application": "CloudOps",
        "status": "healthy"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
