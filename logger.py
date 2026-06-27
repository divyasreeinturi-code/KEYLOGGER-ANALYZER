import os
import datetime

LOG_FILE = "scan_log.txt"


def log_event(event_type, message):
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_line = f"[{timestamp}] [{event_type}] {message}"

    file_path = os.path.join(log_dir, LOG_FILE)

    with open(file_path, "a", encoding="utf-8") as f:
        f.write(log_line + "\n")

    print("LOG:", log_line)

    return log_line