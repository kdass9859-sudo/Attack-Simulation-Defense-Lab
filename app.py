import os
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Attack Simulation & Defense Lab",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Attack Simulation & Defense Lab — Dashboard")
st.caption("Isolated VirtualBox Lab Monitoring & Security Alert Dashboard")

# Lab Environment Info
st.subheader("1. Lab Environment")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Attacker VM", "Kali Linux", "192.168.56.10")
col2.metric("Target / Monitor VM", "Ubuntu 26.04.1 LTS", "192.168.56.20")
col3.metric("Network", "labnet", "Isolated Internal")
col4.metric("Target App", "OWASP Juice Shop", "Port 3000")

st.divider()

# Security Alerts
st.subheader("2. Detected Security Alerts")
if os.path.exists("alerts.txt"):
    with open("alerts.txt", "r") as f:
        alerts = [line.strip() for line in f if line.strip()]

    st.success(f"Total Alerts Generated: **{len(alerts)}**")
    for alert in alerts:
        if "[HIGH ALERT]" in alert:
            st.error(alert)
        elif "[MEDIUM ALERT]" in alert:
            st.warning(alert)
        else:
            st.info(alert)
else:
    st.warning("alerts.txt not found. Run `python3 detector.py` first.")

st.divider()

# Sample Security Logs
st.subheader("3. Collected Security Logs (auth_sample.log)")
if os.path.exists("auth_sample.log"):
    with open("auth_sample.log", "r") as f:
        logs = [line.strip() for line in f if line.strip()]
    st.code("\n".join(logs), language="text")

    status_counts = {"FAILED": 0, "SUCCESS": 0, "PORT_SCAN": 0}
    for line in logs:
        if "status=FAILED" in line:
            status_counts["FAILED"] += 1
        elif "status=SUCCESS" in line:
            status_counts["SUCCESS"] += 1
        elif "status=PORT_SCAN" in line:
            status_counts["PORT_SCAN"] += 1

    df = pd.DataFrame({
        "Event Type": list(status_counts.keys()),
        "Count": list(status_counts.values())
    })
    st.subheader("4. Log Event Summary")
    st.bar_chart(df.set_index("Event Type"))
else:
    st.warning("auth_sample.log not found.")

st.divider()

# Defensive Recommendations
st.subheader("5. Defensive Recommendations")
st.markdown("""
- **Brute-Force Protection:** Enforce strong passwords, account lockout, and rate limiting on login endpoints.
- **Firewall Rules:** Restrict unnecessary ports and services using `ufw`.
- **Log Monitoring:** Continuously inspect web application and authentication logs for repeated `HTTP 401` / failed login events.
- **Isolation:** Keep vulnerable test applications strictly inside an isolated virtual network.
""")
