from flask import Flask, jsonify
import subprocess

app = Flask(__name__)

@app.route("/")
def index():
    # Chama o server.py que abre o Google
    subprocess.run(["python", "server.py"])
    return jsonify({"message": "Google opened successfully"}), 200

@app.route("/health-check")
def health_check():
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
