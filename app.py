from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/api/v1/test", methods=["GET"])
def test_endpoint():
    return jsonify({"status": "ok", "message": "Hello from Flask API v1!"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
