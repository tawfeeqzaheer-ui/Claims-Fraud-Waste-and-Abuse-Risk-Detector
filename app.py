"""
Main application for Healthcare FWA Risk Detector.
"""

from flask import Flask, render_template, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "FWA Risk Detector is running"
    })


if __name__ == "__main__":
    app.run(debug=True)
