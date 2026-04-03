# app.py
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import subprocess
import os
import json

app = Flask(__name__)
CORS(app)  # Allows your HTML to talk to this Python server

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    return send_from_directory('dashboard', 'index.html')

@app.route('/data/alerts.json')
def get_data():
    return send_from_directory('data', 'alerts.json')

@app.route('/analyze', methods=['POST'])
def run_analysis():
    try:
        print("--- Triggering AI Pipeline ---")
        # 1. Generate new logs
        subprocess.run(["python", "utils/generate_synthetic_logs.py"], check=True)
        # 2. Run Preprocessing & Training
        subprocess.run(["python", "main.py"], check=True)
        
        return jsonify({"status": "success", "message": "Pipeline Complete"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    print("Sentinel Server starting at http://localhost:5000")
    app.run(port=5000, debug=True)