import pandas as pd
import numpy as np
import json
import os
import math
from sklearn.preprocessing import LabelEncoder, StandardScaler

# --- Path Resolution ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
RAW_PATH = os.path.join(PROJECT_ROOT, "data", "raw_logs.json")
PROCESSED_PATH = os.path.join(PROJECT_ROOT, "data", "processed_logs.json")

def calculate_entropy(text):
    if not text or not isinstance(text, str): return 0
    probs = [text.count(c) / len(text) for c in set(text)]
    return -sum(p * math.log2(p) for p in probs)

def get_semantic_intelligence(cmd):
    """NIM-style semantic weight scoring"""
    cmd_lower = str(cmd).lower()
    score = 0
    weights = {
        "bypass": 1.2, "enc": 1.5, "vssadmin": 2.0, 
        "schtasks": 1.0, "net user": 0.8, "shadows": 2.0
    }
    for key, weight in weights.items():
        if key in cmd_lower:
            score += weight
    return score

def preprocess_data():
    if not os.path.exists(RAW_PATH):
        print(f"Error: {RAW_PATH} not found.")
        return None, None

    # Load Raw Data
    df = pd.read_json(RAW_PATH)
    
    # 1. Forensic Feature Extraction
    df['CmdEntropy'] = df['CommandLine'].apply(calculate_entropy)
    df['CmdLength'] = df['CommandLine'].apply(lambda x: len(str(x)))
    df['SemanticRisk'] = df['CommandLine'].apply(get_semantic_intelligence)
    
    # 2. Organizational Context (The 'Wow' Factor)
    le = LabelEncoder()
    df['User_Enc'] = le.fit_transform(df['User'])
    df['Dept_Enc'] = le.fit_transform(df['Department'])
    
    # 3. Scaling for the ML Model
    feature_cols = ['User_Enc', 'Dept_Enc', 'CmdEntropy', 'CmdLength', 'SemanticRisk']
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df[feature_cols])
    
    # 4. Output the 'Silver' Tier Processed Logs
    processed_output = df.copy()
    processed_output['Timestamp'] = processed_output['Timestamp'].astype(str)
    
    with open(PROCESSED_PATH, "w") as f:
        json.dump(processed_output.to_dict(orient='records'), f, indent=2)
        
    print(f"Pre-processing Complete: Features saved to {PROCESSED_PATH}")
    return X_scaled, df

if __name__ == "__main__":
    preprocess_data()