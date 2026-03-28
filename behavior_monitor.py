# recent_devices = {}

# def check_behavior(device_id):
#     if device_id in recent_devices:
#         recent_devices[device_id] += 1
#     else:
#         recent_devices[device_id] = 1

#     if recent_devices[device_id] > 3:
#         return "HIGH_RISK"
#     return "NORMAL"

recent_devices = {}

def check_behavior(device_id):
    if device_id in recent_devices:
        recent_devices[device_id] += 1
    else:
        recent_devices[device_id] = 1

    if recent_devices[device_id] > 3:
        return "HIGH_RISK"
    return "NORMAL"
