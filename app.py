# app.py
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import subprocess
import os

app = Flask(__name__)
CORS(app)  # Permits cross-origin UI script execution

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DASHBOARD_DIR = os.path.join(PROJECT_ROOT, 'dashboard')
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')

@app.route('/')
def index():
    # Serves the index.html from inside your dashboard subfolder
    return send_from_directory(DASHBOARD_DIR, 'index.html')

@app.route('/data/<path:filename>')
def get_data(filename):
    # Safely fetches alerts.json from the central data repository
    return send_from_directory(DATA_DIR, filename)

@app.route('/analyze', methods=['POST'])
def run_analysis():
    try:
        print("\n=== Live Pipeline Triggered via Dashboard Request ===")
        
        # 1. Regenerate raw logs via synthetic utility script
        print("[!] Generating new operational data logs...")
        subprocess.run(["python", "utils/generate_synthetic_logs.py"], check=True)
        
        # 2. Run your dual-engine (Isolation Forest + Autoencoder) pipeline
        print("[!] Processing engine re-calculating telemetry metrics...")
        subprocess.run(["python", "main.py"], check=True)
        
        return jsonify({"status": "success", "message": "Telemetry Pipeline Refreshed Successfully."})
    except Exception as e:
        print(f"[CRITICAL FAILURE] Pipeline execution aborted: {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    print("================================================================")
    print("Sentinel SOC Analytics local web client portal initialization...")
    print("Navigate your browser session to address: http://localhost:5000")
    print("================================================================")
    app.run(port=5000, debug=True)