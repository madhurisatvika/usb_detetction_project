import sqlite3

def init_db():
    conn = sqlite3.connect("usb_devices.db")
    c = conn.cursor()

    # ✅ USERS TABLE (for login)
    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # ✅ AUTHORIZED DEVICES TABLE
    c.execute("""
    CREATE TABLE IF NOT EXISTS authorized_devices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        device_id TEXT UNIQUE
    )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()

    conn = sqlite3.connect("usb_devices.db")
    c = conn.cursor()

    # ✅ Default login user
    c.execute(
        "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
        ("admin", "admin123")
    )

    # ✅ Dummy USB device
    c.execute(
        "INSERT OR IGNORE INTO authorized_devices (device_id) VALUES (?)",
        ("USB\\VID_1234&PID_5678\\TESTDEVICE123",)
    )

    conn.commit()
    conn.close()

    print("Database Ready with default user!")