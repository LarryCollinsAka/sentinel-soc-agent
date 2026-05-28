import requests
import os

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "YOUR_KEY_HERE")
INVOKE_URL = "https://integrate.api.nvidia.com/v1/chat/completions"

def analyze_with_qwen(log_context):
    headers = {
        "Authorization": f"Bearer {NVIDIA_API_KEY}",
        "Accept": "application/json"
    }

    # High-pressure prompt for concise, agentic response
    prompt = f"""
    [AGENTIC SOC MODE] 
    Analyze this log: {log_context}
    Provide a JSON response with: 'risk_level' (0-10), 'mitre_tactic', and 'fix_action'.
    Be concise. Forensic accuracy is priority.
    """

    payload = {
        "model": "qwen/qwen3.5-397b-a17b",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 300, # Reduced tokens for speed
        "temperature": 0.1,
        "stream": False,
        "chat_template_kwargs": {"enable_thinking": False} # TURNED OFF FOR SPEED
    }

    try:
        response = requests.post(INVOKE_URL, headers=headers, json=payload, timeout=15)
        res_json = response.json()
        return res_json['choices'][0]['message']['content']
    except Exception as e:
        return f"Agent Timeout/Error: {e}"