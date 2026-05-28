# Sentinel Autonomous SOC System
### Multi-Tier Anomaly Sieve & Agentic Governance Infrastructure
**An Academic & Practical Implementation for the Higher Technical Teacher Training College (H.T.T.T.C.) Bambili – University of Bamenda**

---

## 📋 System Overview
The Sentinel Autonomous SOC is an AI-driven intrusion detection and automated response system designed to address "Alert Fatigue" and computational latency in enterprise monitoring environments. 

The system leverages a **Dual-Engine Statistical Sieve** consisting of an **Isolation Forest** (to detect point anomalies in high-dimensional feature spaces) and an **Autoencoder Neural Representation** (to calculate behavioral reconstruction errors). High-fidelity candidates flagged by this statistical layer are autonomously escalated to the **Qwen 3.5 Mixture-of-Experts (MoE) 400B Model** via an **NVIDIA NIM** pipeline. Results are monitored in real time using a custom cyberpunk security dashboard with integrated data governance logs, a proactive remediation chatbot, and CSV report exports.

---

## 🛠️ Prerequisites & Environmental Setup

### Step 1: Install Python 3.11
The system requires **Python 3.11.x** to guarantee library compatibility with scikit-learn, pandas, and Flask routing wrappers.

#### For Windows:
1. Navigate to the official download portal: [Python 3.11.9 Downloads](https://www.python.org/downloads/release/python-3119/).
2. Download the **Windows installer (64-bit)**.
3. **CRITICAL:** When running the installer, ensure you check the box labeled **"Add python.exe to PATH"** before clicking *Install Now*.
4. Open your command terminal (`cmd`) and verify the installation:
   ```bash
   python --version
5. Make sure you have git installed in your system. Go here to download and install if not already installed: https://git-scm.com/install/windows

### For macOS (via Homebrew):
brew install python@3.11

### For Linux (Ubuntu/Debian):
sudo apt update
sudo apt install python3.11 python3.11-venv python3.11-dev -y

---   

## Project Structure

sentinel-soc/
│
├── app.py
├── requirements.txt                      # Flask Server Engine (API Gateway)
├── main.py                     # Isolation Forest & Autoencoder Processing Pipeline
├── dashboard/
│   └── index.html              # Real-Time Cybersecurity Observability Dashboard
├── data/
│   ├── raw_logs.json           # Ingested Activity Telemetry Logs (Bronze Tier)
│   └── alerts.json             # AI-Generated Remediation Results (Gold Tier)
└── utils/
    ├── generate_synthetic_logs.py   # Active Directory Pattern Simulator
    ├── preprocess_log.py            # Feature Factory & Standard Scaler Mapping
    └── nim_client.py                # NVIDIA NIM Qwen 3.5 API Client Connection

## Project setup and Installation

### Clone repository
git clone https://github.com/LarryCollinsAka/sentinel-soc-agent.git

### Go to repostory directory
cd sentinel-soc-agent

### Install all dependencies
pip install -r requirements.txt

### Create environment file
create a file .env and in it put you NVIDIA API Key like below:
NVIDIA_API_KEY="nvapi-your-exact-nvidia-nim-token-here"

#### where to get your NVIDIA API Key:
- Got to https://build.nvidia.com/models
- create an account
- After successful account creation, go to you account settings and choose API, the create you key and copy and paste to your NVIDIA_API_KEY .env  key value pair.

### Run the primary network gateway router from the root folder:
python app.py

- Upon startup, the terminal will indicate that the application interface is alive:
* Running on http://localhost:5000

### Accessing the Dashboard UI

    Launch any modern web browser (Chrome, Edge, Firefox).

    Point your browser URL to: http://localhost:5000

    The dashboard will automatically read your historical alerts.json metrics file or wait for initialization loops.

### Running Live AI Analysis Iterations

    Click the ⚡ Rerun AI Analysis button on the top header.

    The web interface sends an asynchronous POST fetch request back to app.py.

    The backend runs generate_synthetic_logs.py to create a new set of benign and malicious system logs.

    The script calls main.py to process the data using the Isolation Forest outlier score algorithms.

    Threat metrics and responses drop directly back into the live table, updating the data logs, risk metrics, counters, and the Proactive Chatbot Drawer seamlessly.

### 📑 Verification Checklist for Thesis Presentation

To confirm the system is running flawlessly for your defense panels or thesis screenshots:

    Sieve Latency: Check that processing times for the statistical filtering layers remain below 0.03s, proving your mitigation strategy for model latency.

    Tabular Export: Click 📥 Export Tabular Report to verify that the dashboard downloads an auditable CSV audit document named H_T_T_T_C_SOC_Governance_Report.csv to your computer.

    Governance Tags: Ensure that anomalies with an AI risk rating over 8 display as an explicit RED (AUTO-HALT) status tag, demonstrating complete automated system governance.


***

### 🎓 Academic Notes for Your Presentation
* Keep your command terminal window positioned next to your browser dashboard during your project defense. 
* When you click **"Rerun AI Analysis"**, the panel will see the backend mathematical processing loops spin up in the terminal, followed immediately by the visual updates in your cyberpunk dashboard, proving that your multi-tier system functions in real time.