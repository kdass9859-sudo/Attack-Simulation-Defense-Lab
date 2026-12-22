from collections import Counter

LOG_FILE = "auth_sample.log"
ALERT_FILE = "alerts.txt"
FAILED_THRESHOLD = 3

failed_ips = Counter()
port_scans = []

with open(LOG_FILE, "r") as f:
    for line in f:
        if "status=FAILED" in line:
            for part in line.split():
                if part.startswith("ip="):
                    failed_ips[part.split("=")[1]] += 1
        if "status=PORT_SCAN" in line:
            port_scans.append(line.strip())

alerts = []
for ip, count in failed_ips.items():
    if count >= FAILED_THRESHOLD:
        alerts.append(
            f"[HIGH ALERT] Brute-Force Suspected from {ip} ({count} failed logins). "
            f"Recommendation: Block IP via firewall (ufw) & enable rate limiting."
        )

for scan in port_scans:
    alerts.append(
        f"[MEDIUM ALERT] Port Scan Detected: {scan}. "
        f"Recommendation: Monitor traffic & close unnecessary ports."
    )

print("=== Security Detection Alerts ===")
with open(ALERT_FILE, "w") as out:
    for a in alerts:
        print(a)
        out.write(a + "\n")
print(f"\nSaved {len(alerts)} alert(s) to {ALERT_FILE}")
