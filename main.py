# main.py
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2' 

import numpy as np
import pandas as pd
import keras
from keras import layers, models
from sklearn.ensemble import IsolationForest
from utils.preprocess_log import preprocess_data

# Configuration
MODEL_DIR = "models"
os.makedirs(MODEL_DIR, exist_ok=True)

def build_autoencoder(input_dim):
    input_layer = layers.Input(shape=(input_dim,))
    # Encoder
    x = layers.Dense(16, activation='relu')(input_layer)
    x = layers.Dense(8, activation='relu')(x)
    latent = layers.Dense(3, activation='relu', name="latent")(x)
    # Decoder
    x = layers.Dense(8, activation='relu')(latent)
    x = layers.Dense(16, activation='relu')(x)
    output = layers.Dense(input_dim, activation='linear')(x)
    
    autoencoder = models.Model(input_layer, output)
    autoencoder.compile(optimizer='adam', loss='mse')
    encoder = models.Model(input_layer, latent)
    return autoencoder, encoder

def main():
    print("--- Sentinel SOC Agent: Training Pipeline ---")
    
    # 1. Preprocess
    X_scaled, df_raw = preprocess_data()
    if X_scaled is None: return
    
    # Create a clean copy for results to avoid slice errors
    results_df = df_raw.copy()

    # 2. Train Autoencoder
    input_dim = X_scaled.shape[1]
    ae, encoder = build_autoencoder(input_dim)
    print("\n[Step 1] Training Autoencoder (Unsupervised)...")
    ae.fit(X_scaled, X_scaled, epochs=25, batch_size=32, verbose=0)
    ae.save(os.path.join(MODEL_DIR, "ae.keras")) # Modern Keras format

    # 3. Isolation Forest on Latent Space
    print("[Step 2] Scoring with Isolation Forest...")
    latent_features = encoder.predict(X_scaled)
    iso_forest = IsolationForest(contamination=0.05, random_state=42)
    preds = iso_forest.fit_predict(latent_features)
    
    # 4. Reconstruction Error
    reconstructions = ae.predict(X_scaled)
    mse = np.mean(np.power(X_scaled - reconstructions, 2), axis=1)

    # 5. Final Alert Logic
    results_df['Anomaly_Score'] = preds
    results_df['Reconstruction_Error'] = mse
    
    threshold = np.percentile(mse, 95)
    alerts = results_df[(results_df['Anomaly_Score'] == -1) | (results_df['Reconstruction_Error'] > threshold)]

    print(f"\n--- Analysis Results ---")
    print(f"Total Logs: {len(results_df)}")
    print(f"Alerts Triggered: {len(alerts)}")

    if not alerts.empty:
        # Show top threat based on reconstruction error
        top = alerts.sort_values(by='Reconstruction_Error', ascending=False).head(1)
        print("\n[!] Critical Alert - Highest Error Log:")
        print(top[['Timestamp', 'ProcessName', 'ParentProcess', 'CommandLine']])

    # Export for Dashboard
    alerts.to_json("data/alerts.json", orient="records", indent=2)
    print("\nAlerts saved to data/alerts.json")

if __name__ == "__main__":
    main()