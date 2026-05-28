import os, json, random, uuid
from datetime import datetime, timedelta

# --- Paths ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_PATH = os.path.join(PROJECT_ROOT, "data", "raw_logs.json")

# --- 1. Data Roles & Departmental Owners ---
# This simulates an Active Directory (AD) structure
DEPARTMENTS = {
    "IT_DevOps": {
        "owners": ["admin_alice", "dev_bob"],
        "allowed_procs": ["powershell.exe", "cmd.exe", "docker.exe", "terraform.exe", "git.exe"],
        "risk_profile": "High Activity",
        "freq": (5, 20) 
    },
    "Finance": {
        "owners": ["user_jim", "user_pam"],
        "allowed_procs": ["excel.exe", "outlook.exe", "chrome.exe", "sap.exe"],
        "risk_profile": "Standard User",
        "freq": (300, 900)
    },
    "Human_Resources": {
        "owners": ["user_stanley", "user_dwight"],
        "allowed_procs": ["winword.exe", "outlook.exe", "pdf_reader.exe"],
        "risk_profile": "Standard User",
        "freq": (400, 1200)
    }
}

# --- 2. Adjustable Attack Difficulty ---
ATTACK_DIFFICULTY = "medium" # Options: "easy", "medium", "hard"

def get_attack_chain(difficulty, user):
    if difficulty == "easy":
        # Obvious: Massive entropy and suspicious parents
        return [
            {"proc": "powershell.exe", "parent": "outlook.exe", "cmd": f"powershell.exe -enc {uuid.uuid4().hex*2}"},
            {"proc": "net.exe", "parent": "powershell.exe", "cmd": "net user /add attacker_admin P@ssword123"}
        ]
    elif difficulty == "medium":
        # Correlated Chain: Macro execution leading to discovery
        return [
            {"proc": "winword.exe", "parent": "outlook.exe", "cmd": "winword.exe /load_macro_security_bypass"},
            {"proc": "cmd.exe", "parent": "winword.exe", "cmd": "whoami /all"},
            {"proc": "schtasks.exe", "parent": "cmd.exe", "cmd": "schtasks /create /sc minute /mo 1 /tn 'SysUpdate' /tr 'C:\\temp\\payload.exe'"}
        ]
    else: # "hard" - Living off the Land (Stealth)
        # Mimics normal admin behavior, uses standard tools, low entropy
        return [
            {"proc": "powershell.exe", "parent": "explorer.exe", "cmd": "Get-Service | Where-Object {$_.Status -eq 'Running'}"},
            {"proc": "findstr.exe", "parent": "cmd.exe", "cmd": "findstr /s /i 'password' C:\\Users\\*"}
        ]

def generate_session(user_name, dept_name, dept_data, start_time, force_malicious=False):
    session_logs = []
    current_time = start_time
    
    # 3. Generate Benign Background Noise
    num_events = random.randint(15, 25)
    for _ in range(num_events):
        proc = random.choice(dept_data["allowed_procs"])
        session_logs.append({
            "Timestamp": current_time.strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
            "User": user_name,
            "Department": dept_name,
            "ProcessName": proc,
            "ParentProcess": "explorer.exe" if proc != "powershell.exe" else "cmd.exe",
            "CommandLine": f"C:\\Windows\\System32\\{proc}",
            "IsMalicious": False
        })
        current_time += timedelta(seconds=random.randint(*dept_data["freq"]))

    # 4. Inject Malicious Activity (Attack Chain)
    if force_malicious:
        chain = get_attack_chain(ATTACK_DIFFICULTY, user_name)
        insert_idx = random.randint(5, len(session_logs)-2) # Inject in middle
        
        attack_events = []
        attack_time = current_time
        for step in chain:
            attack_events.append({
                "Timestamp": attack_time.strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
                "User": user_name,
                "Department": dept_name,
                "ProcessName": step["proc"],
                "ParentProcess": step["parent"],
                "CommandLine": step["cmd"],
                "IsMalicious": True
            })
            attack_time += timedelta(seconds=random.randint(2, 10))
            
        session_logs[insert_idx:insert_idx] = attack_events
        
    return session_logs

def main():
    all_logs = []
    start_point = datetime.now() - timedelta(days=1)
    
    print(f"--- Generating Multi-Departmental Logs (Difficulty: {ATTACK_DIFFICULTY.upper()}) ---")
    
    for dept_name, data in DEPARTMENTS.items():
        for user in data["owners"]:
            for s in range(3): # 3 sessions per owner
                session_start = start_point + timedelta(hours=random.randint(0, 23))
                
                # Logic: Force attack on specific users to ensure balanced test data
                # Attack the first admin and the first finance user
                should_attack = (s == 0 and (user == "admin_alice" or user == "user_jim"))
                
                logs = generate_session(user, dept_name, data, session_start, should_attack)
                all_logs.extend(logs)

    all_logs.sort(key=lambda x: x['Timestamp'])
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "w") as f:
        json.dump(all_logs, f, indent=2)
    
    print(f"Success! {len(all_logs)} logs generated with clear Departmental Ownership.")

if __name__ == "__main__":
    main()