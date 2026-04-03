# utils/preprocess_log.py
import json
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
import math
import os

def calculate_entropy(text):
    if not text or not isinstance(text, str) or text == "Unknown": 
        return 0
    probs = [text.count(c) / len(text) for c in set(text)]
    return -sum(p * math.log2(p) for p in probs)

def preprocess_data(input_file="data/raw_logs.json"):
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return None, None

    with open(input_file, 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data)
    
    # 1. Feature Engineering
    df['CmdLength'] = df['CommandLine'].apply(lambda x: len(str(x)))
    df['CmdEntropy'] = df['CommandLine'].apply(calculate_entropy)
    
    # 2. Encoding (Creating NEW columns to avoid TypeErrors)
    categorical_cols = ['ProcessName', 'ParentProcess', 'User']
    encoded_feature_names = []

    for col in categorical_cols:
        le = LabelEncoder()
        enc_name = f"{col}_Enc"
        # We store the result in a new column name
        df[enc_name] = le.fit_transform(df[col].astype(str))
        encoded_feature_names.append(enc_name)
    
    # 3. Select Features
    # Use the encoded names + the engineered numerical names
    feature_cols = ['EventID'] + encoded_feature_names + ['CmdLength', 'CmdEntropy']
    X = df[feature_cols].values
    
    # 4. Scaling
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    print(f"--- Preprocessing Complete ---")
    print(f"Features mapped: {feature_cols}")
    
    return X_scaled, df