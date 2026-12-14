from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def index():
    version = os.getenv("APP_VERSION", "unknown")
    return f"Version: {version}"

@app.route("/health")
def health():
    healthy = True
    if not healthy:
        return jsonify({"status": "unhealthy"}), 500
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
