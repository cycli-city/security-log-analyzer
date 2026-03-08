import time
from detector import detect_attack

LOG_FILE = r"C:\Users\ASUS\Documents\security-log-analyzer\auth.log"

def monitor_logs():
    print("Starting Security Log Analyzer...")
    print("Monitoring logs...\n")

    with open(LOG_FILE, "r") as logfile:

        
        lines = logfile.readlines()
        for line in lines:
            detect_attack(line)

        
        while True:
            where = logfile.tell()
            line = logfile.readline()

            if not line:
                time.sleep(1)
                logfile.seek(where)
            else:
                detect_attack(line)

if __name__ == "__main__":
    monitor_logs()