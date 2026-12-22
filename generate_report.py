from datetime import datetime

with open("alerts.txt", "r") as f:
    alerts = [line.strip() for line in f if line.strip()]

rows = ""
for a in alerts:
    if "[HIGH ALERT]" in a:
        color = "#d32f2f"
        badge = "HIGH"
    else:
        color = "#f57c00"
        badge = "MEDIUM"
    rows += f"""
    <tr>
        <td><span style="background:{color};color:white;padding:4px 10px;border-radius:4px;font-weight:bold;">{badge}</span></td>
        <td>{a}</td>
    </tr>
    """

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Attack Simulation & Defense Lab Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f4f6f9; color: #333; }}
        .container {{ max-width: 900px; margin: auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #1a237e; border-bottom: 2px solid #1a237e; padding-bottom: 10px; }}
        h2 {{ color: #283593; margin-top: 25px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 15px; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background: #1a237e; color: white; }}
        .info-box {{ background: #e8eaf6; padding: 15px; border-radius: 6px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Attack Simulation & Defense Lab — Security Report</h1>
        <p><strong>Generated On:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        <div class="info-box">
            <strong>Lab Environment:</strong><br>
            Attacker VM: Kali Linux (<code>192.168.56.10</code>)<br>
            Target / Monitor VM: Ubuntu 26.04.1 LTS (<code>192.168.56.20</code>)<br>
            Isolated Network: VirtualBox Internal Network (<code>labnet</code>)<br>
            Target Application: OWASP Juice Shop (Port <code>3000</code>)
        </div>

        <h2>1. Simulation & Monitoring Summary</h2>
        <ul>
            <li><strong>Network Discovery (Nmap):</strong> Scanned <code>192.168.56.20</code> and identified open port <code>3000/tcp</code> running OWASP Juice Shop.</li>
            <li><strong>Traffic Capture (Wireshark):</strong> Captured 224 TCP packets on interface <code>enp0s8</code> between Kali and Ubuntu.</li>
            <li><strong>Log Analysis (Python):</strong> Analyzed <code>auth_sample.log</code> and generated <strong>{len(alerts)}</strong> security alert(s).</li>
        </ul>

        <h2>2. Detected Security Alerts & Recommendations</h2>
        <table>
            <tr>
                <th>Severity</th>
                <th>Alert Details & Defensive Recommendation</th>
            </tr>
            {rows}
        </table>
    </div>
</body>
</html>
"""

with open("report.html", "w") as out:
    out.write(html)

print("Report generated successfully: report.html")
