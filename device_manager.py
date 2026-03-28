import json

FILE = "data/authorized_devices.json"

def load_devices():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def is_authorized(device_id):
    devices = load_devices()
    return device_id in devices

def add_device(device_id):
    devices = load_devices()
    if device_id not in devices:
        devices.append(device_id)

    with open(FILE, "w") as f:
        json.dump(devices, f, indent=4)