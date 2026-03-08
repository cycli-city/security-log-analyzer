import re
from collections import defaultdict
from alerts import send_alert

failed_attempts = defaultdict(int)

pattern = r"Failed password for .* from (\d+\.\d+\.\d+\.\d+)"

THRESHOLD = 5

def detect_attack(log_line):
    
    match = re.search(pattern, log_line)

    if match:
        ip = match.group(1)
        failed_attempts[ip] += 1

        print(f"[!] Failed login attempt from {ip}")

        if failed_attempts[ip] >= THRESHOLD:
            send_alert(ip, failed_attempts[ip])