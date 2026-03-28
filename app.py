from flask import Flask, render_template, redirect, url_for, request, session
import sqlite3
import threading
import os

from usb_monitor import monitor_usb

app = Flask(__name__)
app.secret_key = "supersecretkey"   # needed for session

# ==============================
# START USB MONITORING
# ==============================
def start_usb():
    monitor_usb()

threading.Thread(target=start_usb, daemon=True).start()

# ==============================
# DATABASE CONNECTION
# ==============================
def get_db():
    return sqlite3.connect("usb_devices.db")

# ==============================
# LOGIN PAGE
# ==============================
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session['user'] = username   # ✅ store session
            return redirect('/dashboard')
        else:
            return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")

# ==============================
# DASHBOARD (PROTECTED)
# ==============================
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')   # 🚫 block direct access

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM authorized_devices")
    devices = cursor.fetchall()

    log_path = os.path.join(os.path.dirname(__file__), "logs.txt")

    try:
        with open(log_path, "r") as f:
            logs = f.readlines()
    except:
        logs = []

    total_logs = len(logs)
    unauthorized_count = sum("Unauthorized" in log for log in logs)
    authorized_count = sum("Authorized" in log for log in logs)
    last_device = logs[-1] if logs else "No devices detected"
    unauthorized = any("Unauthorized" in log for log in logs[-3:])

    conn.close()

    return render_template(
        "dashboard.html",
        devices=devices,
        total_logs=total_logs,
        unauthorized_count=unauthorized_count,
        authorized_count=authorized_count,
        last_device=last_device,
        unauthorized=unauthorized
    )

# ==============================
# ADD DEVICE
# ==============================
@app.route('/add_device', methods=['GET', 'POST'])
def add_device():
    if 'user' not in session:
        return redirect('/')

    if request.method == 'POST':
        device_id = request.form.get('device_id')

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT OR IGNORE INTO authorized_devices (device_id) VALUES (?)",
            (device_id,)
        )

        conn.commit()
        conn.close()

        return redirect('/dashboard')

    return render_template('add_device.html')

# ==============================
# DELETE DEVICE
# ==============================
@app.route('/delete_device/<int:id>')
def delete_device(id):
    if 'user' not in session:
        return redirect('/')

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM authorized_devices WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for('dashboard'))

# ==============================
# LOGS PAGE
# ==============================
@app.route('/logs')
def logs():
    if 'user' not in session:
        return redirect('/')

    log_path = os.path.join(os.path.dirname(__file__), "logs.txt")

    try:
        with open(log_path, "r") as f:
            logs = f.readlines()[::-1]
    except:
        logs = []

    return render_template("logs.html", logs=logs)

# ==============================
# LOGOUT
# ==============================
@app.route('/logout')
def logout():
    session.pop('user', None)   # remove session
    return redirect('/')

# ==============================
# RUN APP
# ==============================
if __name__ == "__main__":
    app.run(debug=True)