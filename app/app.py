
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>MrpoPr4</h1>
    <p>DevOps CI/CD application</p>
    <p>Application is running successfully!</p>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "application": "MrpoPr4"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
