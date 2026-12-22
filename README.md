# Attack Simulation & Defense Lab

A cybersecurity lab project simulating network reconnaissance, packet capture, live brute-force login attacks, automated log detection, and HTML security reporting inside an isolated VirtualBox environment.

## Lab Environment
- **Host OS:** Windows (Oracle VM VirtualBox)
- **Attacker VM:** Kali Linux (`192.168.56.10`, interface `eth1`)
- **Target / Monitor VM:** Ubuntu 26.04.1 LTS (`192.168.56.20`, interface `enp0s8`)
- **Network:** Isolated VirtualBox Internal Network (`labnet`)
- **Target Application:** OWASP Juice Shop (Docker, Port `3000`)

## Project Stages
1. **Isolated Network Configuration:** Connected Kali Linux and Ubuntu via VirtualBox Internal Network (`labnet`) and verified connectivity with `ping` (`0% packet loss`).
2. **Vulnerable Target Deployment:** Deployed OWASP Juice Shop in Docker on Ubuntu (`0.0.0.0:3000->3000/tcp`).
3. **Reconnaissance (Nmap):** Scanned `192.168.56.20` from Kali Linux and identified open port `3000/tcp`.
4. **Traffic Monitoring (Wireshark):** Captured 224 TCP packets on `enp0s8` between Kali and Ubuntu.
5. **Live Attack Simulation:** Executed a Python brute-force login script (`live_bruteforce.py`) against `http://192.168.56.20:3000/rest/user/login`, producing HTTP 401 failures and identifying `admin123` (HTTP 200). Verified the `loginAdminChallenge` event in Docker logs.
6. **Log Analysis & Alerting:** Built `detector.py` to detect brute-force login attempts and port scans from `auth_sample.log`, generating alerts in `alerts.txt`.
7. **Automated Reporting:** Built `generate_report.py` to generate the final HTML security report (`report.html`).

## Repository Files
- `auth_sample.log` — Sample authentication and port scan log data
- `detector.py` — Python log detection script for brute-force and port scan alerts
- `alerts.txt` — Generated security alerts with defensive recommendations
- `generate_report.py` — Python script that compiles alerts into an HTML report
- `report.html` — Final security assessment report

## How to Run
```bash
python3 detector.py
python3 generate_report.py
xdg-open report.html
