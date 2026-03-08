def send_alert(ip, attempts):

    print("\n==============================")
    print("SECURITY ALERT")
    print("==============================")

    print(f"Possible brute force attack detected!")
    print(f"Attacker IP: {ip}")
    print(f"Failed attempts: {attempts}")

    print("==============================\n")