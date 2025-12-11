import time
import json
import os

# Load config
config = json.load(open("config.json"))
LOG_FILE = config["log_file"]
PATTERNS = config["patterns"]

def check_logs():
    with open(LOG_FILE, "r") as file:
        lines = file.readlines()
    
    for line in lines:
        for pattern in PATTERNS:
            if pattern.lower() in line.lower():
                print(f"🚨 Alert Found: {line.strip()}")

print("🔍 Log Monitoring Started...\n")

last_size = 0

while True:
    try:
        current_size = os.path.getsize(LOG_FILE)
        if current_size > last_size:
            check_logs()
            last_size = current_size
        time.sleep(2)
    except KeyboardInterrupt:
        print("Monitoring Stopped.")
        break

import smtplib
from email.mime.text import MIMEText

def send_email_alert(message):
    email_conf = config["email"]
    msg = MIMEText(message)
    msg["Subject"] = "⚠ Log Alert Detected"
    msg["From"] = email_conf["sender"]
    msg["To"] = email_conf["receiver"]

    try:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(email_conf["sender"], email_conf["password"])
        server.send_message(msg)
        server.quit()
        print("📧 Email alert sent!")
    except Exception as e:
        print("Email sending error:", e)

