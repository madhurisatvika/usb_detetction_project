# import wmi
# from logger import log_event
# from device_manager import is_authorized
# from alert_system import show_alert

# # prevent repeated alerts
# alerted_devices = set()

# def monitor_usb():
#     c = wmi.WMI()

#     insert_watcher = c.watch_for(
#         notification_type="Creation",
#         wmi_class="Win32_USBHub"
#     )

#     remove_watcher = c.watch_for(
#         notification_type="Deletion",
#         wmi_class="Win32_USBHub"
#     )

#     print("USB Monitoring Started...")

#     while True:
#         # INSERT
#         try:
#             event = insert_watcher(timeout_ms=500)
#             name = event.Name
#             device_id = event.DeviceID

#             if is_authorized(device_id):
#                 log_event(name, device_id, "Authorized Inserted")
#             else:
#                 log_event(name, device_id, "Unauthorized Inserted")

#                 if device_id not in alerted_devices:
#                     show_alert(f"Unauthorized USB: {name}")
#                     alerted_devices.add(device_id)

#         except:
#             pass

#         # REMOVE
#         try:
#             event = remove_watcher(timeout_ms=500)
#             name = event.Name
#             device_id = event.DeviceID

#             log_event(name, device_id, "Removed")

#         except:
#             pass

import wmi
import sqlite3

from logger import log_event
from alert_system import show_alert
from behavior_monitor import check_behavior

alerted_devices = set()

def is_authorized(device_id):
    conn = sqlite3.connect("usb_devices.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM authorized_devices WHERE device_id=?",
        (device_id,)
    )

    result = cursor.fetchone()
    conn.close()

    return result is not None

def monitor_usb():
    c = wmi.WMI()

    insert_watcher = c.watch_for(
        notification_type="Creation",
        wmi_class="Win32_USBHub"
    )

    remove_watcher = c.watch_for(
        notification_type="Deletion",
        wmi_class="Win32_USBHub"
    )

    print("USB Monitoring Started...")

    while True:

        # INSERT
        try:
            event = insert_watcher(timeout_ms=500)
            name = event.Name
            device_id = event.DeviceID

            risk = check_behavior(device_id)

            if is_authorized(device_id):
                log_event(name, device_id, f"Authorized Inserted | {risk}")
            else:
                log_event(name, device_id, f"Unauthorized Inserted | {risk}")

                if device_id not in alerted_devices:
                    show_alert(f"Unauthorized USB: {name} ({risk})")
                    alerted_devices.add(device_id)

        except:
            pass

        # REMOVE
        try:
            event = remove_watcher(timeout_ms=500)
            name = event.Name
            device_id = event.DeviceID

            log_event(name, device_id, "Removed")

        except:
            pass