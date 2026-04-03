# utils/generate_synthetic_logs.py
import os
import json
import random
import uuid
from datetime import datetime, timedelta

# --- Path Logic ---
# This finds the directory where THIS script sits (utils)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# This moves up one level to the project root
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
DATA_PATH = os.path.join(DATA_DIR, "raw_logs.json")

# --- Configuration ---
NUM_LOGS = 10_000
MALWARE_PROBABILITY = 0.03

# Forensic Constants
SYSTEM_PROCS = ["lsass.exe", "svchost.exe", "services.exe", "wininit.exe"]
USER_PROCS = ["chrome.exe", "slack.exe", "outlook.exe", "excel.exe"]
MALICIOUS_COMMANDS = ["powershell.exe -ExecutionPolicy Bypass -enc ", "net user /add attacker_admin"]

def get_time_string(seconds_offset=0):
    return (datetime.now() + timedelta(seconds=seconds_offset)).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

def generate_noise(offset):
    proc = random.choice(SYSTEM_PROCS + USER_PROCS)
    return {
        "Timestamp": get_time_string(offset),
        "EventID": random.choice([1, 7]),
        "User": "CORP\\j.doe",
        "ProcessName": proc,
        "ParentProcess": "explorer.exe",
        "CommandLine": f"C:\\Windows\\{proc}",
        "IsMalicious": False
    }

def generate_incident(offset):
    return [{
        "Timestamp": get_time_string(offset),
        "EventID": 1,
        "User": "CORP\\j.doe",
        "ProcessName": "powershell.exe",
        "ParentProcess": "outlook.exe",
        "CommandLine": random.choice(MALICIOUS_COMMANDS) + str(uuid.uuid4() if "enc" in MALICIOUS_COMMANDS[0] else ""),
        "IsMalicious": True
    }]

def main():
    # Create the data directory at the ROOT, not inside utils
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created directory: {DATA_DIR}")

    logs = []
    current_offset = -3600
    
    print("Generating logs...")
    while len(logs) < NUM_LOGS:
        if random.random() < MALWARE_PROBABILITY:
            logs.extend(generate_incident(current_offset))
        else:
            logs.append(generate_noise(current_offset))
        current_offset += 1

    logs = logs[:NUM_LOGS]

    print(f"Writing {len(logs)} entries to {DATA_PATH}...")
    
    try:
        with open(DATA_PATH, "w", encoding='utf-8') as f:
            json.dump(logs, f, indent=2)
        print(f"Success! File saved at: {DATA_PATH}")
    except Exception as e:
        print(f"Error writing file: {e}")

if __name__ == "__main__":
    main()