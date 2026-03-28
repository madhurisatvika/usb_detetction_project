# from datetime import datetime

# def log_event(device_name, device_id, status):
#     timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     log_entry = f"[{timestamp}] Device: {device_name} | ID: {device_id} | {status}\n"

#     with open("logs.txt", "a") as f:
#         f.write(log_entry)

from datetime import datetime
import os

def log_event(device_name, device_id, status):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = f"[{timestamp}] Device: {device_name} | ID: {device_id} | {status}\n"

    log_path = os.path.join(os.path.dirname(__file__), "logs.txt")

    with open(log_path, "a") as f:
        f.write(log_entry)