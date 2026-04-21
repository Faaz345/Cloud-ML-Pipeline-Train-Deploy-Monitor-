import os
import json
from datetime import datetime
from typing import List, Dict

LOGS_FILE = "logs/logs.json"

def log_prediction(input_data: list, output_data: any):
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "input": input_data,
        "output": output_data
    }

    logs = []
    if os.path.exists(LOGS_FILE):
        try:
            with open(LOGS_FILE, "r") as f:
                logs = json.load(f)
        except (json.JSONDecodeError, IOError):
            logs = []

    logs.append(log_entry)

    with open(LOGS_FILE, "w") as f:
        json.dump(logs, f, indent=4)

def get_all_logs() -> List[Dict]:
    if not os.path.exists(LOGS_FILE):
        return []

    try:
        with open(LOGS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []
